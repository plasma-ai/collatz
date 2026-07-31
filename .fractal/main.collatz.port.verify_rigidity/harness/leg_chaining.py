#!/usr/bin/env python3
"""C3/C4: chaining, one-index faithfulness, and closing-paragraph attack.

The mathematical tests use only exact translation intervals.  The strongest
attack is logical: noninjectivity of a coordinate does not entail that a
predicate fails to factor through it.  ``--negative-control`` mutates the
lower-bound intersection from max to min and must admit a false translate.
"""

from __future__ import annotations

import argparse
import random

from common import Rung, same_reading, translation_bounds


SPINE = [
    Rung(5, 3),
    Rung(8, 5),
    Rung(19, 12),
    Rung(27, 17),
    Rung(46, 29),
    Rung(65, 41),
    Rung(84, 53),
    Rung(149, 94),
]


def mutated_bounds(ladder: list[Rung], nu: int) -> tuple[int, int]:
    lows = []
    highs = []
    for rung in ladder:
        _, _, index, lifts = rung.read(nu)
        lows.append(-index)
        highs.append(lifts - 1 - index)
    return min(lows), min(highs)


def reaches_one(n: int, cap: int = 10_000) -> bool:
    for _ in range(cap):
        if n == 1:
            return True
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    raise RuntimeError("cap exhausted; no certification returned")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()

    assert all(r.admissible for r in SPINE)
    assert all(
        x.q + 1 + y.q + 1 - 2 < x.m
        for x, y in zip(SPINE, SPINE[1:])
    )

    rng = random.Random(0xC4A1)
    cases = 0
    top = SPINE[-1].m
    for _ in range(240):
        nu = rng.randrange(top)
        lo, hi = (
            mutated_bounds(SPINE, nu)
            if args.negative_control
            else translation_bounds(SPINE, nu)
        )
        assert lo <= 0 <= hi
        for delta in range(lo, hi + 1):
            assert same_reading(SPINE, nu, nu + delta)
        assert not same_reading(SPINE, nu, nu + lo - 1)
        assert not same_reading(SPINE, nu, nu + hi + 1)
        assert hi - lo + 1 <= min(r.q + 1 for r in SPINE)

        # A shared residue and shared lift index at one rung force delta=0.
        base_index = SPINE[0].read(nu)[2]
        pinned = [
            delta
            for delta in range(lo, hi + 1)
            if SPINE[0].read(nu + delta)[2] == base_index
        ]
        assert pinned == [0]
        cases += 1

    # Attack the card's closing inference.  This finite Boolean model is an
    # exact countermodel to "noninjective coordinate => truth noninvariance".
    coordinate = {1: 0, 2: 0}
    predicate = {1: True, 2: True}
    assert coordinate[1] == coordinate[2]
    assert predicate[1] == predicate[2]

    # On the pinned spine the displayed zero fiber is 0..6; all members in
    # the stated positive Collatz domain reach 1.  Thus this fiber supplies
    # ambiguity but no witness for the claimed noninvariance.
    zero_key = tuple(r.read(0)[1] for r in SPINE)
    zero_fiber = [
        n
        for n in range(12)
        if tuple(r.read(n)[1] for r in SPINE) == zero_key
    ]
    assert zero_fiber == list(range(7))
    assert all(reaches_one(n) for n in zero_fiber if n >= 1)

    print("PASS C3 chaining and C4 one-index checks:", cases, "deep cases")
    print(
        "REFUTATION FINDING C4 CLOSING: coordinate noninjectivity alone "
        "does not entail Collatz-truth noninvariance; no witness or proof "
        "for that implication appears on the frozen card"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

