#!/usr/bin/env python3
"""Exact checks of the steps in the proof of L13558 (the balanced plateau at every length).

All arithmetic is exact, in integers and fractions; the random samples use a
fixed seed. Clause (a) and Lemma 3.1 are checked exhaustively at small sizes;
clause (c) is checked through its proof, on plateaus of up to 200 blocks.

Checks:

1. Identity (1.1) and inequality (1.2), on 400 random words (100 with
   --quick), each with the integer below 2^length that follows it.
2. Lemma 2.1, on 200 random pairs X, Y with 3^K > 2^|Y| (60 with --quick):
   the rational -b/a follows the first |X| + 6 |Y| letters of X Y Y ...,
   it is negative, and a + b <= 3^(k_X + K) (2^(N_X + N_Y) + 1).
3. Clause (a), exhaustively: for 40 pairs X, Y (12 with --quick) and a
   prefix of length L <= 26, no pair of integers p, s >= 1 with
   p = r s mod 2^L and max(p, s) < 2^L / (a + b) exists, where r is the
   class of the followers; every s below that bound is tried.
4. Lemma 3.1 and clause (b), on every binary word of length at most 14
   (12 with --quick): a balanced word has at most n + 1 factors of each
   length n, and two equal factors of length floor((M - 1)/2) that start
   at i < j <= floor((M - 1)/2) + 1.
5. Clause (c), through its proof, for d = 4, 5, 7 and 12, the lengths
   M = 1, 2, 3, 10, 57 and 200 (up to 57 with --quick) and mechanical
   words of seven slopes: the word is balanced, clause (b) gives i < j,
   the rational -b/a of the blocks follows the first j + n blocks, and
   2^L / (a + b) is at least 2^((1 - alpha/2) d M - d - 2), compared as
   integers. Also 3^d > 2^(d + 2) for 4 <= d <= 40, and not at d = 3.
6. Clause (c) on small plateaus, exhaustively: for d = 4 and every
   balanced word of length M <= 6, no pair p, s >= 1 with p = r s modulo
   2^L has max(p, s) below 2^L / (a + b), for the prefix of the proof.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13558_balanced_plateau_floor_every_length/evidence/main.py

Runtime: a few seconds; --quick uses smaller samples.
"""

from __future__ import annotations

import itertools
import random
import sys
from fractions import Fraction

import numpy as np

from tools import Checker, evidence_parser

SEED = 13558


def step(x: Fraction) -> Fraction:
    """Return T(x) for a rational with odd denominator."""
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2


def follows(x: Fraction, word: list[int]) -> bool:
    """Return whether the rational x follows the word."""
    for letter in word:
        if x.numerator & 1 != letter:
            return False
        x = step(x)
    return True


def intercept(word: list[int]) -> int:
    """Return J_A of a finite word."""
    value = 0
    for position, letter in enumerate(word):
        value = 3 * value if letter else value + 2**position
    return value


def follower(word: list[int]) -> int:
    """Return the integer in [0, 2^len(word)) that follows the word."""
    start = 0
    for length in range(1, len(word) + 1):
        value = start
        for _ in range(length - 1):
            value = (3 * value + 1) // 2 if value & 1 else value // 2
        if value & 1 != word[length - 1]:
            start += 2 ** (length - 1)
    return start


def pair(x_word: list[int], y_word: list[int]) -> tuple[int, int]:
    """Return (a, b) of section 2 for the words X and Y."""
    delta = 3 ** sum(y_word) - 2 ** len(y_word)
    a = 3 ** sum(x_word) * delta
    b = a + 2 ** len(x_word) * intercept(y_word) + delta * intercept(x_word)
    return (a, b)


def sparse_period(rng: random.Random, longest: int) -> list[int]:
    """Return a random word Y with K >= 1 ones and 3^K > 2^|Y|."""
    while True:
        word = [1 if rng.random() < 0.75 else 0 for _ in range(rng.randint(1, longest))]
        if sum(word) >= 1 and 3 ** sum(word) > 2 ** len(word):
            return word


