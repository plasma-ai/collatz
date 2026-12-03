#!/usr/bin/env python3
"""Exact checks of the floors of L13560 on the followers of a word.

Integer arithmetic throughout, except the comparison with the real number
delta_N in check 3 and the example of the card, which are made in floating
point with a margin.

Checks:

1. The class: for every word of length at most 11 (9 with --quick), the
   integer r_w = -1 - S_w modulo 2^L follows the word, r_w + 2^L follows it
   and r_w + 2^(L-1) does not.
2. Clause (a): for each of these words, with h_+ found by trying every s,
   h_+ 3^(o_j) (2^j + 1) >= 2^(z_(j+1)) for every j; and the negative
   rational -1 - S^(z_(j+1)) follows the first z_(j+1) letters.
3. Clause (b): for each of these words, log2 h_+ >= delta_N L - N - 1; with
   equality for the words of letters 1 only, where h_+ = 2^(L-1).
4. Clause (d): for each of the words of check 1, every pair (p, s) with
   1 <= |s| <= 8 and p = n_w s + k 2^L, k = -2, -1, 1, 2, has
   (n_w + 1) max(|p|, |s|) >= 2^L; and n_w h_+ > 2^L whenever h_+ < n_w.
5. Clause (c): for 4000 pairs of distinct random rationals with odd
   denominators, of both signs (1000 with --quick), the number of common
   first letters is v_2(P S' - P' S), at most log2(2 H H'), and less than
   log2(H H') when both are positive.
6. Clause (e), the three inequalities: for every word of length at most 9
   (7 with --quick) and each letter l, h_-(w l) <= 2 h_-(w),
   h_-(0 w) <= 2 h_-(w) and h_-(1 w) <= 4 h_-(w).
7. Clause (e), one letter 0: for 1 <= m <= 12 and 0 <= q < m,
   2^(m-1) <= h_+(1^m 0 1^q) < 2^m and h_-(1^m 0 1^q) > 2^(q+1); and
   h_+(1^L) = 2^(L-1), h_-(1^L) = 2 for L <= 14. Without --quick the run
   also finds h_-(1^20 0 1^19) and prints its logarithm.

The run begins with the example of the card: by clause (b) a positive
rational of height at most 2^100 has at least 48 even terms among its first
2^40, because the bound of (b) at N = 47 is below 2^40.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13560_word_follower_elementary_floors/evidence/main.py

Runtime: about a second.
"""

from __future__ import annotations

import itertools
import math
import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

SEED = 13560
ALPHA = math.log2(3)


def step(x: Fraction) -> Fraction:
    """Return T(x) for a rational with odd denominator."""
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2


def follows(x: Fraction, word: str) -> bool:
    """Say whether x follows the word."""
    for letter in word:
        if (x.numerator & 1) != (letter == '1'):
            return False
        x = step(x)
    return True


def zeros(word: str) -> list[int]:
    """Return the positions of the letters 0."""
    return [i for i, letter in enumerate(word) if letter == '0']


def partial_sum(word: str, upto: int) -> Fraction:
    """Return S^(upto), the sum of 2^(z_j) 3^(-o_j) over the letters 0 before the position."""
    return sum(
        (Fraction(2**z, 3 ** (z - j)) for j, z in enumerate(zeros(word)) if z < upto),
        Fraction(0),
    )


def residue(word: str) -> int:
    """Return the integer of [0, 2^L) in the class of -1 - S_w."""
    modulus = 2 ** len(word)
    total = partial_sum(word, len(word))
    return (-1 - total.numerator * pow(total.denominator, -1, modulus)) % modulus


def least_positive(r: int, length: int, limit: int | None = None) -> int:
    """Return h_+: the least max(p, s) over p, s >= 1 with p = r s modulo 2^length."""
    modulus = 2**length
    best = modulus
    for s in range(1, (limit or modulus) + 1):
        if s >= best:
            break
        p = r * s % modulus or modulus
        best = min(best, max(p, s))
    return best


def least_negative(r: int, length: int) -> int:
    """Return h_-: the least a + b over a, b >= 1 with a r + b = 0 modulo 2^length."""
    modulus = 2**length
    best = 2 * modulus
    for a in range(1, modulus + 1):
        if a >= best:
            break
        b = -a * r % modulus or modulus
        best = min(best, a + b)
    return best


def all_words(longest: int) -> list[str]:
    """Return every word of length 1 to longest."""
    return [''.join(letters) for size in range(1, longest + 1) for letters in itertools.product('01', repeat=size)]


