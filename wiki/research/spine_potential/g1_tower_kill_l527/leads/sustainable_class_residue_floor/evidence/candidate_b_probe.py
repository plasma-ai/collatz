#!/usr/bin/env python3
"""Exact probe of the eventually-periodic prefix-floor instantiation.

For the flat words (1^d 0)^infinity, compute the rational 2-adic realizer,
the multiplicative order of 2 modulo its odd denominator, the *actual* binary
digit preperiod/period from the exact numerator recurrence, and test
R_K >= 2^(K-c) over a command-line-bounded K range.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def order_two(q: int) -> int:
    if q == 1:
        return 1  # explicit convention used by the survey table
    x = 2 % q
    p = 1
    while x != 1:
        x = (2 * x) % q
        p += 1
        if p > q:
            raise RuntimeError(f"failed to find ord_{q}(2)")
    return p


def digit_cycle(value: Fraction) -> tuple[int, int, list[int]]:
    """Exact 2-adic digit recurrence for a/q, q odd.

    If current tail is a_k/q, its next digit is a_k mod 2 and
    a_{k+1}=(a_k-b_k q)/2.  The first repeated numerator state gives the
    exact preperiod and period.
    """
    a, q = value.numerator, value.denominator
    seen: dict[int, int] = {}
    digits: list[int] = []
    while a not in seen:
        seen[a] = len(digits)
        bit = a & 1
        digits.append(bit)
        a = (a - bit * q) // 2
    return seen[a], len(digits) - seen[a], digits


def residue(value: Fraction, k: int) -> int:
    modulus = 1 << k
    return (value.numerator * pow(value.denominator, -1, modulus)) % modulus


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--d-min", type=int, required=True)
    parser.add_argument("--d-max", type=int, required=True)
    parser.add_argument("--K-cap", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = []
    for d in range(args.d_min, args.d_max + 1):
        nu = Fraction(3**d - 2**d, 2 ** (d + 1) - 3**d)
        order = order_two(nu.denominator)
        preperiod, digit_period, digits = digit_cycle(nu)
        c_proved = preperiod + digit_period
        c_reported_column = order
        kmax = min(args.K_cap, max(4 * c_proved + 20, 128))
        violations_proved = []
        violations_reported = []
        mutation_violations = []
        for k in range(1, kmax + 1):
            r = residue(nu, k)
            if k > c_proved and r < (1 << (k - c_proved)):
                violations_proved.append(k)
            if k > c_reported_column and r < (1 << (k - c_reported_column)):
                violations_reported.append(k)
            if c_proved > 1 and k > c_proved - 1 and r < (1 << (k - (c_proved - 1))):
                mutation_violations.append(k)
        rows.append(
            {
                "d": d,
                "nu": f"{nu.numerator}/{nu.denominator}",
                "odd_denominator": nu.denominator,
                "ord_den_2": order,
                "exact_digit_preperiod": preperiod,
                "exact_digit_period": digit_period,
                "candidate_c_preperiod_plus_period": c_proved,
                "survey_table_c_order_only": c_reported_column,
                "survey_column_equals_defined_c": c_reported_column == c_proved,
                "K_tested_through": kmax,
                "candidate_bound_violations": violations_proved[:20],
                "order_only_bound_violations": violations_reported[:20],
                "c_minus_one_mutation_first_violations": mutation_violations[:20],
                "digit_prefix": "".join(map(str, digits[: min(64, len(digits))])),
            }
        )
    result = {"rows": rows}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))
    return 1 if any(row["candidate_bound_violations"] for row in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
