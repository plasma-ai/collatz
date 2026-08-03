#!/usr/bin/env python3
"""Exact attack on the printed R2 slack and climb-cap implication."""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction


def ln2_bounds(terms: int = 80) -> tuple[Fraction, Fraction]:
    z = Fraction(1, 3)
    z2 = z * z
    power = z
    total = Fraction(0)
    for n in range(terms):
        total += power / (2 * n + 1)
        power *= z2
    tail = power / ((2 * terms + 1) * (1 - z2))
    return 2 * total, 2 * (total + tail)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    if not args.root:
        raise AssertionError("explicit extraction root required")

    l2_lo, l2_hi = ln2_bounds()
    u = Fraction(1, 2**73)
    # ln(1+u) > u/(1+u), and 1/(1+u) > ln 2, so log_2(1+u)>u.
    printed_bound_false = Fraction(1, 1) / (1 + u) > l2_hi
    # ln(1+u)<u and ln2>1/2, so log_2(1+u)<2u=2^-72.
    repaired_bound_safe = l2_lo > Fraction(1, 2)
    if args.control:
        printed_bound_false = False
    if not printed_bound_false or not repaired_bound_safe:
        print("FAIL slack direction/control")
        return 1

    # A genuine exact block segment in the page's size regime makes the
    # local "additive term costs < 2^-73 bits" assertion fail, rather than
    # merely falsifying its displayed auxiliary inequality.
    t0 = 11235001691093021257301
    y_next = t0 + 2
    e, k = 3, 1
    z = (2**e * y_next + 1) // 3
    y_prev = 2**k * z - 1
    if not (
        3**k * z == 2**e * y_next + 1
        and (y_prev + 1) % 2 == 0
        and (y_prev + 1) % 4 != 0
        and (3 * y_prev + 1) // 2 == 2**e * y_next
        and y_prev > y_next > t0
    ):
        print("FAIL exact block witness construction")
        return 1
    relative_additive = Fraction(2**e - 1, 2**e * y_next + 1)
    # ln(1+r) > r/(1+r); compare that exact lower bound to u*ln2_hi.
    if not relative_additive / (1 + relative_additive) > u * l2_hi:
        print("FAIL exact block witness logarithmic comparison")
        return 1

    # The cap omission is already exact at n=2.  From
    # W2 <= delta*w - 1 + eps, the sum is (1+delta)w-1+eps,
    # while the page's displayed cap is (1+delta)w-1.
    delta_probe = Fraction(3, 2)
    w = Fraction(100)
    eps = Fraction(1, 2**70)
    printed_cap = (1 + delta_probe) * w - 1
    recurrence_cap = printed_cap + eps
    if recurrence_cap - printed_cap != eps:
        print("FAIL n=2 cap witness")
        return 1

    # Exhaustive exact direction check for the nu split on a small grid.
    # Small entries lie in [x,Y], large entries exceed Y.
    x, y = Fraction(2), Fraction(10)
    split_cases = 0
    for m in range(1, 7):
        for nu in range(1, m + 1):
            for small in itertools.product((Fraction(2), Fraction(5), Fraction(10)), repeat=nu):
                for large in itertools.product((Fraction(11), Fraction(13)), repeat=m - nu):
                    values = small + large
                    reciprocal_sum = sum((1 / v for v in values), Fraction(0))
                    upper = Fraction(nu, 1) / x + Fraction(m - nu, 1) / y
                    if reciprocal_sum > upper:
                        print("FAIL nu-split bound direction")
                        return 1
                    split_cases += 1

    print("PASS slack_attack (expected refutation surface found)")
    print("  exact witness: log2(1+2^-73) > 2^-73, not < 2^-73")
    print(
        "  exact block: "
        f"y_prev={y_prev}, k=1, e=3, y_next={y_next}; "
        "its additive log-cost is >2^-73"
    )
    print("  safe local repair: log2(1+2^-73) < 2^-72 (author engine uses 2^-70)")
    print(f"  n=2 recurrence-only cap misses exactly eps=2^-70 ({eps})")
    print(f"  nu-split direction checked on {split_cases} exact assignments")
    print("VERDICT_SURFACE refuted-as-stated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
