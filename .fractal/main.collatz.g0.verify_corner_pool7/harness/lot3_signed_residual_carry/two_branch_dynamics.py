#!/usr/bin/env python3
"""Exhaustive and deep exact attack on the two residual branches."""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product


def budget(bits: tuple[int, ...]) -> Fraction:
    value = Fraction(0)
    f = 0
    for j, bit in enumerate(bits):
        if bit:
            f += 1
        else:
            value += Fraction(1 << j, 3**f)
    return value


def residual(x: Fraction, c: int, word: tuple[int, ...], i: int) -> Fraction:
    a = len(word)
    k = sum(word)
    f = sum(word[:i])
    delta = Fraction((1 << a) - 3**k, 3**k)
    return Fraction(3**f, 1 << i) * (
        c * delta * (x + c) - budget(word[:i])
    )


def check_word(
    word: tuple[int, ...], x: Fraction, c: int, mutate_even: bool
) -> tuple[int, int]:
    odd = even = 0
    for i, bit in enumerate(word):
        h = residual(x, c, word, i)
        h_next = residual(x, c, word, i + 1)
        if bit:
            predicted = Fraction(3, 2) * h
            odd += 1
        else:
            predicted = (h + (1 if mutate_even else -1)) / 2
            even += 1
        if h_next != predicted:
            raise AssertionError(
                f"branch mismatch word={word} i={i} bit={bit}: "
                f"actual={h_next}, predicted={predicted}"
            )
        inverse = Fraction(2, 3) * h_next if bit else 1 + 2 * h_next
        if inverse != h:
            raise AssertionError(f"inverse branch mismatch word={word} i={i}")
    return odd, even


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-len", type=int, default=12)
    parser.add_argument("--mutate-even-branch", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.max_len <= 16:
        raise SystemExit("--max-len must be in [1,16]")

    words = transitions = odd = even = 0
    for n in range(args.max_len + 1):
        for word in product((0, 1), repeat=n):
            o, e = check_word(
                word,
                Fraction((1 << 91) + 17 * n + words, 5),
                -1 if words & 1 else 1,
                args.mutate_even_branch,
            )
            words += 1
            transitions += n
            odd += o
            even += e

    state = 0x9E3779B97F4A7C15
    for sample in range(256):
        bits = []
        for _ in range(128):
            state ^= (state << 7) & ((1 << 64) - 1)
            state ^= state >> 9
            bits.append(state & 1)
        o, e = check_word(
            tuple(bits),
            Fraction((1 << 180) + state + sample, 7),
            -1 if sample & 1 else 1,
            args.mutate_even_branch,
        )
        transitions += 128
        odd += o
        even += e

    if not odd or not even:
        raise AssertionError("a branch was not exercised")
    print(
        "PASS two_branch_exact_case_split "
        f"{words} exhaustive words through {args.max_len}, "
        f"{transitions} transitions including 256 depth-128 words; "
        f"odd={odd}, even={even}, no third case"
    )


if __name__ == "__main__":
    main()
