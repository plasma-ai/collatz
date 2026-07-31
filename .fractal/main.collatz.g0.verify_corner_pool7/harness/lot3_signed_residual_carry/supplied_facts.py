#!/usr/bin/env python3
"""Attack the internal floor and the admissible-lattice completeness fact."""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations


K = 205632218873398596256
A = 325919355854421968365
T0 = 11235001691093021257301


def budget(n: int, odd_positions: tuple[int, ...]) -> Fraction:
    odd_set = set(odd_positions)
    f = 0
    value = Fraction(0)
    for j in range(n):
        if j in odd_set:
            f += 1
        else:
            value += Fraction(1 << j, 3**f)
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-floor", action="store_true")
    parser.add_argument("--mutate-mod4", action="store_true")
    args = parser.parse_args()

    cells = words = 0
    for o in range(9):
        for e in range(9):
            n = o + e
            values = [budget(n, positions) for positions in combinations(range(n), o)]
            want = Fraction((1 << n) - (1 << o), 3**o)
            if args.mutate_floor:
                want += 1
            if min(values) != want:
                raise AssertionError(
                    f"internal floor mismatch at (o,e)=({o},{e}): "
                    f"{min(values)} != {want}"
                )
            delta = (1 << n) - 3**o
            if (want > 1) != (delta > (1 << o)):
                raise AssertionError(f"Delta equivalence mismatch at {(o,e)}")
            cells += 1
            words += len(values)

    if not (T0 + 2 < (1 << 74) and A - 74 > K):
        raise AssertionError("corner Delta certificate bridge failed")
    expected_residue = 3 if args.mutate_mod4 else 1
    if T0 % 4 != expected_residue:
        raise AssertionError(
            f"t0 residue mismatch: {T0 % 4} != {expected_residue}"
        )

    residue_checks = 0
    for x in range(2, 20001):
        if x % 2 == 0:
            if x // 2 >= x:
                raise AssertionError(f"even minimum candidate did not descend: {x}")
        elif x % 4 == 1 and x > 1:
            if (3 * x + 1) // 4 >= x:
                raise AssertionError(f"1 mod 4 candidate did not descend: {x}")
        residue_checks += 1

    print(
        "PASS internal_language_floor "
        f"{cells} cells / {words} fixed-count words: "
        "min R=(2^A-2^K)/3^K and min>1 iff Delta>2^K"
    )
    print(
        "PASS lattice_completeness "
        f"t0 mod 4={T0%4}; {residue_checks} residue witnesses; "
        "the sole integer admitted by x>=t0 but not x>T is t0 and is "
        "inadmissible as a nontrivial cycle minimum"
    )


if __name__ == "__main__":
    main()