def least_pair_ok(a: int, b: int, length: int) -> bool:
    """Return whether no pair p = r s mod 2^length with p, s >= 1 has max(p, s) < 2^length / (a + b)."""
    modulus = 2**length
    residue = (-b * pow(a, -1, modulus)) % modulus
    bound = -(-modulus // (a + b))
    if bound <= 1:
        return True
    if bound.bit_length() + length > 63 or bound > 2**24:
        raise ValueError('the search is too large for this helper')
    s = np.arange(1, bound, dtype=np.uint64)
    p = (s * np.uint64(residue)) & np.uint64(modulus - 1)
    p[p == 0] = modulus
    return bool((p >= bound).all())


def is_balanced(word: tuple[int, ...]) -> bool:
    """Return whether any two factors of equal length differ by at most 1 in their number of ones."""
    size = len(word)
    prefix = [0, *itertools.accumulate(word)]
    for length in range(1, size + 1):
        counts = [prefix[i + length] - prefix[i] for i in range(size - length + 1)]
        if max(counts) - min(counts) > 1:
            return False
    return True


def early_repeat(word: tuple[int, ...]) -> tuple[int, int, int] | None:
    """Return (i, j, n) of clause (b), or None if there is none."""
    size = len(word)
    n = (size - 1) // 2
    seen: dict[tuple[int, ...], int] = {}
    for start in range(n + 2):
        factor = word[start : start + n]
        if factor in seen:
            return (seen[factor], start, n)
        seen[factor] = start
    return None


def check_affine(checker: Checker, words: int) -> None:
    """Check identity (1.1) and inequality (1.2)."""
    rng = random.Random(SEED)
    good = True
    for _ in range(words):
        word = [rng.randint(0, 1) for _ in range(rng.randint(1, 40))]
        x = follower(word)
        value = Fraction(x)
        for _ in word:
            value = step(value)
        ones = sum(word)
        jay = intercept(word)
        good = good and follows(Fraction(x), word)
        good = good and value + 1 == Fraction(3**ones * (x + 1) + jay, 2 ** len(word))
        good = good and 0 <= jay <= 3**ones * (2 ** (len(word) - ones) - 1)
    checker.check(
        f'on {words} random words with their followers: T^len(x) + 1 = (3^k (x + 1) + J)/2^len and'
        ' 0 <= J <= 3^k (2^N - 1)',
        good,
    )


def check_periodic(checker: Checker, pairs: int) -> None:
    """Check Lemma 2.1."""
    rng = random.Random(SEED + 1)
    good = True
    for _ in range(pairs):
        x_word = [rng.randint(0, 1) for _ in range(rng.randint(0, 12))]
        y_word = sparse_period(rng, 12)
        a, b = pair(x_word, y_word)
        zeros = len(x_word) - sum(x_word) + len(y_word) - sum(y_word)
        good = good and a > 0 and b > 0 and a & 1 == 1
        good = good and follows(Fraction(-b, a), x_word + 6 * y_word)
        good = good and a + b <= 3 ** (sum(x_word) + sum(y_word)) * (2**zeros + 1)
    checker.check(
        f'on {pairs} random pairs X, Y with 3^K > 2^|Y|: -b/a is negative with odd denominator, follows'
        ' X Y^6, and a + b <= 3^(k_X + K) (2^(N_X + N_Y) + 1)',
        good,
    )


def check_clause_a(checker: Checker, pairs: int) -> None:
    """Check clause (a) exhaustively on short prefixes."""
    rng = random.Random(SEED + 2)
    good = True
    tried = 0
    while tried < pairs:
        x_word = [rng.randint(0, 1) for _ in range(rng.randint(0, 4))]
        y_word = sparse_period(rng, 5)
        a, b = pair(x_word, y_word)
        length = rng.randint(18, 26)
        if 2**length // (a + b) < 8:
            continue
        tried += 1
        good = good and least_pair_ok(a, b, length)
    checker.check(
        f'for {pairs} pairs X, Y and a prefix of length L from 18 to 26: no integers p, s >= 1 with'
        ' p = r s mod 2^L have max(p, s) < 2^L / (a + b); every s below the bound is tried',
        good,
    )


def check_balanced(checker: Checker, longest: int) -> None:
    """Check Lemma 3.1 and clause (b) on every short binary word."""
    good = True
    balanced = 0
    for size in range(1, longest + 1):
        for word in itertools.product((0, 1), repeat=size):
            if not is_balanced(word):
                continue
            balanced += 1
            for length in range(size + 1):
                factors = {word[i : i + length] for i in range(size - length + 1)}
                good = good and len(factors) <= length + 1
            found = early_repeat(word)
            good = good and found is not None and found[0] < found[1] <= found[2] + 1
    checker.check(
        f'on the {balanced} balanced binary words of length at most {longest}: at most n + 1 factors of each'
        ' length n, and two equal factors of length floor((M - 1)/2) starting at i < j <= floor((M - 1)/2) + 1',
        good,
    )


def blocks(depth: int, tape: tuple[int, ...]) -> list[list[int]]:
    """Return the blocks 1^depth 0^(1 + b) of a tape."""
    return [[1] * depth + [0] * (1 + b) for b in tape]


def proof_pair(depth: int, tape: tuple[int, ...]) -> tuple[int, int, list[int]] | None:
    """Return (a, b, prefix) of the proof of clause (c), or None if clause (b) gives no repeat."""
    found = early_repeat(tape)
    if found is None:
        return None
    i, j, n = found
    parts = blocks(depth, tape)
    x_word = [letter for block in parts[:i] for letter in block]
    y_word = [letter for block in parts[i:j] for letter in block]
    prefix = [letter for block in parts[: j + n] for letter in block]
    if 3 ** sum(y_word) <= 2 ** len(y_word):
        return None
    a, b = pair(x_word, y_word)
    return (a, b, prefix)


def check_plateau(checker: Checker, longest: int) -> None:
    """Check clause (c) through its proof on mechanical words."""
    slopes = (Fraction(0), Fraction(1), Fraction(1, 2), Fraction(3, 8), Fraction(5, 13), Fraction(34, 55),
              Fraction(89, 144))
    good = all(3**depth > 2 ** (depth + 2) for depth in range(4, 41)) and 3**3 <= 2**5
    cases = 0
    for depth in (4, 5, 7, 12):
        for size in (1, 2, 3, 10, 57, 200):
            if size > longest:
                continue
            for slope in slopes:
                phase = Fraction(1, 7)
                tape = tuple(
                    int((k + 1) * slope + phase) - int(k * slope + phase) for k in range(size)
                )
                made = proof_pair(depth, tape)
                if made is None or not is_balanced(tape):
                    good = False
                    continue
                a, b, prefix = made
                cases += 1
                good = good and follows(Fraction(-b, a), prefix)
                # 2^L / (a + b) >= 2^((1 - alpha/2) d M - d - 2), squared: 2^(2 (L + d + 2)) 3^(d M) >= (a + b)^2 4^(d M)
                good = good and 4 ** (len(prefix) + depth + 2) * 3 ** (depth * size) >= (a + b) ** 2 * 4 ** (
                    depth * size
                )
    checker.check(
        f'on {cases} plateaus (d = 4, 5, 7, 12; M up to {longest}; seven slopes): the tape is balanced,'
        ' -b/a follows the first j + n blocks, and 2^L / (a + b) >= 2^((1 - alpha/2) d M - d - 2);'
        ' and 3^d > 2^(d + 2) for 4 <= d <= 40, not at d = 3',
        good,
    )


def check_small_plateaus(checker: Checker, longest: int) -> None:
    """Check the conclusion of clause (a) exhaustively on the prefixes of small plateaus."""
    good = True
    cases = 0
    for size in range(1, longest + 1):
        for tape in itertools.product((0, 1), repeat=size):
            if not is_balanced(tape):
                continue
            made = proof_pair(4, tape)
            if made is None:
                good = False
                continue
            a, b, prefix = made
            cases += 1
            good = good and least_pair_ok(a, b, len(prefix))
    checker.check(
        f'for d = 4 and the {cases} balanced tapes of length at most {longest}: no integers p, s >= 1 with'
        ' p = r s mod 2^L have max(p, s) < 2^L / (a + b), for the prefix of the proof',
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_affine(checker, 100 if args.quick else 400)
    check_periodic(checker, 60 if args.quick else 200)
    check_clause_a(checker, 12 if args.quick else 40)
    check_balanced(checker, 12 if args.quick else 14)
    check_plateau(checker, 57 if args.quick else 200)
    check_small_plateaus(checker, 5 if args.quick else 6)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
