#!/usr/bin/env python3
"""Disjoint min-rotation check using all cyclic carry numerators."""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction


BASIC = ((5, 1), (5, 2), (6, 1), (6, 2))


def bits(blocks: tuple[tuple[int, int], ...]) -> tuple[int, ...]:
    return tuple(
        bit
        for k, e in blocks
        for bit in itertools.chain(itertools.repeat(1, k), itertools.repeat(0, e))
    )


def carry(word: tuple[int, ...]) -> int:
    positions = [i for i, bit in enumerate(word) if bit]
    odds = len(positions)
    return sum(3 ** (odds - 1 - j) * (1 << p) for j, p in enumerate(positions))


def rotation_values(word: tuple[int, ...]) -> list[Fraction]:
    odds = sum(word)
    delta = (1 << len(word)) - 3**odds
    if delta <= 0:
        raise ValueError("nonpositive cell delta")
    return [
        Fraction(carry(word[offset:] + word[:offset]), delta)
        for offset in range(len(word))
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-knobs", type=int, default=5)
    parser.add_argument("--mutate-predicate", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.max_knobs <= 6:
        raise SystemExit("max-knobs outside audited bound 1..6")

    tested = rotations = 0
    for knobs_count in range(1, args.max_knobs + 1):
        for knobs in itertools.product(BASIC, repeat=knobs_count):
            k_last = 41 - sum(k for k, _ in knobs)
            e_last = 24 - sum(e for _, e in knobs)
            if min(k_last, e_last) < 1:
                continue
            blocks = tuple(knobs) + ((k_last, e_last),)
            hypotheses = all(
                3**k > 2 ** (k + e) for k, e in blocks[:-1]
            )
            if args.mutate_predicate and blocks[0] == (5, 1):
                hypotheses = False
            if not hypotheses:
                raise AssertionError(f"ascending-comb predicate failed at {blocks}")
            values = rotation_values(bits(blocks))
            minimum = min(values)
            minimizers = [i for i, value in enumerate(values) if value == minimum]
            if minimizers != [0]:
                raise AssertionError(
                    f"min rotation not unique at zero: {blocks}, {minimizers}"
                )
            tested += 1
            rotations += len(values)

    # Equality/tie boundary: a periodic word lies outside the strict-growth
    # hypotheses and has multiple equivalent rotations.  The checker must see
    # the tie rather than silently treating it as strict membership.
    periodic = bits(((1, 1), (1, 1)))
    periodic_values = rotation_values(periodic)
    ties = [i for i, value in enumerate(periodic_values) if value == min(periodic_values)]
    if len(ties) < 2:
        raise AssertionError("periodic equality/tie boundary was not exercised")

    # Universal corner hypotheses need no random sampling: every first-91
    # letter belongs to BASIC, and the absorbing runs remain positive.
    k92_min = 205632218873398596256 - 91 * max(k for k, _ in BASIC)
    e92_min = 120287136981023372109 - 91 * max(e for _, e in BASIC)
    if min(k92_min, e92_min) < 1:
        raise AssertionError("corner absorbing block can be nonpositive")
    if not all(3**k > 2 ** (k + e) for k, e in BASIC):
        raise AssertionError("corner alphabet violates the strict-growth regime")

    print(
        "PASS membership_by_rotations "
        f"words={tested} rotation_values={rotations} max_knobs={args.max_knobs} "
        f"periodic_ties={ties}"
    )
    print(
        "DISJOINT membership route: direct carry numerator for every cyclic "
        "rotation; author route simulates the rational T-orbit step by step"
    )


if __name__ == "__main__":
    main()
