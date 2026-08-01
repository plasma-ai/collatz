#!/usr/bin/env python3
"""Independent exact reproduction by downward demand search and orbit checks."""

from __future__ import annotations

import argparse
from fractions import Fraction


EXPECTED = {
    10: (16, 9, 10, 19, 96),
    20: (33, 19, 21, 38, 197),
    40: (66, 39, 43, 79, 397),
    100: (166, 99, 110, 199, 997),
}


def min_depth(odd: int, predicate, hi: int) -> int | None:
    """Binary-search the first demanded depth, without using d_max/bit_length."""
    if not predicate(odd, hi):
        return None
    lo = 0
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if predicate(odd, mid):
            hi = mid
        else:
            lo = mid
    return hi


def downward_window(bits: int, predicate, upper: int) -> int:
    """Search O downward and test the least demanded d against the ceiling."""
    seed_plus_one = 1 << bits
    for odd in range(upper, 0, -1):
        # d=2*upper+bits is a deliberately loose finite search ceiling.
        demanded = min_depth(odd, predicate, 2 * upper + bits)
        if demanded is None:
            continue
        if (1 << (demanded + odd)) <= 3**odd * seed_plus_one:
            return odd
    return 0


def strip(odd: int, depth: int) -> bool:
    return 3 ** (41 * odd) < (1 << (55 * depth))


def conductor(odd: int, depth: int) -> bool:
    return (1 << depth) > 3**odd


def face(eps: Fraction):
    num, den = eps.numerator, eps.denominator

    def pred(odd: int, depth: int) -> bool:
        return (1 << (den * depth + num * odd)) > 3 ** (den * odd)

    return pred


def table() -> dict[int, tuple[int, ...]]:
    got = {}
    for bits in EXPECTED:
        # Exact algebra gives these no-hit upper bounds; start there and search
        # down, unlike the author's upward capped scan.
        strip_w = downward_window(bits, strip, 2 * bits)
        conductor_w = downward_window(bits, conductor, bits)
        w10 = downward_window(bits, face(Fraction(1, 10)), (10 * bits) // 9 + 1)
        w12 = downward_window(bits, face(Fraction(1, 2)), 2 * bits)
        w910 = downward_window(bits, face(Fraction(9, 10)), 10 * bits)
        got[bits] = (strip_w, conductor_w, w10, w12, w910)
    return got


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 requires a positive integer")
    return (n & -n).bit_length() - 1


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def saturation_checks(rhs_minus_one_control: bool) -> tuple[int, int, bool]:
    checks = anchors = 0
    all_ok = True
    for bits in (96, 128):
        for offset in (1, 3, 5):
            seed = (1 << bits) - offset
            x, odd = seed, 0
            previous_even = True
            for time in range(512):
                rhs_seed = seed if rhs_minus_one_control else seed + 1
                odd_ok = (1 << odd) * (x + 1) <= 3**odd * rhs_seed
                elapsed_ok = (x + 1) * (1 << (2 * time - odd)) <= 3**time * rhs_seed
                all_ok &= odd_ok and elapsed_ok
                checks += 2
                if x & 1:
                    depth = v2(x + 1)
                    if previous_even:
                        anchors += 1
                        anchor_ok = (1 << (depth + odd)) <= 3**odd * rhs_seed
                        all_ok &= anchor_ok
                        if time == 0 and offset == 1 and not rhs_minus_one_control:
                            all_ok &= (1 << (depth + odd)) == 3**odd * rhs_seed
                    odd += 1
                    previous_even = False
                else:
                    previous_even = True
                x = shortcut(x)
    return checks, anchors, all_ok


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rhs-minus-one-control", action="store_true")
    args = ap.parse_args()

    got = table()
    table_ok = got == EXPECTED
    power_brackets = (
        2**15849 < 3**10000
        and 2**158497 > 3**100000
        and Fraction(16762, 10000) < Fraction(275000, 164057)
        and Fraction(2750000, 1640521) < Fraction(16763, 10000)
    )
    # The endpoints in the page are exactly the two transformed brackets.
    endpoints_exact = (
        Fraction(55, 1) / (Fraction(55, 1) - 14 * Fraction(15849, 10000))
        == Fraction(275000, 164057)
        and Fraction(55, 1) / (Fraction(55, 1) - 14 * Fraction(158497, 100000))
        == Fraction(2750000, 1640521)
    )
    checks, anchors, saturation_ok = saturation_checks(args.rhs_minus_one_control)
    overall = table_ok and power_brackets and endpoints_exact and saturation_ok

    for bits, values in got.items():
        print(f"BITS={bits} WINDOWS={values} EXPECTED={EXPECTED[bits]}")
    print(f"TABLE_20_INTEGERS_MATCH={table_ok}")
    print(f"POWER_AND_RATIONAL_BRACKETS_EXACT={power_brackets and endpoints_exact}")
    print(f"SATURATION_ORBIT_CHECKS={checks}")
    print(f"SATURATION_ANCHORS={anchors}")
    print(f"SATURATION_RHS_MINUS_ONE_CONTROL={args.rhs_minus_one_control}")
    print(f"SATURATION_CHECKS_PASS={saturation_ok}")
    print(f"DISJOINT_REPRODUCTION_PASS={overall}")
    return 0 if overall else 1


if __name__ == "__main__":
    raise SystemExit(main())
