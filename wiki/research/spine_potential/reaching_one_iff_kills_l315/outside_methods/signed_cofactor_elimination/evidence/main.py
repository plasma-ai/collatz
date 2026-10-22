"""Exact finite evidence for signed cofactor and renewal-norm tests.

Run from the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/\
signed_cofactor_elimination/evidence/main.py

Default and --quick run the same full check, usually in a few seconds.
Dependencies: the repository tools package, SymPy, and the standard library.
Uses exact integers and fractions; reads controls.json relative to this file;
writes nothing. Checks three complete terminating natural pd panels, Schur
and literal-recurrence normalizations, 80 ramp rows, the exact symbolic
terminal completion of 22 ramp runs, and six coefficient-kernel covolumes.
The enormous terminal seed is checked by its defining congruence and the
proved integer-endpoint lemma, not expanded or simulated. Infinite kernel,
H1, contraction, and height statements rest on the accompanying arguments.
No computation here tests a natural H1 seed or a uniform H1 norm estimate.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise
from math import prod
from pathlib import Path

from sympy import ZZ, Matrix
from sympy.matrices.normalforms import smith_normal_form

from tools import Checker, evidence_parser

QVALUE = Fraction(2, 3)


def need(condition: bool, message: str) -> None:
    """Retain internal guards when Python optimization is enabled."""
    if not condition:
        raise ArithmeticError(message)


def v2(value: int) -> int:
    """Binary valuation of a nonzero integer."""
    need(value != 0, 'nonzero valuation argument')
    return (abs(value) & -abs(value)).bit_length() - 1


def step(value: int) -> int:
    """Literal shortcut Collatz step on a positive natural number."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def determinant(rows: list[list[int | Fraction]]) -> Fraction:
    """Rational Gaussian elimination, including a zero or negative pivot."""
    size = len(rows)
    need(all(len(row) == size for row in rows), 'square determinant')
    matrix = [[Fraction(value) for value in row] for row in rows]
    result = Fraction(1)
    for i in range(size):
        pivot_row = next((j for j in range(i, size) if matrix[j][i]), None)
        if pivot_row is None:
            return Fraction(0)
        if pivot_row != i:
            matrix[i], matrix[pivot_row] = matrix[pivot_row], matrix[i]
            result = -result
        pivot = matrix[i][i]
        result *= pivot
        for j in range(i + 1, size):
            factor = matrix[j][i] / pivot
            for k in range(i + 1, size):
                matrix[j][k] -= factor * matrix[i][k]
    return result


def coefficients(bits: list[int]) -> list[int]:
    """The coefficient at zero number j is exactly 3**j."""
    result, power = [], 1
    for bit in bits:
        need(bit in (0, 1), 'Boolean word')
        result.append(power if bit == 0 else 0)
        if bit == 0:
            power *= 3
    return result


