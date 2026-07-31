#!/usr/bin/env python3
"""Exact-rational certification of the real L619 corner cap."""

from __future__ import annotations

import argparse
from fractions import Fraction

K = 205632218873398596256
A = 325919355854421968365
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
D = 5998557454460927500060


def log_bounds(p: int, q: int, terms: int) -> tuple[Fraction, Fraction]:
    """Rigorous bounds for log(p/q), p>q>0, via the artanh series."""
    if not p > q > 0:
        raise ValueError("requires p > q > 0")
    z = Fraction(p - q, p + q)
    z2 = z * z
    power = z
    partial = Fraction(0)
    for n in range(terms):
        partial += power / (2 * n + 1)
        power *= z2
    lower = 2 * partial
    remainder_upper = 2 * power / ((2 * terms + 1) * (1 - z2))
    return lower, lower + remainder_upper


def binary_scale(value: Fraction) -> int:
    """Return e with 2^e <= value < 2^(e+1), for positive value."""
    if value <= 0:
        raise ValueError("positive fraction required")
    e = value.numerator.bit_length() - value.denominator.bit_length()
    if e >= 0:
        if value < 2**e:
            e -= 1
    elif value < Fraction(1, 2 ** (-e)):
        e -= 1
    return e


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()

    candidate_floor = T0 + (1 if args.control else 0)
    checks: list[tuple[str, bool]] = []

    checks.append(("D exact", XSTAR - T0 == D))
    checks.append(("A odd and K even", A % 2 == 1 and K % 2 == 0))
    checks.append(
        (
            "Delta residues",
            (pow(2, A, 3) - pow(3, K, 3)) % 3 == 2
            and (pow(2, A, 8) - pow(3, K, 8)) % 8 == 7,
        )
    )
    checks.append(("t_0 < 2^74", T0 < 2**74))
    checks.append(
        (
            "tail exponent and rational chain",
            122 - K // 3 <= -75
            and Fraction(8, 27) < Fraction(1, 2)
            and Fraction(1, 2**75)
            < Fraction(1, 2**74)
            < Fraction(1, T0),
        )
    )

    # E = log(2^A/3^K).  The two target logarithms are exactly equivalent to
    # c(2^A-3^K) < 3^K < (c+1)(2^A-3^K), but avoid constructing powers with
    # roughly 10^20-bit exponents.
    log2_lo, log2_hi = log_bounds(2, 1, 120)
    log3_lo, log3_hi = log_bounds(3, 1, 120)
    e_lo = A * log2_lo - K * log3_hi
    e_hi = A * log2_hi - K * log3_lo
    lower_lo, lower_hi = log_bounds(
        candidate_floor + 2, candidate_floor + 1, 6
    )
    upper_lo, upper_hi = log_bounds(
        candidate_floor + 1, candidate_floor, 6
    )
    floor_certified = lower_hi < e_lo and e_hi < upper_lo
    checks.append(("exact floor bracket by rigorous log bounds", floor_certified))

    print("L619 LEG3 real caps:")
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    print(
        "log interval scales:",
        f"E-width<2^{binary_scale(e_hi-e_lo)+1},",
        f"lower-margin-positive={e_lo-lower_hi > 0},",
        f"upper-margin-positive={upper_lo-e_hi > 0}",
    )

    if all(ok for _, ok in checks):
        print("REAL LEG PASS")
        return 0
    if args.control:
        print("CONTROL FLIPPED: candidate floor shifted from t_0 to t_0+1")
    else:
        print("REAL LEG FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

