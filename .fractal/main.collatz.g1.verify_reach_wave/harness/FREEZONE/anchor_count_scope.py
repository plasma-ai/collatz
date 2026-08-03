#!/usr/bin/env python3
"""Audit the evidence page's claim that 149,941 checks are anchors."""

from __future__ import annotations

import argparse


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all-odd-control", action="store_true")
    args = ap.parse_args()
    odd_points = 0
    counted = 0
    for seed in range(1, 1501):
        x = seed
        previous_even = True
        for _time in range(200):
            if x & 1:
                odd_points += 1
                if args.all_odd_control or previous_even:
                    counted += 1
                previous_even = False
            else:
                previous_even = True
            x = shortcut(x)
    claimed = 149_941
    reproduced = (
        not args.all_odd_control
        and odd_points == claimed
        and counted != claimed
    )
    print(f"ALL_ODD_CONTROL={args.all_odd_control}")
    print(f"ODD_POINTS={odd_points}")
    print(f"COUNTED_ANCHORS={counted}")
    print(f"PAGE_CLAIMED_ANCHORS={claimed}")
    print(f"CLAIM_IS_ODD_POINT_COUNT={odd_points == claimed}")
    print(f"CLAIM_IS_ANCHOR_COUNT={counted == claimed}")
    print(f"ANCHOR_SCOPE_REFUTATION_REPRODUCED={reproduced}")
    return 0 if reproduced else 1


if __name__ == "__main__":
    raise SystemExit(main())
