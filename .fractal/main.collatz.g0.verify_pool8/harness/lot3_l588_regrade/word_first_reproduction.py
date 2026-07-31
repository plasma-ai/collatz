#!/usr/bin/env python3
"""Exact word-first reproduction of L588's small finite attack inventory."""

from __future__ import annotations

import argparse
import math
import sys
from collections.abc import Iterator


X_WORD = 8_320_000_000_000_000_000_000


def positive_compositions(total: int, length: int) -> Iterator[tuple[int, ...]]:
    """Generate recursively, not by the author's starting-integer route."""

    if length == 1:
        yield (total,)
        return
    for first in range(1, total - length + 2):
        for tail in positive_compositions(total - first, length - 1):
            yield (first,) + tail


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects positive input")
    return (n & -n).bit_length() - 1


def iterate(x: int, steps: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    letters: list[int] = []
    values: list[int] = []
    for _ in range(steps):
        z = 3 * x + 1
        a = v2(z)
        x = z >> a
        letters.append(a)
        values.append(x)
    return tuple(letters), tuple(values)


def word_data(word: tuple[int, ...]) -> tuple[int, int, tuple[int, ...]]:
    c = 0
    rho = 0
    heights: list[int] = []
    for a in word:
        rho = 3 * rho + (1 << c)
        c += a
        heights.append(c)
    return c, rho, tuple(heights)


def first_word_descent(heights: tuple[int, ...]) -> int | None:
    return next(
        (
            j
            for j, c in enumerate(heights, 1)
            if (1 << c) > 3**j
        ),
        None,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        action="store_true",
        help="incorrectly solve the word class modulo 2^c instead of 2^(c+1)",
    )
    args = parser.parse_args()
    max_length = 8
    excess = 8
    expected = sum(math.comb(j + excess, j) for j in range(1, max_length + 1))
    rows = residue_failures = identity_failures = predicate_failures = 0
    ascent_checks = framed_checks = first_descent_checks = 0

    for j in range(1, max_length + 1):
        p3 = 3**j
        for total in range(j, j + excess + 1):
            for word in positive_compositions(total, j):
                rows += 1
                c, rho, heights = word_data(word)
                modulus = 1 << (c if args.control else c + 1)
                residue = ((1 << c) - rho) * pow(p3, -1, modulus) % modulus
                if residue == 0 or residue % 2 == 0:
                    residue_failures += 1
                    continue
                observed_word, observed_values = iterate(residue, j)
                if observed_word != word:
                    residue_failures += 1
                    continue
                if (1 << c) * observed_values[-1] != p3 * residue + rho:
                    identity_failures += 1

                true_period = 1 << (c + 1)
                lift = max(0, (X_WORD - residue) // true_period + 1)
                x = residue + lift * true_period
                lifted_word, values = iterate(x, j)
                if lifted_word != word:
                    residue_failures += 1
                    continue

                word_descent = (1 << c) > p3
                if not word_descent:
                    ascent_checks += 1
                    if not values[-1] > x:
                        predicate_failures += 1
                if min((x,) + values[:-1]) > X_WORD:
                    framed_checks += 1
                    if (values[-1] < x) != word_descent:
                        predicate_failures += 1
                if first_word_descent(heights) == j:
                    first_descent_checks += 1
                    if not (
                        all(value > x for value in values[:-1])
                        and values[-1] < x
                    ):
                        predicate_failures += 1

    expected_counts = (24_309, 953, 922, 609)
    actual_counts = (rows, ascent_checks, framed_checks, first_descent_checks)
    ok = (
        actual_counts == expected_counts
        and rows == expected
        and residue_failures == 0
        and identity_failures == 0
        and predicate_failures == 0
    )
    print(f"WORD_ROWS={rows}/{expected}")
    print(
        "PREDICATE_COUNTS="
        f"ascent={ascent_checks} framed={framed_checks} "
        f"first_descent={first_descent_checks}"
    )
    print(f"RESIDUE_FAILURES={residue_failures}")
    print(f"IDENTITY_FAILURES={identity_failures}")
    print(f"PREDICATE_FAILURES={predicate_failures}")
    print(f"CONTROL_WRONG_MODULUS={args.control}")
    print("VERDICT=" + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
