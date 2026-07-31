#!/usr/bin/env python3
"""Combination/numerator attack on the carry grammar and injectivity."""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations
from math import comb


def numerator(n: int, odd_positions: tuple[int, ...]) -> int:
    odd_set = set(odd_positions)
    o = len(odd_positions)
    f = 0
    value = 0
    for j in range(n):
        if j in odd_set:
            f += 1
        else:
            value += (1 << j) * 3 ** (o - f)
    return value


def valuation2(value: int) -> int:
    if value == 0:
        raise ValueError("v2(0) is handled as the no-even boundary")
    return (value & -value).bit_length() - 1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-len", type=int, default=14)
    parser.add_argument("--mutate-branch", action="store_true")
    parser.add_argument("--mutate-count", action="store_true")
    args = parser.parse_args()
    if not 0 <= args.max_len <= 17:
        raise SystemExit("--max-len must be in [0,17]")

    cells: dict[tuple[int, int], set[Fraction]] = {}
    words = valuations = 0
    for n in range(args.max_len + 1):
        for o in range(n + 1):
            seen: dict[int, tuple[int, ...]] = {}
            for positions in combinations(range(n), o):
                num = numerator(n, positions)
                if num in seen:
                    raise AssertionError(
                        f"collision in cell {(o, n-o)}: {seen[num]} and {positions}"
                    )
                seen[num] = positions
                e = n - o
                if e:
                    first_even = next(j for j in range(n) if j not in positions)
                    if valuation2(num) != first_even:
                        raise AssertionError(
                            f"v2 mismatch at n={n}, odds={positions}, N={num}"
                        )
                    valuations += 1
                elif num != 0:
                    raise AssertionError("all-odd boundary must have budget zero")
            expected = comb(n, o) + (1 if args.mutate_count else 0)
            if len(seen) != expected:
                raise AssertionError(
                    f"binomial mismatch cell={(o,n-o)} actual={len(seen)} "
                    f"expected={expected}"
                )
            cells[(o, n - o)] = {
                Fraction(value, 3**o) for value in seen
            }
            words += len(seen)

    grammar_cells = 0
    for total in range(1, args.max_len + 1):
        for o in range(total + 1):
            e = total - o
            odd_branch: set[Fraction] = set()
            even_branch: set[Fraction] = set()
            if o:
                odd_branch = {Fraction(2, 3) * x for x in cells[(o - 1, e)]}
            if e:
                coefficient = 1 if args.mutate_branch else 2
                even_branch = {1 + coefficient * x for x in cells[(o, e - 1)]}
            if odd_branch & even_branch:
                raise AssertionError(f"branch collision at {(o,e)}")
            if odd_branch | even_branch != cells[(o, e)]:
                raise AssertionError(f"grammar union mismatch at {(o,e)}")
            want_min = Fraction((1 << o) * ((1 << e) - 1), 3**o)
            if min(cells[(o, e)]) != want_min:
                raise AssertionError(f"minimum mismatch at {(o,e)}")
            grammar_cells += 1

    print(
        "PASS grammar_injectivity_by_common_numerator "
        f"{words} words, {len(cells)} cells through length {args.max_len}, "
        f"{valuations} first-even valuations, {grammar_cells} disjoint unions"
    )
    print(
        "DISJOINT grammar route: fixed-count combinations and common-denominator "
        "integer numerators, versus author product enumeration with Fraction budgets"
    )


if __name__ == "__main__":
    main()
