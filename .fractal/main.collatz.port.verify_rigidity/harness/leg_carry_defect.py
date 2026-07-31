#!/usr/bin/env python3
"""C5: interval-arithmetic audit of the one-carry defect.

Fibers are obtained from solved interval endpoints, not residue-tuple seed
enumeration.  ``--negative-control`` changes the no-carry test from ``<`` to
``<=``; the exact boundary start+ell-1=2^s must then fail.
"""

from __future__ import annotations

import argparse
import random

from common import Rung


def audit(rung: Rung, s: int, nonstrict: bool = False) -> int:
    assert 1 << s >= rung.q + 1
    ambiguous = 0
    for residue in range(rung.d):
        lo, hi = rung.interval_for_residue(residue)
        windows = {lo >> s, hi >> s}
        count = len(windows)
        lowbits = lo % (1 << s)
        lhs = lowbits + (hi - lo)
        predicted_one = lhs <= (1 << s) if nonstrict else lhs < (1 << s)
        assert (count == 1) == predicted_one, (
            rung,
            s,
            residue,
            lo,
            hi,
            lhs,
        )
        assert count <= 2
        ambiguous += count == 2
    return ambiguous


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()

    expected = {
        (8, 5, 5): 7,
        (8, 5, 6): 3,
        (8, 5, 7): 1,
        (19, 12, 7): 4040,
        (19, 12, 8): 2020,
        (19, 12, 9): 1010,
    }
    got = {}
    for (a, k, s), want in expected.items():
        got[(a, k, s)] = audit(
            Rung(a, k), s, nonstrict=args.negative_control
        )
        assert got[(a, k, s)] == want

    # At the deep rung the proof is endpoint-local, so five adversarial
    # residues and 100 deterministic residues exercise 149-bit arithmetic.
    deep = Rung(149, 94)
    s = (deep.q + 1 - 1).bit_length()
    rng = random.Random(0xCA227)
    residues = {
        0,
        1,
        deep.s - 1,
        deep.s,
        deep.d - 1,
        *(rng.randrange(deep.d) for _ in range(100)),
    }
    for residue in residues:
        lo, hi = deep.interval_for_residue(residue)
        assert hi - lo + 1 <= 1 << s
        assert len({lo >> s, hi >> s}) <= 2
        no_carry = (lo % (1 << s)) + (hi - lo) < 1 << s
        assert (len({lo >> s, hi >> s}) == 1) == no_carry

    print("PASS C5 carry defect counts:", got, "deep probes:", len(residues))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

