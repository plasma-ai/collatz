#!/usr/bin/env python3
"""Independent exact checks of Lemma A by Cartesian block generation."""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction


def direct_budget(blocks: tuple[tuple[int, int], ...]) -> Fraction:
    odd_count = 0
    position = 0
    total = Fraction(0)
    for odd_run, even_run in blocks:
        odd_count += odd_run
        position += odd_run
        for _ in range(even_run):
            total += Fraction(1 << position, 3**odd_count)
            position += 1
    return total


def compressed_budget(
    blocks: tuple[tuple[int, int], ...], mutate: bool = False
) -> Fraction:
    prefix_length = 0
    odd_index = 1
    total = Fraction(0)
    for odd_run, even_run in blocks:
        exponent = odd_run + (1 if mutate else 0)
        total += (
            Fraction(3 * (1 << prefix_length), 3**odd_index)
            * (1 - Fraction(1 << exponent, 3**odd_run))
        )
        prefix_length += odd_run + even_run
        odd_index += odd_run
    length = sum(k + e for k, e in blocks)
    odds = sum(k for k, _ in blocks)
    return total + Fraction((1 << length) - 3**odds, 3**odds)


def carry(blocks: tuple[tuple[int, int], ...]) -> int:
    bits = tuple(
        bit
        for k, e in blocks
        for bit in itertools.chain(itertools.repeat(1, k), itertools.repeat(0, e))
    )
    positions = [i for i, bit in enumerate(bits) if bit]
    odds = len(positions)
    return sum(3 ** (odds - 1 - j) * (1 << p) for j, p in enumerate(positions))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-m", type=int, default=5)
    parser.add_argument("--mutate-formula", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.max_m <= 6:
        raise SystemExit("max-m outside audited bound 1..6")

    alphabet = ((1, 1), (1, 3), (2, 1), (2, 2), (3, 1))
    cases = fixed = 0
    for m in range(1, args.max_m + 1):
        for blocks in itertools.product(alphabet, repeat=m):
            actual = direct_budget(blocks)
            claimed = compressed_budget(blocks, mutate=args.mutate_formula)
            if actual != claimed:
                raise AssertionError(
                    f"Lemma A mismatch at blocks={blocks}: {actual} != {claimed}"
                )
            length = sum(k + e for k, e in blocks)
            odds = sum(k for k, _ in blocks)
            delta = (1 << length) - 3**odds
            if delta:
                x = Fraction(carry(blocks), delta)
                if claimed != Fraction(delta, 3**odds) * (x + 1):
                    raise AssertionError(f"fixed-point identity failed at {blocks}")
                fixed += 1
            cases += 1
    print(
        "PASS lemma_a_cartesian "
        f"cases={cases} fixed_point_cases={fixed} max_m={args.max_m}"
    )


if __name__ == "__main__":
    main()
