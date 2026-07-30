#!/usr/bin/env python3
"""Reverse-direction construction and boundary attack on the witness bracket."""

from __future__ import annotations

import argparse

from l594_common import skeleton_suite


DEPTHS = (6, 10, 20, 40, 80, 128, 256)


def ceil_log2_power3(d: int) -> int:
    p3 = 3**d
    return (p3 - 1).bit_length()


def reverse_construct(d: int, landing_depth: int) -> tuple[int, int]:
    """Choose m' modulo 3^d first, then recover m from the hop identity."""
    modulus = 3**d
    scale = 2 ** (landing_depth + 1)
    mp = pow(scale, -1, modulus)
    if mp % 2 == 0:
        mp += modulus
    numerator = scale * mp - 1
    if numerator % modulus:
        raise AssertionError("reverse congruence failed")
    m = numerator // modulus
    if m % 2 == 0:
        raise AssertionError("recovered mantissa is not odd")
    return m, mp


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--target-shift",
        type=int,
        default=0,
        help="negative control: shift the claimed landing-depth target",
    )
    args = parser.parse_args()

    skeleton_seeds, skeleton_hops = skeleton_suite()
    print(
        "PASS  saturation_skeletons"
        f" seeds={skeleton_seeds} checked_hops={skeleton_hops}"
        " exponents=64,128,256,1024 offsets=1,3,5"
    )

    failures = 0
    for d in DEPTHS:
        dp = ceil_log2_power3(d)
        target_depth = dp + args.target_shift
        m, mp = reverse_construct(d, target_depth)
        identity = mp * 2 ** (target_depth + 1) == 3**d * m + 1
        bracket = mp < m < 4 * mp

        low_m, low_mp = reverse_construct(d, dp - 2)
        high_m, high_mp = reverse_construct(d, dp + 1)
        lower_side_fails_decrease = low_m < low_mp
        upper_side_fails_two_bit_cap = high_m > 4 * high_mp
        good = (
            identity
            and bracket
            and lower_side_fails_decrease
            and upper_side_fails_two_bit_cap
        )
        failures += int(not good)
        print(
            f"{'PASS' if good else 'FAIL'}  d={d} ceil={dp}"
            f" target={target_depth} bracket={bracket}"
            f" lower_side_m_lt_mp={lower_side_fails_decrease}"
            f" upper_side_m_gt_4mp={upper_side_fails_two_bit_cap}"
        )

    print("RESULT", "GREEN" if failures == 0 else "RED")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
