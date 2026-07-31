#!/usr/bin/env python3
"""Exact countermodel to the dossier's claimed 3/2 residue threshold."""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction

from exact import certified_ladder, digit_transfer, g_holds


def trace_and_determinant(
    matrix: tuple[tuple[int, int], tuple[int, int]]
) -> tuple[int, int]:
    return (
        matrix[0][0] + matrix[1][1],
        matrix[0][0] * matrix[1][1]
        - matrix[0][1] * matrix[1][0],
    )


def spectral_radius_below_two_per_digit(
    digits: tuple[int, ...]
) -> tuple[bool, int, int, int]:
    matrix = digit_transfer(digits)
    trace, determinant = trace_and_determinant(matrix)
    x = 1 << len(digits)
    characteristic = x * x - trace * x + determinant
    # x lies to the right of the quadratic's vertex.  Its characteristic
    # polynomial is positive iff x is to the right of the Perron root.
    below = 2 * x > trace and characteristic > 0
    return below, trace, determinant, characteristic


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control", choices=("self_repairing_period",)
    )
    args = parser.parse_args()

    digits, _, q, _ = certified_ladder()
    low_runs: list[tuple[int, ...]] = []
    current: list[int] = []
    for digit in digits[1:]:
        if digit <= 2:
            current.append(digit)
        else:
            if current:
                low_runs.append(tuple(current))
            current = []
    if current:
        low_runs.append(tuple(current))
    below_average = [
        run
        for run in low_runs
        if Fraction(sum(run), len(run)) < Fraction(3, 2)
    ]
    all_ones = [
        run for run in low_runs if all(digit == 1 for digit in run)
    ]

    margins: list[int] = []
    natural_failures: list[int] = []
    for j in range(8, 118):
        renewals = [i for i in range(1, j) if digits[i] >= 3]
        if not renewals:
            continue
        r = renewals[-1] - 1
        if r < 3 or j < r + 2:
            continue
        margins.append(q[j].bit_length() - (j - r + 1))
        if not g_holds(q, r, j):
            natural_failures.append(j)

    print(
        "certified-prefix measurement: "
        f"longest_low={max(map(len, low_runs))}, "
        f"longest_avg_below_3/2={max(map(len, below_average))}, "
        f"longest_all_ones={max(map(len, all_ones))}, "
        f"minimum_G_bit_margin={min(margins)}, "
        f"G_failures={natural_failures}"
    )
    measurement_ok = (
        max(map(len, low_runs)) == 5
        and max(map(len, below_average)) == 5
        and max(map(len, all_ones)) == 5
        and min(margins) == 7
        and not natural_failures
    )
    print(
        f"[{'PASS' if measurement_ok else 'FAIL'}] "
        "independent 120-digit residue measurement"
    )

    period = (
        (1, 2, 1, 2, 1, 2, 2, 2)
        if args.control == "self_repairing_period"
        else (1, 2, 1, 2, 1, 2, 2)
    )
    average = Fraction(sum(period), len(period))
    below, trace, determinant, characteristic = (
        spectral_radius_below_two_per_digit(period)
    )
    print(
        "period="
        f"{period}, average={average}, trace={trace}, "
        f"determinant={determinant}, "
        f"chi(2^{len(period)})={characteristic}"
    )

    # Independently check the page's all-2 comparison.
    two_below, two_trace, two_det, two_characteristic = (
        spectral_radius_below_two_per_digit((2,))
    )
    all_two_repairs = (
        not two_below
        and (two_trace, two_det, two_characteristic) == (2, -1, -1)
    )
    print(
        f"[{'PASS' if all_two_repairs else 'FAIL'}] "
        "all-2 rate is greater than 2"
    )

    finding = (
        measurement_ok
        and average > Fraction(3, 2)
        and below
        and (trace, determinant, characteristic) == (127, -1, 127)
    )
    if finding:
        print(
            "RESIDUE-THRESHOLD FINDING: average 11/7 exceeds 3/2, "
            "but the period transfer Perron root is below 2^7; repeated "
            "copies therefore eventually fail (G)."
        )
        return 0
    print("RESIDUE-THRESHOLD FINDING ABSENT")
    return 1


if __name__ == "__main__":
    sys.exit(main())
