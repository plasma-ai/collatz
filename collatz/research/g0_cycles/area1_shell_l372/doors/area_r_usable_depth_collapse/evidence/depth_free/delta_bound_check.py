#!/usr/bin/env python3
"""Exact arithmetic leaves for the adjacent-depth Delta lower bound.

This does not prove the imported S1/S2 or L328 inequalities. It verifies the
constant propagation after those inequalities, the Fibonacci index, and two
planted controls. It takes an explicit output path so a verifier can rerun
without overwriting the recorded artifact.
"""

from __future__ import annotations

import argparse
import json
import platform
from fractions import Fraction
from pathlib import Path


def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def compute(mutation: str) -> dict:
    gamma = Fraction(133, 10)
    if mutation == "wrong_gamma":
        gamma = Fraction(143, 10)

    q_log_coefficient = gamma * (1 + gamma) - 1
    d_log_coefficient = q_log_coefficient * gamma

    # Use only 360 < 2^9 and 721 < 2^10.
    constant_before_epsilon = (
        1 + (2 + gamma) * 9 + q_log_coefficient * 10
    )
    constant_total = constant_before_epsilon + 8 + Fraction(3, 100)

    j0 = 28
    if mutation == "j0_minus_one":
        j0 = 27
    fib_index = j0 - 1
    fib_value = fib(fib_index)
    d0 = 1 << 17
    precondition = fib_value >= d0

    lower_at_d0 = (
        Fraction(d0, 2)
        - d_log_coefficient * 17
        - constant_total
    )

    # Since ln 2 > 1/2, f'(d) > 1/2 - 2c/d. Thus 4c < d0
    # is an exact sufficient condition for monotonicity on [d0,infinity).
    monotonicity_certificate = 4 * d_log_coefficient < d0
    target = Fraction(20_000, 1)
    target_pass = lower_at_d0 > target

    # Exact synthetic witness that the printed +2 F0 prose condition is
    # insufficient for the implemented normalized comparison.
    endpoint = {"K": 1, "b": 10, "D": 17, "E_A": 8}
    endpoint_plus2_passes = (
        (1 << endpoint["E_A"]) * endpoint["D"]
        > (1 << (endpoint["b"] + 2)) * endpoint["K"]
    )
    normalized_four_m = (
        4 * endpoint["K"] * (1 << (endpoint["b"] - endpoint["E_A"] + 1))
    )
    endpoint_actual_fails = normalized_four_m >= endpoint["D"]

    failures: list[str] = []
    if not precondition:
        failures.append("Fibonacci lower bound does not reach 2^17 at j0")
    if not monotonicity_certificate:
        failures.append("monotonicity certificate 4*c < 2^17 failed")
    if not target_pass:
        failures.append("Delta lower bound does not exceed 20000")
    if not (endpoint_plus2_passes and endpoint_actual_fails):
        failures.append("F0 one-bit endpoint counterexample failed")

    if mutation == "none":
        expected = {
            "q_log_coefficient": Fraction(18919, 100),
            "d_log_coefficient": Fraction(2516227, 1000),
            "constant_before_epsilon": Fraction(10153, 5),
            "constant_total": Fraction(203863, 100),
            "lower_at_d0": Fraction(20721511, 1000),
            "fib_value": 196418,
        }
        actual = {
            "q_log_coefficient": q_log_coefficient,
            "d_log_coefficient": d_log_coefficient,
            "constant_before_epsilon": constant_before_epsilon,
            "constant_total": constant_total,
            "lower_at_d0": lower_at_d0,
            "fib_value": fib_value,
        }
        for key, value in expected.items():
            if actual[key] != value:
                failures.append(
                    f"pinned exact value changed: {key}: "
                    f"{actual[key]} != {value}"
                )

    return {
        "status": "pass" if not failures else "fail",
        "mutation": mutation,
        "python": platform.python_version(),
        "arithmetic_model": "Python unbounded integers + Fraction; no floats",
        "gamma": str(gamma),
        "q_log_coefficient": str(q_log_coefficient),
        "d_log_coefficient": str(d_log_coefficient),
        "constant_before_epsilon": str(constant_before_epsilon),
        "constant_total": str(constant_total),
        "j0": j0,
        "fib_index": fib_index,
        "fib_value": fib_value,
        "d0": d0,
        "lower_at_d0": str(lower_at_d0),
        "target": str(target),
        "precondition": precondition,
        "monotonicity_certificate": monotonicity_certificate,
        "target_pass": target_pass,
        "f0_one_bit_audit": {
            "witness": endpoint,
            "printed_plus2_condition_passes": endpoint_plus2_passes,
            "four_times_normalized_magnitude": normalized_four_m,
            "strict_D_over_4_comparison_fails": endpoint_actual_fails,
        },
        "threshold_width_consequence": {
            "case_x_ge_1": "C-A > Delta-20/3 > 19993",
            "case_x_lt_1": "C-A > Delta/2-4 > 9996",
            "uniform_w_min": 9996,
        },
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "delta_bound_output.json",
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "wrong_gamma", "j0_minus_one"),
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
