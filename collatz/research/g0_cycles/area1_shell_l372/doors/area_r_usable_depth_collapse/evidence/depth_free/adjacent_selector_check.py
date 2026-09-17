#!/usr/bin/env python3
"""Exact arithmetic checks for the adjacent-depth selector special case."""

from __future__ import annotations

import argparse
import json
import math
import platform
from fractions import Fraction
from pathlib import Path


CF = [
    1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55,
    1, 4, 3, 1, 1, 15, 1, 9, 2, 5, 7, 1, 1, 4, 8,
]


def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def convergents() -> tuple[list[int], list[int]]:
    ps, qs = [], []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        ps.append(p)
        qs.append(q)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return ps, qs


def compute(mutation: str) -> dict:
    gamma = Fraction(133, 10)
    c = gamma * (1 + gamma) - 1
    log_coefficient = c * gamma
    constant = 1 + (2 + gamma) * 9 + c * 12
    four_log_coefficient = 4 * log_coefficient
    total_constant = 21 + 4 * constant

    j0 = 27 if mutation == "j0_minus_one" else 28
    n0 = fib(j0 - 1)
    log_ceiling = 17 if j0 == 27 else 18
    endpoint_lower = (
        n0
        - total_constant
        - four_log_coefficient * log_ceiling
    )
    monotonicity = 8 * log_coefficient < n0

    gcd_digits = (
        (1, 2, 3, 4)
        if mutation == "wrong_gcd_digit"
        else (1, 2, 3)
    )
    gcd_rows = [
        {
            "a_j": digit,
            "gcd": math.gcd((1 << digit) - 1, 3**digit - 1),
        }
        for digit in gcd_digits
    ]

    ps, qs = convergents()
    r, j = 21, 23
    n = ps[j - 1] - 3 * ps[j - 2]
    n_cap = n - 21
    m = 2
    lhs_odd = qs[j - 1] ** 4
    rhs = (
        qs[j] * (qs[j] + qs[j + 1]) * 9 ** (m - 2)
    ) ** 4
    # Exact comparison without materializing the 2^N factor (N has
    # eleven decimal digits at this actual anchor).
    if n_cap >= rhs.bit_length():
        w2 = True
    else:
        w2 = (lhs_odd << n_cap) > rhs
    determinant = abs(ps[r] * qs[j] - ps[j] * qs[r])
    determinant_power_gcd = math.gcd(
        (1 << determinant) - 1,
        3**determinant - 1,
    )
    actual = {
        "r": r,
        "j": j,
        "digits": [CF[j - 1], CF[j]],
        "N": n_cap,
        "W2": w2,
        "W2_lhs_bits": n_cap + lhs_odd.bit_length(),
        "W2_rhs_bits": rhs.bit_length(),
        "G": qs[j] > 1 << (m + 1),
        "determinant": determinant,
        "determinant_power_gcd": determinant_power_gcd,
        "conductor_gcd_certified_one": determinant_power_gcd == 1,
    }

    failures: list[str] = []
    expected = {
        "c": Fraction(18919, 100),
        "log_coefficient": Fraction(2516227, 1000),
        "constant": Fraction(120449, 50),
        "four_log_coefficient": Fraction(10064908, 1000),
        "total_constant": Fraction(241423, 25),
    }
    actual_constants = {
        "c": c,
        "log_coefficient": log_coefficient,
        "constant": constant,
        "four_log_coefficient": four_log_coefficient,
        "total_constant": total_constant,
    }
    for key, value in expected.items():
        if actual_constants[key] != value:
            failures.append(f"constant mismatch {key}")
    if not monotonicity:
        failures.append("monotonicity certificate failed")
    if endpoint_lower <= 0:
        failures.append("endpoint W2 margin is not positive")
    if any(row["gcd"] != 1 for row in gcd_rows):
        failures.append("determinant gcd case failed")
    if not (
        actual["digits"] == [9, 2]
        and actual["W2"]
        and actual["G"]
        and actual["determinant"] == 2
        and actual["conductor_gcd_certified_one"]
    ):
        failures.append("actual j=23 anchor failed")

    return {
        "status": "pass" if not failures else "fail",
        "mutation": mutation,
        "python": platform.python_version(),
        "arithmetic_model": "Python unbounded integers + Fraction; no floats",
        "j0": j0,
        "fibonacci_index": j0 - 1,
        "n0": n0,
        "log2_n0_strict_upper_integer": log_ceiling,
        "constants": {
            key: str(value) for key, value in actual_constants.items()
        },
        "endpoint_lower_bound": str(endpoint_lower),
        "monotonicity_certificate": monotonicity,
        "gcd_rows": gcd_rows,
        "actual_prefix_anchor": actual,
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "adjacent_selector_output.json",
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "j0_minus_one", "wrong_gcd_digit"),
        default="none",
    )
    args = parser.parse_args()
    result = compute(args.mutation)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
