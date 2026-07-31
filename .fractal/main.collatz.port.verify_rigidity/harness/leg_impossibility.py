#!/usr/bin/env python3
"""C6: symbolic 0/1 collision and tight-rung existence.

The proof face is the identities Xhat(0)=0 and Xhat(1)=D with 0<D<2^A.
``--negative-control`` corrupts the second identity to D+1 and must fail.
"""

from __future__ import annotations

import argparse

from common import Rung


def largest_power_below_half(a: int) -> int:
    k = 1
    while 3 ** (k + 1) < 1 << (a - 1):
        k += 1
    return k


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()

    scales = 0
    for a in list(range(3, 130)) + [257, 521, 1024, 2048]:
        k = largest_power_below_half(a)
        rung = Rung(a, k)
        assert rung.admissible
        assert rung.m // rung.d == 1
        assert (rung.m + rung.d - 1) // rung.d == 2
        x0, r0, i0, ell0 = rung.read(0)
        x1, r1, i1, ell1 = rung.read(1)
        expected_x1 = rung.d + int(args.negative_control)
        assert x0 == 0
        assert x1 == expected_x1
        assert r0 == r1 == 0
        assert (i0, i1) == (0, 1)
        assert min(ell0, ell1) >= 2
        scales += 1

    print(
        "PASS C6 symbolic collision and tight construction at",
        scales,
        "scales through A=2048",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

