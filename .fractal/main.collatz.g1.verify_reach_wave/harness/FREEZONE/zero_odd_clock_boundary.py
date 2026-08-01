#!/usr/bin/env python3
"""Reproduce the O=0 boundary omitted by the 'at every anchor' ratio."""

from __future__ import annotations

import argparse
from fractions import Fraction


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--odd-count", type=int, default=0)
    args = ap.parse_args()
    seed = 1
    depth = (seed + 1 & -(seed + 1)).bit_length() - 1
    undefined = False
    try:
        Fraction(depth, args.odd_count)
    except ZeroDivisionError:
        undefined = True
    first_anchor_data = args.odd_count == 0 and depth == 1
    reproduced = first_anchor_data and undefined
    print(f"SEED={seed}")
    print(f"FIRST_ANCHOR_DEPTH={depth}")
    print(f"ODD_COUNT={args.odd_count}")
    print(f"D_OVER_O_UNDEFINED={undefined}")
    print(f"EVERY_ANCHOR_RATIO_BOUNDARY_REFUTED={reproduced}")
    return 0 if reproduced else 1


if __name__ == "__main__":
    raise SystemExit(main())
