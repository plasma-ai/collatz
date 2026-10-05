#!/usr/bin/env python3
"""Independent check of the quadratic-hyperplane theorem.

This implementation does not import ``quadratic_wall.py`` and does not use its
pivot-coefficient recovery.  It substitutes the solved pivot variable into
the full quadratic, expands the remainder, and applies the finite
0, +/-e_i, e_i+e_j coefficient test from the proof.

Usage:
    python independent_division_check.py [OUTPUT_DIR]
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path


def add(poly, i, j, c):
    key = (min(i, j), max(i, j))
    poly[key] = poly.get(key, 0) + c
    if poly[key] == 0:
        del poly[key]


def product(u, h):
    out = {}
    for i in range(len(u)):
        add(out, i, i, u[i] * h[i])
        for j in range(i + 1, len(u)):
            add(out, i, j, u[i] * h[j] + u[j] * h[i])
    return out


def recursive_closure_vector(spec):
    """Build S(B_1...B_m) by recursively appending one block."""
    coeff = [1]
    prefix_a = spec[0][0]
    for a_new, k_new in spec[1:]:
        coeff = [3**k_new * z for z in coeff] + [1 << prefix_a]
        prefix_a += a_new
    return coeff


def fixture_r(m):
    out = {}
    for i in range(m):
        for j in range(i, m):
            add(out, i, j, (-1 if (i + j) % 2 else 1) * (2 * i + j + 1))
    return out


def combine(a, b, scale):
    out = dict(a)
    for (i, j), c in b.items():
        add(out, i, j, scale * c)
    return out


def substitute_pivot(q, u, n, p):
    """Remainder after x_p = -u_p^-1 sum_{i != p} u_i x_i."""
    inv = pow(u[p], -1, n)
    others = [i for i in range(len(u)) if i != p]
    v = {i: (-u[i] * inv) % n for i in others}
    rem = {}
    for (i, j), raw_c in q.items():
        c = raw_c % n
        if not c:
            continue
        if i != p and j != p:
            add(rem, i, j, c)
        elif i == p and j == p:
            for pos, r in enumerate(others):
                add(rem, r, r, c * v[r] * v[r])
                for s in others[pos + 1 :]:
                    add(rem, r, s, 2 * c * v[r] * v[s])
        else:
            fixed = j if i == p else i
            for r in others:
                add(rem, fixed, r, c * v[r])
    return {key: c % n for key, c in rem.items() if c % n}


def evaluate(poly, x, n):
    return sum(c * x[i] * x[j] for (i, j), c in poly.items()) % n


def coefficient_test(poly, variables, n):
    """Find the proof's finite witness when a degree-two remainder is nonzero."""
    zero = {i: 0 for i in variables}
    tests = [("zero", zero)]
    for i in variables:
        e = dict(zero)
        e[i] = 1
        tests.append((f"e{i}", e))
        me = dict(zero)
        me[i] = -1
        tests.append((f"-e{i}", me))
    for pos, i in enumerate(variables):
        for j in variables[pos + 1 :]:
            x = dict(zero)
            x[i] = x[j] = 1
            tests.append((f"e{i}+e{j}", x))
    dense = [0] * (max(variables, default=-1) + 2)
    for name, sparse in tests:
        for i in range(len(dense)):
            dense[i] = sparse.get(i, 0)
        value = evaluate(poly, dense, n)
        if value:
            return {"name": name, "value": value}
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("independent_division_output"),
    )
    args = parser.parse_args()
    specs = [
        (5, 8, [(2, 1), (2, 1), (2, 2), (2, 1)]),
        (41, 65, [(13, 8), (17, 11), (19, 12), (16, 10)]),
        (306, 485, [(97, 61), (101, 64), (89, 56), (103, 65), (95, 60)]),
    ]
    checks = []
    failures = []

    def check(name, ok, detail):
        checks.append({"name": name, "pass": bool(ok), "detail": detail})
        if not ok:
            failures.append(name)

    cells = []
    for k, a, spec in specs:
        delta = (1 << a) - 3**k
        n = abs(delta)
        u = recursive_closure_vector(spec)
        check(
            f"({k},{a}) unit pivot and odd ring",
            n % 2 == 1 and math.gcd(u[-1], n) == 1,
            {"N_mod_2": n % 2, "pivot_gcd": math.gcd(u[-1], n)},
        )
        h = [5 * (i + 1) ** 2 + 2 for i in range(len(u))]
        r = fixture_r(len(u))
        q = combine(product(u, h), r, delta)
        rem = substitute_pivot(q, u, n, len(u) - 1)
        witness = coefficient_test(rem, list(range(len(u) - 1)), n)
        check(
            f"({k},{a}) independent division remainder zero",
            not rem and witness is None,
            {"remainder": {str(k): v for k, v in rem.items()}, "witness": witness},
        )

        planted = dict(q)
        add(planted, 0, 0, 1)
        prem = substitute_pivot(planted, u, n, len(u) - 1)
        pwit = coefficient_test(prem, list(range(len(u) - 1)), n)
        check(
            f"({k},{a}) planted remainder rejected",
            bool(prem) and pwit is not None,
            {
                "remainder_terms": len(prem),
                "finite_test_witness": pwit,
            },
        )
        cells.append(
            {
                "K": k,
                "A": a,
                "Delta_bits": n.bit_length(),
                "closure_vector_mod_Delta": [z % n for z in u],
                "baseline_remainder": {str(key): val for key, val in rem.items()},
                "planted_remainder": {str(key): val for key, val in prem.items()},
                "planted_witness": pwit,
            }
        )

    # Directly exercise the oddness hypothesis: modulo 2, x^2-x is the zero
    # function but has nonzero coefficients.  The theorem intentionally excludes
    # this case.
    even_counterexample_values = [(x * x - x) % 2 for x in range(2)]
    check(
        "odd-modulus hypothesis is necessary",
        even_counterexample_values == [0, 0],
        {"polynomial": "x^2-x mod 2", "values": even_counterexample_values},
    )

    # Independent brute-force audit of the Hamming-slice theorem at its
    # smallest nondegenerate parameters.  This enumerates all 3^11
    # multilinear quadratics rather than using the main engine's rank method.
    ha, hk, hp = 4, 2, 3
    hpairs = list(itertools.combinations(range(ha), 2))
    slice_rows = []
    for support_tuple in itertools.combinations(range(ha), hk):
        support = set(support_tuple)
        slice_rows.append(
            [1]
            + [int(i in support) for i in range(ha)]
            + [int(i in support and j in support) for i, j in hpairs]
        )
    zero_functions = set()
    for coeff in itertools.product(range(hp), repeat=1 + ha + len(hpairs)):
        if all(
            sum(c * x for c, x in zip(coeff, row)) % hp == 0
            for row in slice_rows
        ):
            zero_functions.add(coeff)

    generators = []
    generators.append(tuple([-hk] + [1] * ha + [0] * len(hpairs)))
    for ell in range(ha):
        row = [0] + [0] * ha + [0] * len(hpairs)
        row[1 + ell] = 1 - hk
        for pos, pair in enumerate(hpairs):
            if ell in pair:
                row[1 + ha + pos] = 1
        generators.append(tuple(z % hp for z in row))
    generated = set()
    for scalars in itertools.product(range(hp), repeat=len(generators)):
        generated.add(
            tuple(
                sum(s * generators[g][i] for g, s in enumerate(scalars)) % hp
                for i in range(len(generators[0]))
            )
        )
    hamming_bruteforce = {
        "A": ha,
        "K": hk,
        "modulus": hp,
        "quadratics_enumerated": hp ** (1 + ha + len(hpairs)),
        "zero_functions": len(zero_functions),
        "generated_functions": len(generated),
        "expected": hp ** (ha + 1),
        "sets_equal": zero_functions == generated,
    }
    check(
        "independent brute-force Hamming-slice classification",
        zero_functions == generated and len(zero_functions) == hp ** (ha + 1),
        hamming_bruteforce,
    )

    report = {
        "schema": 1,
        "method": "independent pivot substitution + finite coefficient test",
        "arithmetic": "exact Python integers",
        "cells": cells,
        "hamming_bruteforce": hamming_bruteforce,
        "checks": checks,
        "failures": failures,
        "status": "pass" if not failures else "fail",
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / "report.json"
    target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"report={target}")
    print(f"checks={len(checks)} failures={len(failures)}")
    print(f"status={report['status']}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
