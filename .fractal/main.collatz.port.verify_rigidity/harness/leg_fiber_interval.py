#!/usr/bin/env python3
"""C2/C7 structurally disjoint fiber reconstruction.

Author route: enumerate every seed and bucket residue tuples.
This route: solve ``floor(DR/2^A)`` from a modular equation, then recover
each fiber as a closed integer interval by two ceiling divisions.  It never
scans seeds to discover a fiber.  The modulus A=11 was not among the author's
fixed exhaustive moduli.  ``--negative-control`` shifts every upper endpoint
by one and must destroy the interval partition.
"""

from __future__ import annotations

import argparse

from common import Rung


def audit_rung(rung: Rung, mutate: bool) -> tuple[int, int]:
    intervals = []
    for residue in range(rung.d):
        lo, hi = rung.interval_for_residue(
            residue, mutate_upper=mutate
        )
        intervals.append((lo, hi, residue))
        assert hi - lo + 1 == rung.q + int(residue < rung.s)
        for endpoint in (lo, hi):
            assert rung.read(endpoint)[1] == residue
        if lo:
            assert rung.read(lo - 1)[1] != residue
        if hi + 1 < rung.m:
            assert rung.read(hi + 1)[1] != residue

    ordered = sorted(intervals)
    assert ordered[0][0] == 0
    assert ordered[-1][1] == rung.m - 1
    assert all(
        left[1] + 1 == right[0]
        for left, right in zip(ordered, ordered[1:])
    )
    assert sum(hi - lo + 1 for lo, hi, _ in ordered) == rung.m
    return len(intervals), max(hi - lo + 1 for lo, hi, _ in intervals)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()

    # A=11 is deliberately outside the author's 8/15/16/19/21 inventory.
    rungs = [Rung(5, 3), Rung(8, 5), Rung(10, 5), Rung(11, 1)]
    results = []
    for rung in rungs:
        assert rung.admissible
        results.append(
            (
                (rung.a, rung.k, rung.d),
                audit_rung(rung, args.negative_control),
            )
        )

    # Huge endpoints exercise the same lattice reconstruction without a scan.
    deep = Rung(149, 94)
    assert deep.admissible
    probes = [0, 1, deep.s - 1, deep.s, deep.d - 1]
    for residue in probes:
        lo, hi = deep.interval_for_residue(residue)
        assert deep.read(lo)[1] == deep.read(hi)[1] == residue
        assert hi - lo + 1 == deep.q + int(residue < deep.s)

    print("PASS interval/lattice fiber reconstruction:", results)
    print("DISJOINT: no seed table was used to discover any interval")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