def natural_panel(checker: Checker, row: dict) -> None:
    """Certify pd against a complete orbit and replay both normalizations."""
    seed, times = row['seed'], row['times']
    states = [seed]
    while states[-1] != 1:
        states.append(step(states[-1]))
        need(len(states) < 10000, 'terminal control reached 1 within its limit')
    depths = [v2(states[t] + 1) for t in times]
    cores = [(states[t] + 1) // 2**d for t, d in zip(times, depths)]
    size = len(times)
    prefix = f'seed {seed}'
    checker.check(
        f'{prefix}: exact selected states and increasing depths',
        depths == row['depths']
        and cores == row['cores']
        and all(left < right for left, right in pairwise(depths)),
    )
    # After the first 1 the scores have depths 1,0 and decrease every cycle.
    checker.check(
        f'{prefix}: all selected rows pd against the complete future',
        all(
            3 * v2(value + 1) - 2 * (s - t) <= 3 * d
            for t, d in zip(times, depths)
            for s, value in enumerate(states)
            if s >= t
        ),
    )
    residual, local_matrix = [], []
    recurrence_ok = True
    for t, depth in zip(times, depths):
        value, zeros = states[t], 0
        local_s, local_c = [value + 1], []
        for _ in range(depths[-1] + 1):
            local_c.append(3**zeros if value % 2 == 0 else 0)
            zeros += int(value % 2 == 0)
            value = step(value)
            local_s.append(3**zeros * (value + 1))
        recurrence_ok &= all(
            2 * local_s[k + 1] - 3 * local_s[k] == 3 * local_c[k]
            for k in range(len(local_c))
        )
        local_matrix.append([Fraction(local_s[d + 1], 3) for d in depths])
        residual.append(
            [
                sum(
                    local_c[k] * 2 ** (k - depth) * 3 ** (d - k)
                    for k in range(depth, d + 1)
                )
                for d in depths
            ]
        )
    checker.check(f'{prefix}: literal impulse recurrence', recurrence_ok)
    cs = []
    for j, d in enumerate(depths):
        cs.append(3 ** (d - depths[0]) - sum(cs[i] * residual[i][j] for i in range(j)))
    wvalue = sum(c * u for c, u in zip(cs, cores))
    qmatrix = [
        [residual[i][j] + cores[i] * 3 ** depths[j] for j in range(size)]
        for i in range(size)
    ]
    pivot = qmatrix[0][0]
    schur = [
        [pivot * qmatrix[i][j] - qmatrix[i][0] * qmatrix[0][j] for j in range(1, size)]
        for i in range(1, size)
    ]
    checker.check(
        f'{prefix}: integer row, column and signed-core identities',
        all(value.denominator == 1 for line in local_matrix for value in line)
        and cs == row['coefficients']
        and wvalue == row['W']
        and determinant(local_matrix) == row['J']
        and determinant(qmatrix) == 2**size * row['J'] == 1 + 3 ** depths[0] * wvalue,
    )
    checker.check(
        f'{prefix}: Schur matrix equals the rank-one residual formula',
        pivot == row['pivot']
        and all(
            schur[i - 1][j - 1]
            == pivot * residual[i][j]
            + 3 ** depths[0]
            * cores[i]
            * (3 ** (depths[j] - depths[0]) - residual[0][j])
            for i in range(1, size)
            for j in range(1, size)
        )
        and determinant(schur) == pivot ** (size - 2) * determinant(qmatrix),
    )
    absolute_bound = pivot ** (size - 2) * (
        pivot + 3 ** depths[0] * sum(abs(cs[j]) * cores[j] for j in range(1, size))
    )
    threshold = (3 ** depths[0] - 1) * pivot ** (size - 2)
    checker.check(
        f'{prefix}: rank-one absolute bound misses the strict threshold',
        absolute_bound >= abs(determinant(schur)) and absolute_bound > threshold,
    )
    length = max(times) + depths[-1] + 2
    value, bits, zcounts = seed, [], [0]
    for _ in range(length):
        bits.append(value % 2)
        zcounts.append(zcounts[-1] + int(value % 2 == 0))
        value = step(value)
    global_c = coefficients(bits)
    gs, previous = [], 0
    for k, coefficient in enumerate(global_c):
        numerator = 3 * previous + coefficient + (seed + 1 if k == 0 else 0)
        need(numerator % 2 == 0, 'natural quotient is integral')
        previous = numerator // 2
        gs.append(previous)
    pmatrix = [[gs[t + d] for d in depths] for t in times]
    hpivot = pmatrix[0][0]
    bmatrix = [
        [hpivot * pmatrix[i][j] - pmatrix[i][0] * pmatrix[0][j] for j in range(1, size)]
        for i in range(1, size)
    ]
    checker.check(
        f'{prefix}: common-orbit ternary and pivot factors restored',
        determinant(pmatrix) == 3 ** sum(zcounts[t] for t in times) * row['J']
        and determinant(bmatrix) == hpivot ** (size - 2) * determinant(pmatrix)
        and all(
            Fraction(pmatrix[i][j], 3 ** zcounts[times[i]]) == local_matrix[i][j]
            for i in range(size)
            for j in range(size)
        ),
    )
    checker.check(
        f'{prefix}: weighted zero-sum expansion for all tested intervals',
        all(
            2**s * gs[k + s] - 3**s * gs[k]
            == sum(
                2 ** (v - 1) * 3 ** (s - v) * global_c[k + v] for v in range(1, s + 1)
            )
            for k in range(len(gs))
            for s in range(1, min(9, len(gs) - k))
        ),
    )


def ramp_rows(size: int) -> tuple[list[int], list[int], list[list[int]], list[int]]:
    """Build finite ramp rows from the word, independently of the path formula."""
    depths = list(range(5, 5 + size))
    times = [6 * i + i * (i - 1) // 2 for i in range(size)]
    bits = [bit for depth in depths for bit in [1] * depth + [0]]
    global_c = coefficients(bits)
    ms = [[0] * size for _ in range(size)]
    bs = [1]
    for j in range(1, size):
        for i in range(j):
            ms[i][j] = global_c[times[i] + 5 + j] // 3**i
        bs.append(-sum(bs[i] * ms[i][j] for i in range(j)))
    return bits, times, ms, bs


def check_ramp(checker: Checker, control: dict) -> None:
    """Check finite kernels and one exact terminal completion, with scope explicit."""
    _, _, ms, bs = ramp_rows(80)
    checker.check(
        '80 ramp rows: every nonzero normalized kernel entry is a multiple of three',
        all(value >= 0 and value % 3 == 0 for row in ms for value in row),
    )
    path_ok = True
    for i in range(80):
        for j in range(i + 1, 80):
            expected = sum(
                3**h for h in range(1, 80) if j == (h + 1) * i + h * (h + 13) // 2
            )
            path_ok &= ms[i][j] == expected
    checker.check('80 ramp rows: exact directed zero positions and weights', path_ok)
    checker.check(
        '22 ramp rows: both inverse signs and all intervening zeros reproduced',
        [[i, b] for i, b in enumerate(bs[:22]) if b]
        == control['nonzero_normalized_coefficients'],
    )
    path = control['normalized_path']
    checker.check(
        'retained increasing path has exact weight three at each edge',
        all(ms[i][j] == 3 for i, j in pairwise(path)),
    )
    theta = Fraction(128, 601)
    ks = [
        [
            Fraction(ms[i][j]) * QVALUE ** (j - i) if i < j else Fraction(0)
            for j in range(80)
        ]
        for i in range(80)
    ]
    av = [Fraction(b * 2**j, 3**j) for j, b in enumerate(bs)]
    checker.check(
        '80 ramp rows: real kernel row sums and signed inverse bound',
        theta == 3 * QVALUE**7 / (1 - 3 * QVALUE**7)
        and all(sum(row) <= theta for row in ks)
        and sum(abs(a) for a in av) <= Fraction(601, 473)
        and all(
            av[j] == -sum(av[i] * ks[i][j] for i in range(j)) for j in range(1, 80)
        ),
    )
    checker.check(
        '22 ramp rows: exact real inverse norm and integer change of weight',
        sum(abs(a) for a in av[:22]) == Fraction(*control['real_inverse_norm_22'])
        and all(Fraction(bs[j]) == av[j] * Fraction(3, 2) ** j for j in range(80)),
    )
    prefix, selected, _, _ = ramp_rows(control['runs'])
    carry, ones = 0, 0
    for k, bit in enumerate(prefix):
        carry = 3**bit * carry + bit * 2**k
        ones += bit
    length, h = len(prefix), int(control['tail_zeros'])
    checker.check(
        'symbolic natural completion: exact carry, counts, positive seed and endpoint',
        length == control['length']
        and ones == control['ones']
        and carry == int(control['carry'])
        and h >= 1
        and length + h > carry.bit_length()
        and pow(2, length + h, 3**ones) == carry % 3**ones
        and int(control['period']) == 2 * 3 ** (ones - 1),
    )
    # The full terminal identity proves the branches. This independent
    # residue simulation tests the complete finite word without expanding 2**h.
    residue = (-carry * pow(3**ones, -1, 2**length)) % 2**length
    recovered = []
    for _ in prefix:
        recovered.append(residue % 2)
        residue = step(residue)
    checker.check(
        'symbolic natural completion: every finite prefix guard', recovered == prefix
    )
    run_depth = [0] * length
    depth = 0
    for k in range(length - 1, -1, -1):
        depth = depth + 1 if prefix[k] else 0
        run_depth[k] = depth
    checker.check(
        'symbolic natural completion: selected pd scores against the entire known future',
        all(
            3 * run_depth[t] - 2 * t == 15 - 8 * i - i * i
            for i, t in enumerate(selected)
        )
        and all(
            all(
                3 * run_depth[k] - 2 * k <= 3 * run_depth[t] - 2 * t
                for k in range(t, length)
            )
            and -2 * length <= 3 * run_depth[t] - 2 * t
            and 3 - 2 * (length + h) <= 3 * run_depth[t] - 2 * t
            for t in selected
        ),
    )


def check_heights(checker: Checker, rows: list[dict]) -> None:
    """Rebuild each exact Gram/content quotient with Smith, not saved HNF output."""
    for row in rows:
        degree, contact = row['D'], row['M']
        values = [0] * contact
        j = 0
        while (k := (j * j + 13 * j + 10) // 2) < contact:
            values[k] = 3**j
            j += 1
        matrix = Matrix(
            [
                [-int(k == j) for j in range(degree + 1)]
                + [
                    values[k - j] if 0 <= k - j < contact else 0
                    for j in range(degree + 1)
                ]
                for k in range(contact)
            ]
        )
        smith = smith_normal_form(matrix, domain=ZZ)
        diagonal = [int(smith[i, i]) for i in range(contact)]
        need(all(diagonal), 'full row rank in stated finite height test')
        content = abs(prod(diagonal))
        gram = int((matrix * matrix.T).det(method='domain-ge'))
        need(gram % (content * content) == 0, 'integral primitive Gram quotient')
        delta_squared = gram // (content * content)
        bound_squared = (3 ** (degree + 1) - 2 ** (degree + 1)) ** 2 * delta_squared
        checker.check(
            f'kernel D={degree}, M={contact}: rank, maximal-minor content and covolume',
            matrix.cols - contact == 3
            and content == int(row['content'])
            and delta_squared == row['delta_squared'],
        )
        checker.check(
            f'kernel D={degree}, M={contact}: optimistic source bound fails',
            bound_squared >= 2 ** (2 * contact)
            and bound_squared.bit_length() == row['bound_bits'],
        )


def main() -> int:
    """Run all finite checks and propagate every failure."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=getattr(args, 'quiet', False))
    data = json.loads(
        Path(__file__).with_name('assets').joinpath('controls.json').read_text()
    )
    checker.check(
        'retained input covers the exact three panels, completion and six height orders',
        [(row['seed'], row['times']) for row in data['natural_panels']]
        == [(25, [0, 2]), (27, [9, 11, 14, 18]), (523, [0, 27])]
        and data['ramp_completion']['first_depth'] == 5
        and data['ramp_completion']['runs'] == 22
        and [(row['D'], row['M']) for row in data['kernel_heights']]
        == [(8, 15), (12, 23), (16, 31), (22, 43), (24, 47), (32, 63)],
    )
    for row in data['natural_panels']:
        natural_panel(checker, row)
    check_ramp(checker, data['ramp_completion'])
    check_heights(checker, data['kernel_heights'])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
