#!/usr/bin/env python3
"""Independent algebraic search for a gap-1 common-factor counterexample."""

from __future__ import annotations

import argparse
from math import gcd

from l594_common import skeleton_suite, v2


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth-max", type=int, default=64)
    parser.add_argument("--mantissa-max", type=int, default=2**14)
    parser.add_argument(
        "--inject-gap1-common-factor",
        action="store_true",
        help="negative control: append the forbidden hypothetical pair (3,3)",
    )
    args = parser.parse_args()

    skeleton_seeds, skeleton_hops = skeleton_suite()
    print(
        "PASS  saturation_skeletons"
        f" seeds={skeleton_seeds} checked_hops={skeleton_hops}"
        " exponents=64,128,256,1024 offsets=1,3,5"
    )

    candidates = gap1 = failures = 0
    first_failure = None
    for d in range(1, args.depth_max + 1):
        power3 = 3**d
        for m in range(1, args.mantissa_max, 2):
            candidates += 1
            even_exit = power3 * m - 1
            g = v2(even_exit)
            if g != 1:
                continue
            gap1 += 1
            target = even_exit >> 1
            dp = v2(target + 1)
            mp = (target + 1) >> dp
            if gcd(m, mp) != 1:
                failures += 1
                first_failure = first_failure or (d, m, dp, mp)

    if args.inject_gap1_common_factor:
        hypothetical_m, hypothetical_mp = 3, 3
        if gcd(hypothetical_m, hypothetical_mp) != 1:
            failures += 1
            first_failure = first_failure or (
                "injected",
                hypothetical_m,
                hypothetical_mp,
            )

    print(
        f"{'PASS' if failures == 0 else 'FAIL'}  gap1_coprime"
        f" candidates={candidates} gap1={gap1} failures={failures}"
        f" first_failure={first_failure}"
    )
    print("RESULT", "GREEN" if failures == 0 else "RED")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())

