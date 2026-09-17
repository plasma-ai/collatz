#!/usr/bin/env python3
"""Exact finite consistency riders for the Subject 5 window table.

This is deliberately not a table-generation leg.  It tests whether L568's
full-period divisor sieve can be transported to a finite window and records
the exact D/W scale of every deep-row minimum.
"""

from __future__ import annotations

import argparse
import csv
import json
from fractions import Fraction
from pathlib import Path


def divisors_above_one(n: int) -> list[int]:
    if n <= 1:
        return []
    factors: list[tuple[int, int]] = []
    residue = n
    prime = 2
    while prime * prime <= residue:
        exponent = 0
        while residue % prime == 0:
            residue //= prime
            exponent += 1
        if exponent:
            factors.append((prime, exponent))
        prime = 3 if prime == 2 else prime + 2
    if residue > 1:
        factors.append((residue, 1))
    values = [1]
    for prime, exponent in factors:
        old = list(values)
        power = 1
        for _ in range(exponent):
            power *= prime
            values.extend(value * power for value in old)
    return sorted(value for value in values if value > 1)


def power_two_dlogs(modulus: int, max_steps: int) -> tuple[dict[int, int], int]:
    dlogs: dict[int, int] = {}
    state = 1
    for exponent in range(max_steps):
        if state in dlogs:
            if state != 1:
                raise AssertionError("doubling orbit repeated away from 1")
            return dlogs, exponent
        dlogs[state] = exponent
        state = (2 * state) % modulus
    raise AssertionError(
        f"power-of-two subgroup did not close within --max-steps={max_steps}"
    )


def target_dlog(anchor: int, target: int, modulus: int, period: int) -> int | None:
    state = anchor
    for exponent in range(period):
        if state == target:
            return exponent
        state = (2 * state) % modulus
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--table", type=Path, required=True)
    parser.add_argument("--max-modulus", type=int, required=True)
    parser.add_argument("--max-steps", type=int, required=True)
    parser.add_argument("--deep-rung-min", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.max_modulus < 3 or args.max_steps < 1 or args.deep_rung_min < 1:
        raise SystemExit("all explicit bounds must be positive and nontrivial")

    with args.table.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 18:
        raise AssertionError("rider expects exactly 18 table rows")

    subgroup_checks: list[dict[str, object]] = []
    window_sieve_violations: list[dict[str, object]] = []
    subgroup_cache: dict[int, tuple[dict[int, int], int]] = {}
    for row in rows:
        modulus = int(row["D"])
        if not 1 < modulus <= args.max_modulus:
            continue
        if modulus not in subgroup_cache:
            subgroup_cache[modulus] = power_two_dlogs(modulus, args.max_steps)
        dlogs, period = subgroup_cache[modulus]
        minimum = int(row["minimum"])
        sign = 1 if row["sign"] == "+1" else -1
        previous = int(row["D_prev"])
        anchor = sign * pow(previous, -1, modulus) % modulus
        principal = anchor in dlogs
        offenders: list[dict[str, int]] = []
        if not principal:
            for divisor in divisors_above_one(minimum):
                if divisor % modulus not in dlogs:
                    continue
                quotient = minimum // divisor
                quotient_offset = target_dlog(anchor, quotient, modulus, period)
                if quotient_offset is None:
                    raise AssertionError("integer quotient left the target coset")
                offender = {
                    "divisor": divisor,
                    "divisor_dlog": dlogs[divisor % modulus],
                    "quotient": quotient,
                    "quotient_target_offset": quotient_offset,
                }
                offenders.append(offender)
                window_sieve_violations.append(
                    {
                        "rung": int(row["rung"]),
                        "sign": row["sign"],
                        "D": modulus,
                        "minimum": minimum,
                        "minimum_offset": int(row["witness_two_exponent"]),
                        **offender,
                    }
                )
        subgroup_checks.append(
            {
                "rung": int(row["rung"]),
                "sign": row["sign"],
                "D": modulus,
                "period": period,
                "principal_coset": principal,
                "minimum": minimum,
                "principal_divisors_of_minimum": offenders,
            }
        )

    scale_rows: list[dict[str, object]] = []
    for row in rows:
        if int(row["rung"]) < args.deep_rung_min or not row["minimum"]:
            continue
        ratio = Fraction(
            int(row["minimum"]) * int(row["window_length"]), int(row["D"])
        )
        scale_rows.append(
            {
                "rung": int(row["rung"]),
                "sign": row["sign"],
                "minimum_times_W_over_D": {
                    "numerator": ratio.numerator,
                    "denominator": ratio.denominator,
                },
            }
        )

    expected_violation = [
        {
            "rung": 5,
            "sign": "+1",
            "D": 5077565,
            "minimum": 39,
            "minimum_offset": 143853,
            "divisor": 3,
            "divisor_dlog": 942251,
            "quotient": 13,
            "quotient_target_offset": 202742,
        }
    ]
    if window_sieve_violations != expected_violation:
        raise AssertionError(
            "window-sieve rider changed: "
            f"observed={window_sieve_violations!r}"
        )
    if len(scale_rows) != 10:
        raise AssertionError("expected two exact scale rows at each rung 5--9")

    result = {
        "result": "PASS",
        "bounds": {
            "max_modulus": args.max_modulus,
            "max_steps": args.max_steps,
            "deep_rung_min": args.deep_rung_min,
        },
        "subgroup_checks": subgroup_checks,
        "window_sieve_scope_counterexample": window_sieve_violations[0],
        "deep_scale_ratios": scale_rows,
        "interpretation": (
            "The full-period divisor sieve does not transport verbatim to a "
            "fixed offset window: division shifts the target offset outside "
            "the window. The scale ratios are exact fractions, not a "
            "probabilistic assertion."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "CONSISTENCY_RIDERS PASS "
        f"subgroup_rows={len(subgroup_checks)} scale_rows={len(scale_rows)} "
        "window_sieve_counterexample=39/3=13@202742"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
