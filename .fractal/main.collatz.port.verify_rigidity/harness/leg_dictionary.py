#!/usr/bin/env python3
"""C1: exact coordinate-dictionary audit.

This route uses quotient/remainder identities and inverse multiplication,
not the author's residue-tuple tables.  A failing input is exposed by
``--negative-control``: it mutates ``r < S`` to ``r <= S`` and must fail at
the boundary residue r=S.
"""

from __future__ import annotations

import argparse
import random

from common import Rung


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()

    checked = 0
    for a in range(3, 15):
        for k in range(1, 12):
            rung = Rung(a, k)
            if not rung.admissible:
                continue
            assert rung.m == rung.q * rung.d + rung.s
            assert 0 < rung.s < rung.d
            assert pow(rung.d, -1, rung.m) * rung.d % rung.m == 1
            for residue in range(rung.d):
                expected = rung.q + int(
                    residue <= rung.s
                    if args.negative_control
                    else residue < rung.s
                )
                actual = sum(
                    1
                    for i in range(rung.q + 1)
                    if residue + i * rung.d < rung.m
                )
                assert expected == actual, (
                    a,
                    k,
                    residue,
                    rung.s,
                    expected,
                    actual,
                )
            checked += 1

    rng = random.Random(0xC011A72)
    large = 0
    for _ in range(160):
        a = rng.randrange(64, 1025)
        # The largest K with 3^K < 2^(A-1) gives an admissible rung.
        k = 1
        while 3 ** (k + 1) < 1 << (a - 1):
            k += 1
        rung = Rung(a, k)
        assert rung.admissible
        nu = rng.getrandbits(a + 130) - rng.getrandbits(a + 130)
        xhat, residue, index, lifts = rung.read(nu)
        assert 0 <= xhat < rung.m
        assert xhat == residue + index * rung.d
        assert 0 <= index < lifts
        recovered = xhat * pow(rung.d, -1, rung.m) % rung.m
        assert recovered == nu % rung.m
        large += 1

    print(
        "PASS C1 dictionary:",
        checked,
        "small admissible rungs and",
        large,
        "fixed-seed big-integer cases",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

