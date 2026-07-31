#!/usr/bin/env python3
"""Exact-rational audit of the constants in Frames T and H."""

from __future__ import annotations

import argparse
from fractions import Fraction


CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2]


def convergents() -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    pm2, qm2, pm1, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, qm2, pm1, qm1 = pm1, qm1, p, q
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control-bad-constant", action="store_true")
    args = parser.parse_args()

    theta_sum_upper = Fraction(1, 12) + Fraction(1, 12) + Fraction(1, 10)
    t_size = Fraction(2, 27) < Fraction(3, 10)
    h_size = Fraction(2, 81) < Fraction(3, 10)
    h_constant = Fraction(2) + Fraction(11, 10) + Fraction(1, 12)
    expected_h = Fraction(191, 61) if args.control_bad_constant else Fraction(191, 60)
    lc_q = Fraction(16, 5) - 2
    lc_constant = 12 - 8

    exact_theta_checks = 0
    for j, (p, q) in enumerate(convergents()):
        if j < 3:
            continue
        # |p-q log_2 3| < 1/12, raised to the twelfth power.
        center = 3 ** (12 * q)
        if not ((1 << (12 * p - 1)) < center < (1 << (12 * p + 1))):
            print(f"REAL LEG FAIL: theta bracket j={j}")
            return 1
        exact_theta_checks += 1

    checks = [
        theta_sum_upper == Fraction(4, 15),
        theta_sum_upper < 1,
        t_size,
        h_size,
        h_constant == expected_h,
        lc_q == Fraction(6, 5),
        lc_constant == 4,
        Fraction(6, 5) > 0,
    ]
    if not all(checks):
        if args.control_bad_constant:
            print(
                "CONTROL FLIPPED: 2+11/10+1/12 is 191/60, "
                "not the planted 191/61"
            )
            return 1
        print(f"REAL LEG FAIL: checks={checks}")
        return 1

    print(
        "REAL LEG PASS: 4/15<1, 2/27<3/10, 2/81<3/10, "
        "191/60 exact, and (16/5-2)Q+(12-8)=(6/5)Q+4; "
        f"{exact_theta_checks} theta brackets checked exactly"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