def check_words(checker: Checker, longest: int) -> None:
    """Check the class of a word and clauses (a), (b) and (d) on every short word."""
    in_class = True
    floor_a = True
    floor_b = True
    second = True
    for word in all_words(longest):
        length = len(word)
        modulus = 2**length
        r = residue(word)
        in_class = in_class and follows(Fraction(r), word) and follows(Fraction(r + modulus), word)
        in_class = in_class and not follows(Fraction(r + modulus // 2), word)
        height = least_positive(r, length)
        places = zeros(word)
        count = len(places)
        ends = [*places, length]
        for j in range(count + 1):
            odd_before = places[j - 1] - (j - 1) if j else 0
            floor_a = floor_a and height * 3**odd_before * (2**j + 1) >= 2 ** ends[j]
            floor_a = floor_a and follows(-1 - partial_sum(word, ends[j]), word[: ends[j]])
        delta = (ALPHA - 1) / (ALPHA ** (count + 1) - 1)
        if count == 0:
            floor_b = floor_b and height == modulus // 2
        else:
            floor_b = floor_b and math.log2(height) > delta * length - count - 1 + 1e-9
        least = r or modulus
        for s in range(-8, 9):
            for k in (-2, -1, 1, 2):
                if s:
                    second = second and (least + 1) * max(abs(least * s + k * modulus), abs(s)) >= modulus
        second = second and (height == least or (height < least and least * height > modulus))
    checker.check(
        f'for every word of length at most {longest}: -1 - S_w modulo 2^L follows the word, and so does the same'
        ' plus 2^L, and not the same plus 2^(L-1)',
        in_class,
    )
    checker.check(
        'clause (a) on these words: h_+ 3^(o_j) (2^j + 1) >= 2^(z_(j+1)) for every j, and -1 - S^(z_(j+1))'
        ' follows the first z_(j+1) letters',
        floor_a,
    )
    checker.check(
        'clause (b) on these words: log2 h_+ > delta_N L - N - 1 when N >= 1, and h_+ = 2^(L-1) when N = 0',
        floor_b,
    )
    checker.check(
        'clause (d) on these words: (n_w + 1) max(|p|, |s|) >= 2^L for the pairs p = n_w s + k 2^L with'
        ' 1 <= |s| <= 8 and k = -2, -1, 1, 2; and n_w h_+ > 2^L whenever h_+ < n_w',
        second,
    )


def check_two(checker: Checker, samples: int) -> None:
    """Check clause (c) on random rationals."""
    rng = random.Random(SEED)
    good = True
    done = 0
    while done < samples:
        first = Fraction(rng.randint(-4000, 4000), 2 * rng.randint(0, 2000) + 1)
        second = Fraction(rng.randint(-4000, 4000), 2 * rng.randint(0, 2000) + 1)
        if first == second:
            continue
        done += 1
        cross = abs(first.numerator * second.denominator - second.numerator * first.denominator)
        valuation = (cross & -cross).bit_length() - 1
        common = 0
        x, y = (first, second)
        while (x.numerator & 1) == (y.numerator & 1):
            common += 1
            x, y = (step(x), step(y))
        height = max(abs(first.numerator), first.denominator) * max(abs(second.numerator), second.denominator)
        good = good and common == valuation and 2**common <= 2 * height
        if first > 0 and second > 0:
            good = good and 2**common < height
    checker.check(
        f'clause (c) on {samples} pairs of random rationals with odd denominators: the number of common first'
        ' letters is v_2(P S\' - P\' S), at most log2(2 H H\'), and less than log2(H H\') when both are positive',
        good,
    )


def check_recursions(checker: Checker, longest: int) -> None:
    """Check the three inequalities of clause (e) on every short word."""
    heights = {word: least_negative(residue(word), len(word)) for word in all_words(longest + 1)}
    good = True
    for word in all_words(longest):
        base = heights[word]
        good = good and heights[word + '0'] <= 2 * base and heights[word + '1'] <= 2 * base
        good = good and heights['0' + word] <= 2 * base and heights['1' + word] <= 4 * base
    checker.check(
        f'clause (e) on every word of length at most {longest}: h_-(w l) <= 2 h_-(w), h_-(0 w) <= 2 h_-(w) and'
        ' h_-(1 w) <= 4 h_-(w)',
        good,
    )


def check_one_zero(checker: Checker, quick: bool) -> None:
    """Check clause (e) on the words with one letter 0 and on the words of letters 1."""
    good = True
    for m in range(1, 13):
        for q in range(m):
            word = '1' * m + '0' + '1' * q
            length = len(word)
            modulus = 2**length
            r = residue(word)
            height = least_positive(r, length, 2**m)
            good = good and 2 ** (m - 1) <= height < 2**m
            for a in range(1, 2 ** (q + 1) + 1):
                b = -a * r % modulus or modulus
                good = good and a + b > 2 ** (q + 1)
    for length in range(1, 15):
        r = residue('1' * length)
        good = good and least_positive(r, length) == 2 ** (length - 1) and least_negative(r, length) == 2
    if not quick:
        word = '1' * 20 + '0' + '1' * 19
        height = least_negative(residue(word), len(word))
        good = good and 2**20 < height <= 2**21
        print(f'  h_-(1^20 0 1^19) = {height}, log2 = {math.log2(height):.2f}; h_-(1^40) = 2')
    checker.check(
        'clause (e): 2^(m-1) <= h_+(1^m 0 1^q) < 2^m and h_-(1^m 0 1^q) > 2^(q+1) for 1 <= m <= 12 and'
        ' 0 <= q < m; h_+(1^L) = 2^(L-1) and h_-(1^L) = 2 for L <= 14',
        good,
    )


def check_example(checker: Checker) -> None:
    """Check the example of the card: height at most 2^100 and 2^40 terms force 48 even terms."""
    def room(count: int) -> float:
        return (100 + count + 1) * (ALPHA ** (count + 1) - 1) / (ALPHA - 1)

    checker.check(
        'the example of the card: (100 + N + 1) (alpha^(N+1) - 1)/(alpha - 1) is below 2^40 at N = 47, by more'
        ' than 5 per cent, and above it at N = 48',
        room(47) < 0.95 * 2**40 and room(48) > 2**40,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_example(checker)
    check_words(checker, 9 if args.quick else 11)
    check_two(checker, 1000 if args.quick else 4000)
    check_recursions(checker, 7 if args.quick else 9)
    check_one_zero(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
