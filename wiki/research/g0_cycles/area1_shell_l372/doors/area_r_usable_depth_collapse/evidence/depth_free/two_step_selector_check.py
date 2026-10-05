#!/usr/bin/env python3
"""Exact checks for the two-step renewal selector special case."""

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
    q_coefficient = gamma**2 + gamma**3 - 1
    log_coefficient = q_coefficient * gamma
    constant = (
        1 + 4 + (2 + 2 * gamma + gamma**2) * 9
        + q_coefficient * 12
    )
    j0 = 35 if mutation == "j0_minus_one" else 36
    n_floor = fib(j0 - 2)
    d0 = 1 << 22
    precondition = n_floor > d0
    endpoint = (
        d0 - 21 - 4 * constant - 4 * log_coefficient * 22
    )
    monotonicity = 8 * log_coefficient < d0

    determinants = (2, 3, 4, 5) if mutation == "bad_tail" else (2, 3, 5)
    gcd_rows = [
        {
            "determinant": d,
            "gcd": math.gcd((1 << d) - 1, 3**d - 1),
        }
        for d in determinants
    ]

    ps, qs = convergents()
    r, j = 24, 27
    n = ps[r + 1] - 3 * ps[r]
    N = n - 21
    rhs_base = qs[j] * (qs[j] + qs[j + 1]) * 9
    rhs = rhs_base**4
    lhs_odd = qs[r + 1] ** 4
    w2 = True if N >= rhs.bit_length() else (lhs_odd << N) > rhs
    determinant = abs(ps[r] * qs[j] - ps[j] * qs[r])
    power_gcd = math.gcd((1 << determinant) - 1, 3**determinant - 1)
    anchor = {
        "r": r,
        "j": j,
        "digits": [CF[r + 1], CF[r + 2], CF[j]],
        "N": N,
        "W2": w2,
        "W2_lhs_bits": N + lhs_odd.bit_length(),
        "W2_rhs_bits": rhs.bit_length(),
        "G": qs[j] > 1 << 4,
        "determinant": determinant,
        "determinant_power_gcd": power_gcd,
    }

    expected = {
        "q_coefficient": Fraction(2528527, 1000),
        "log_coefficient": Fraction(336294091, 10000),
        "constant": Fraction(16098367, 500),
        "endpoint": Fraction(2765270158, 2500),
    }
    actual = {
        "q_coefficient": q_coefficient,
        "log_coefficient": log_coefficient,
        "constant": constant,
        "endpoint": endpoint,
    }
    failures: list[str] = []
    for key, value in expected.items():
        if actual[key] != value:
            failures.append(f"constant mismatch {key}")
    if not precondition:
        failures.append("Fibonacci floor does not exceed 2^22")
    if not monotonicity:
        failures.append("monotonicity failed")
    if endpoint <= 0:
        failures.append("endpoint margin failed")
    if any(row["gcd"] != 1 for row in gcd_rows):
        failures.append("tail determinant gcd failed")
    if not (
        anchor["digits"] == [7, 1, 1]
        and anchor["W2"]
        and anchor["G"]
        and anchor["determinant"] == 2
        and anchor["determinant_power_gcd"] == 1
    ):
        failures.append("actual j=27 anchor failed")

    return {
        "status": "pass" if not failures else "fail",
        "mutation": mutation,
        "python": platform.python_version(),
        "arithmetic_model": "Python unbounded integers + Fraction; no floats",
        "j0": j0,
        "fibonacci_index": j0 - 2,
        "fibonacci_value": n_floor,
        "d0": d0,
        "precondition": precondition,
        "constants": {key: str(value) for key, value in actual.items()},
        "monotonicity_certificate": monotonicity,
        "gcd_rows": gcd_rows,
        "actual_prefix_anchor": anchor,
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "two_step_selector_output.json",
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "j0_minus_one", "bad_tail"),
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
