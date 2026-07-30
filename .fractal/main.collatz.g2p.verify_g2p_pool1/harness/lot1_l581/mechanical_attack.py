#!/usr/bin/env python3
"""Exact finite-scope probe of L581's critical mechanical word.

The generator uses only monotone integer comparisons 3^j <= 2^n.  No floating
estimate seeds the logarithm search.  Every reported decision is an integer or
Fraction comparison.  The program explicitly reports its finite horizon; it
does not turn finite growth into an unboundedness proof.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction


def e_values(limit: int) -> list[int]:
    out: list[int] = []
    exponent = 0
    power3 = 1
    next_power3 = 3
    for n in range(limit + 1):
        power2 = 1 << n
        while next_power3 <= power2:
            exponent += 1
            power3 = next_power3
            next_power3 *= 3
        assert power3 <= power2 < next_power3
        out.append(exponent)
    return out


def schedule(limit: int) -> list[int]:
    values = e_values(limit + 1)
    return [values[n + 1] - values[n] for n in range(limit)]


def walk(bits: list[int]) -> tuple[list[Fraction], list[Fraction]]:
    a = [Fraction(1)]
    gamma = [Fraction(0)]
    for bit in bits:
        if bit:
            a.append(a[-1] * Fraction(3, 2))
            gamma.append(gamma[-1] * Fraction(3, 2) + Fraction(1, 2))
        else:
            a.append(a[-1] / 2)
            gamma.append(gamma[-1] / 2)
    return a, gamma


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--horizon", type=int, required=True)
    parser.add_argument("--periodic-control-length", type=int, required=True)
    parser.add_argument("--minimum-records", type=int, required=True)
    parser.add_argument("--minimum-last-s-floor", type=int, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not (100 <= args.horizon <= 100_000):
        raise SystemExit("horizon must lie in [100,100000]")
    if not (30 <= args.periodic_control_length <= 100_000):
        raise SystemExit("periodic control length must lie in [30,100000]")

    raw = schedule(args.horizon + 128)
    shift = next(
        n for n in range(len(raw) - 1) if raw[n] == 1 and raw[n + 1] == 1
    )
    bits = raw[shift : shift + args.horizon]
    a, gamma = walk(bits)

    if not all(Fraction(1, 3) < value < 3 for value in a):
        print("[FAIL] multiplier band")
        return 1

    reciprocal_sum = Fraction(0)
    odd_min: Fraction | None = None
    best = Fraction(1)
    records: list[tuple[int, int, int]] = []
    ratio_ok = True
    carry_identity_ok = True
    for n in range(1, args.horizon + 1):
        j = n - 1
        if bits[j]:
            reciprocal_sum += 1 / a[j]
            odd_min = a[j] if odd_min is None else min(odd_min, a[j])
        total_carry = a[n] * reciprocal_sum / 3
        if total_carry != gamma[n]:
            carry_identity_ok = False
        if odd_min is not None and not (a[n] / odd_min < 9):
            ratio_ok = False
        if a[n] > best:
            # At a strict multiplier record all previous odd indices are
            # supercritical, hence S equals the full carry.
            odd_count = sum(bits[:n])
            records.append((n, odd_count, total_carry.numerator // total_carry.denominator))
            best = a[n]

    if not carry_identity_ok:
        print("[FAIL] Gamma = A/3 sum_{odd j<N} 1/A(j)")
        return 1
    if not ratio_ok:
        print("[FAIL] bounded ratio (<9)")
        return 1
    if len(records) < args.minimum_records:
        print("[FAIL] too few finite record witnesses", len(records))
        return 1
    if records[-1][2] < args.minimum_last_s_floor:
        print("[FAIL] last finite record S floor too small", records[-1])
        return 1

    print(
        "[PASS] pure-integer mechanical generator:",
        f"shift={shift}, horizon={args.horizon}, multiplier band=(1/3,3)",
    )
    print(
        "[PASS] exact finite record witnesses:",
        f"records={len(records)}, first={records[0]}, last={records[-1]};",
        "tuples are (N, odd-count, floor(S=Gamma))",
    )
    print("[PASS] exact bounded-ratio check: ratio < 9 at every sampled N")

    periodic = ([1, 0, 0] * ((args.periodic_control_length + 2) // 3))[
        : args.periodic_control_length
    ]
    periodic_a, periodic_gamma = walk(periodic)
    if not all(value <= Fraction(3, 2) for value in periodic_a):
        print("[FAIL] periodic multiplier control left its band")
        return 1
    if not all(value < 1 for value in periodic_gamma):
        print("[FAIL] periodic Gamma control unexpectedly escaped")
        return 1
    print(
        "[PASS] mutation/boundary control:",
        "(100)^inf has bounded A and Gamma<1;",
        "bounded A alone cannot imply Gamma -> infinity",
    )
    print(
        "[SCOPE] finite computation only:",
        f"N <= {args.horizon}; no unboundedness conclusion is certified",
    )
    print("OVERALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

