"""Sequential exact solve and reconstruction workers for the evidence driver.

A process boundary releases dense solver storage before lattice reduction.
Inputs and outputs are explicit paths supplied by the owner; no cached
success is read. Each worker runs with one FLINT thread.
"""

from __future__ import annotations

import argparse
import gc
import json
import math
import sys
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly

from arithmetic import (
    connection,
    congruence_lattice,
    multiply_small,
    reduce_rows,
    require,
    toeplitz_section,
)

ctx.threads = 1
sys.set_int_max_str_digits(1_000_000)


def solve(args):
    source = json.loads(args.input.read_text())
    case = source["cases"][args.case]
    r, prime, n = case["r"], case["prime"], case["jump_index"]
    signs = source["a"][: 3 * r + 1]
    del source
    values = [signs[j] - signs[j - 1] for j in range(2, n + 2)]
    order, cp = connection(values, prime)
    gp = fmpz_poly(cp) * fmpz_poly([1, -1])
    degree = gp.degree()
    product = gp * fmpz_poly(signs)
    start = n + 2
    shift = 2 * r + 1 - start
    pivot = set(range(shift, shift + r))
    free = [j for j in range(2 * r - degree + 1) if j not in pivot]
    require(
        0 <= args.m < degree and len(free) == r - degree + 1,
        "legal parameter dimensions",
    )
    require(
        order <= r - 1 and degree <= r and shift in (0, 1),
        "actual-jump chart dimensions",
    )
    require(
        all(int(product[j]) % prime == 0 for j in range(order + 2, start)),
        "full modular error prefix",
    )
    require(
        int(product[start]) % prime != 0, "invertible triangular pivot modulo prime"
    )
    moments = [int(product[start + i]) for i in range(1 - r, r)]
    right = [[signs[2 * r + 1 + i - j] for i in range(r)] for j in range(args.m + 1)]
    right += [[-int(product[2 * r + 1 + i - j]) for i in range(r)] for j in free]
    if r <= 1024:
        denominator, section = toeplitz_section(moments, right)
    else:
        # The dense exact solve is faster at the two large finite cases.
        # Its process exits before lattice reduction, releasing the solver
        # workspace. Reconstruction below checks its rational columns anew.
        pivot_matrix = fmpz_mat(r, r)
        for i in range(r):
            for j in range(r):
                pivot_matrix[i, j] = moments[r - 1 + i - j]
        rhs_matrix = fmpz_mat(list(map(list, zip(*right, strict=True))))
        solution = pivot_matrix.solve(rhs_matrix)
        del pivot_matrix, rhs_matrix
        gc.collect()
        denominator = 1
        for i in range(r):
            for j in range(len(right)):
                denominator = math.lcm(denominator, int(solution[i, j].q))
        section = [
            fmpz_poly(
                [
                    int(solution[i, j].p) * (denominator // int(solution[i, j].q))
                    for i in range(r)
                ]
            )
            for j in range(len(right))
        ]
        del solution
        gc.collect()
    columns = args.m + 1 + len(free)
    require(denominator % prime != 0, "section denominator is a prime unit")
    header = {
        "r": r,
        "prime": prime,
        "n": n,
        "order": order,
        "m": args.m,
        "a": signs,
        "C": cp,
        "free": free,
        "D": str(denominator),
    }
    with args.output.open("w") as stream:
        stream.write(json.dumps(header)[:-1] + ', "A": [')
        for i in range(r):
            if i:
                stream.write(",")
            row = [int(section[j][i]) for j in range(columns)]
            stream.write(json.dumps(list(map(str, row))))
        stream.write("]}\n")
    return {
        "phase": "solve",
        "r": r,
        "prime": prime,
        "m": args.m,
        "denominator_bits": denominator.bit_length(),
        "columns": columns,
    }


def reconstruct(args):
    data = json.loads(args.input.read_text())
    r, prime, n, source_m = [data[k] for k in ("r", "prime", "n", "m")]
    require(0 <= args.m <= source_m, "remainder slice is included")
    signs, cp, free = data["a"], data["C"], data["free"]
    denominator = int(data["D"])
    indices = list(range(args.m + 1)) + list(
        range(source_m + 1, source_m + 1 + len(free))
    )
    numerators = [[int(row[j]) for j in indices] for row in data["A"]]
    del data
    gp = fmpz_poly(cp) * fmpz_poly([1, -1])
    small_product = (gp * fmpz_poly(signs)).coeffs()
    degree = gp.degree()
    shift = 2 * r + 1 - (n + 2)
    dimension = args.m + 1 + len(free)
    # Recheck every rational section column using exact convolution, without
    # trusting the dense solver or the state file's mathematical content.
    for j in range(dimension):
        coefficients = [0] * (2 * r - degree + 1)
        for i in range(r):
            coefficients[shift + i] = numerators[i][j]
        if j > args.m:
            coefficients[free[j - args.m - 1]] = denominator
        residual = multiply_small(coefficients, small_product, 3 * r + 1)
        require(
            all(
                residual[t] == (denominator * signs[t - j] if j <= args.m else 0)
                for t in range(2 * r + 1, 3 * r + 1)
            ),
            "exact rational section equations",
        )
    fixed = None
    if r == 570 and prime == 5 and args.m == 0:
        # The complete one-dimensional section with all free V coefficients zero.
        least = math.lcm(
            *(denominator // math.gcd(denominator, row[0]) for row in numerators)
        )
        coefficients = [0] * (2 * r - degree + 1)
        for i in range(r):
            coefficients[shift + i] = least * numerators[i][0] // denominator
        q = [-x for x in multiply_small(coefficients, gp.coeffs(), 2 * r + 1)]
        q[0] += least
        content = math.gcd(*q)
        require(content > 0 and content % prime != 0, "primitive fixed section")
        q = [x // content for x in q]
        require(math.gcd(*q) == 1, "entire original vector is primitive")
        product = multiply_small(q, signs, 3 * r + 1)
        require(
            all(product[t] == 0 for t in range(2 * r + 1, 3 * r + 1)),
            "fixed-section original equations",
        )
        height = max(map(abs, q))
        fixed = {
            "height_bits": height.bit_length(),
            "content": content,
            "sum_modp": sum(q) % prime,
            "above_rate5": height > 2 ** (5 * r),
        }
    basis = congruence_lattice(numerators, denominator)
    index = abs(int(basis.det()))
    index_bits = index.bit_length()
    rows = []
    for j in range(dimension):
        parameters = [int(basis[i, j]) for i in range(dimension)]
        coefficients = [0] * (2 * r - degree + 1)
        for i in range(r):
            numerator = sum(numerators[i][h] * parameters[h] for h in range(dimension))
            require(
                numerator % denominator == 0, "all reconstructed divisions are integral"
            )
            coefficients[shift + i] = numerator // denominator
        for i, position in enumerate(free):
            coefficients[position] = parameters[args.m + 1 + i]
        q = [-x for x in multiply_small(coefficients, gp.coeffs(), 2 * r + 1)]
        for i in range(args.m + 1):
            q[i] += parameters[i]
        require(sum(q) == sum(parameters[: args.m + 1]), "original coordinate sum")
        require(
            max(map(abs, q))
            <= max(map(abs, parameters[: args.m + 1]))
            + sum(abs(int(x)) for x in gp.coeffs()) * max(map(abs, coefficients)),
            "full original reconstruction bound",
        )
        rows.append(q)
    del numerators, residual, coefficients, basis
    gc.collect()
    rows, gram = reduce_rows(rows)
    heights = []
    sums = []
    for row in rows:
        product = multiply_small(row, signs, 3 * r + 1)
        require(
            len(row) == 2 * r + 1
            and all(product[t] == 0 for t in range(2 * r + 1, 3 * r + 1)),
            "every reduced original equation and degree",
        )
        heights.append(max(map(abs, row)))
        sums.append(sum(row) % prime)
    require(any(sums), "complete family retains same-prime escape")
    is_plane = args.m == 0 and degree == r and dimension == 2
    result = {
        "phase": "reconstruct",
        "r": r,
        "prime": prime,
        "m": args.m,
        "dimension": dimension,
        "denominator_bits": denominator.bit_length(),
        "index_bits": index_bits,
        "index_equals_denominator": index == denominator,
        "index_over_denominator": index // denominator
        if index % denominator == 0
        else None,
        "height_bits": [h.bit_length() for h in heights],
        "sums_modp": sums,
        "paid_rate9half": [h * h <= 2 ** (9 * r) for h in heights],
        "whole_plane_above_rate5": is_plane
        and int(gram[0, 0]) > (2 * r + 1) * 2 ** (10 * r),
        "whole_plane_above_rate9half": is_plane
        and int(gram[0, 0]) > (2 * r + 1) * 2 ** (9 * r),
        "shortest_squared_norm_bits": int(gram[0, 0]).bit_length()
        if is_plane
        else None,
        "fixed_section": fixed,
    }
    # The exact polynomials remain inspectable as reproducible output; the
    # literal source and construction, rather than this output, are the inputs.
    with args.output.open("w") as stream:
        stream.write(json.dumps(result)[:-1] + ', "rows": [')
        for j, row in enumerate(rows):
            if j:
                stream.write(",")
            stream.write(json.dumps(list(map(str, row))))
        stream.write("]}\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=["solve", "reconstruct"])
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--case", type=int, default=0)
    parser.add_argument("--m", type=int, required=True)
    args = parser.parse_args()
    result = solve(args) if args.phase == "solve" else reconstruct(args)
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
