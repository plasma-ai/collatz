#!/usr/bin/env python3
"""Exact logical controls for the two missing implications in [05-A]."""

import argparse


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--smooth-exponent", type=int, required=True)
    args = ap.parse_args()
    assert args.smooth_exponent >= 100

    # Smoothness alone supplies no size bound: 5^M is 5-smooth but can exceed
    # any fixed cbar^pi(5).  Take cbar=2^71 and pi(5)=3.
    cbar = 1 << 71
    c = pow(5, args.smooth_exponent)
    assert c > pow(cbar, 3)

    # A max-fiber upper bound C=1.1 does not give a lower bound at a specified
    # target.  Eleven residue classes, total 110: target 0 empty, all ten
    # others have 11.  Mean is 10 and max/mean=11/10.
    fibers = [0] + [11] * 10
    assert sum(fibers) == 110
    assert max(fibers) * 10 == 11 * (sum(fibers) // 11)
    assert fibers[0] == 0

    print("[05-A] logical-gap controls")
    print(f"5^{args.smooth_exponent} is 5-smooth and exceeds (2^71)^pi(5)=(2^71)^3")
    print("fiber vector [0,11,...,11]: max/mean=11/10 but the specified target is empty")
    print("RESULT: PASS (smoothness needs a hard size cap; upper uniformity gives no target lower bound)")


if __name__ == "__main__":
    main()
