#!/usr/bin/env python3
"""Exact checks of the constants and identities in the proof of L13555 (the squared-logarithm floor, widened).

The conclusions of clauses (b), (c) and (d) start at 2^1000 steps, so no
instance of them is tested. The run checks every rational constant of the
proof and the three identities on which the clauses rest, on walks, words
and rational orbits of small size. All arithmetic is exact, in integers and
fractions; the random samples use a fixed seed.

Checks:

1. The constants of clause (a): 2^19 < 3^12 and 3^200 < 2^317, which give
   19/12 < alpha < 317/200; 0.99 (1 - 317/400) > 0.2002; and the four
   entries of the table of section 1.7, each equal to the fraction printed
   on the proof page and positive.
2. The constants of the grid and of the three applications: the budget
   1.01 (8/Q + 0.000066 + eta) + 2 eta < 0.000075 < w; the two bounds of
   Lemma 2.1 at L = 1000 and L + 10 <= 2^(L/10) from there on; the heights
   of sections 3.3, 4.2 and 5; 200 * 1.1e-7 = 0.000022 and
   317 * 6.9e-8 < 0.000022; and 5 (1/100 + alpha - 1) < 3.
3. Lemma 2.1 with a small side: for 200 random lists of at most three
   integer positions in [0, N], N = 10^6, and cubes of side 1/4, a stride
   m = 100 g with g <= 4^h exists, and the remainders are at most
   (d + 1)/4 + m in absolute value. Lemma 2.2: 6^R 3^j q^u is an integer
   at most 9^R 3^j for all R <= 6, j <= 6 and |u| <= R.
4. Identity (3.1) and inequality (3.2), on 300 random two-sided walks of
   150 steps (60 walks of 60 steps with --quick): the sum, the product,
   the bound q^e y_0, and y_(i+1) <= (3/2) y_i at every step.
5. Identity (4.1), on 120 words that are products of powers of blocks
   (40 with --quick), each followed by the positive integer below 2^N
   that has it: the identity, the integrality and the size of the
   D_* gamma_i, and t_r z_r >= n + 1.
6. Section 5, on 200 positive rationals with odd denominator (60 with
   --quick): the numerators stay positive integers, their parity is that
   of the rational in lowest terms, (5.1) holds, and (3.1) holds over the
   rationals with every sign +1.
7. Lemma 2.4's sum: the closed form of sum (a_0 + 2 j + c) over j < J for
   rational samples.
8. Controls: the data m = 100, Z = 1, S = X^100 - 1, d = 100000 satisfy
   (i) and (iii) of clause (a); the walk 4, 6, 9 is a two-sided walk with
   one paid step in three; and the start 2^k - 1 has k odd steps first.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/evidence/main.py

Runtime: a few seconds; --quick uses smaller samples.
"""

from __future__ import annotations

import itertools
import math
import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

SEED = 13555
W = Fraction(1, 10000)
BIG_Q = 2**20
ETA = Fraction(1, 2**32)
ALPHA_HIGH = Fraction(317, 200)
C0_HIGH = Fraction(117, 317)
C0_LOW = Fraction(7, 19)
INVERSE_ALPHA_HIGH = Fraction(12, 19)
Q = Fraction(2, 3)


def shortcut(x: Fraction) -> Fraction:
    """Return T(x) for a rational with odd denominator."""
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2


def check_clause_constants(checker: Checker) -> None:
    """Check the constants of section 1."""
    rows = (
        (Fraction(2001, 10000), Fraction(1, 1000), Fraction(21627, 15057500), Fraction(59, 23750)),
        (Fraction(1984, 10000), Fraction(334, 100000), Fraction(374529, 301150000), Fraction(137, 950000)),
    )
    good = 2**19 < 3**12 and 3**200 < 2**317 and Fraction(99, 100) * (1 - ALPHA_HIGH / 2) > Fraction(2002, 10000)
    for height, loss, first, second in rows:
        gap = Fraction(99, 100) - 2 * W - loss - Fraction(199, 100) * C0_HIGH - 2 * (height + W) * INVERSE_ALPHA_HIGH
        spread = C0_LOW / 100 - loss - 2 * W
        good = good and gap == first and spread == second and gap > 0 and spread > 0
        print(f'  H/m <= {float(height)}, l/m <= {float(loss)}: gap {float(gap):.6f}, spread {float(spread):.7f}')
    checker.check(
        '19/12 < alpha < 317/200; 0.99 (1 - 317/400) > 0.2002; the four entries of the table of 1.7 are the'
        ' printed fractions and are positive',
        good,
    )


def check_application_constants(checker: Checker) -> None:
    """Check the constants of sections 2 to 5."""
    budget = Fraction(101, 100) * (Fraction(8, BIG_Q) + Fraction(66, 10**6) + ETA) + 2 * ETA
    tail = 2 * (1 + ALPHA_HIGH) / (100 * BIG_Q)
    checker.check(
        'the budget: 1.01 (8/Q + 0.000066 + eta) + 2 eta < 0.000075 < w',
        budget < Fraction(75, 10**6) < W,
    )
    checker.check(
        'Lemma 2.1 at L = 1000: 20000 * 2^(-600) < eta, 200 * 2^(-700) < eta, 1010 <= 2^100,'
        ' and (1011/1010)^10 < 2',
        Fraction(20000, 2**600) < ETA
        and Fraction(200, 2**700) < ETA
        and 1010 <= 2**100
        and Fraction(1011, 1010) ** 10 < 2,
    )
    checker.check(
        'the heights: (1 + eta)/5 + 2 (1 + alpha)/(100 Q) + 0.000022/100 < 0.2001;'
        ' 2 (1 + alpha)/(100 Q) + (alpha - 1 + 1/100)(1 + eta)/3 < 0.1984; (1 + eta)/300 < 0.00334',
        (1 + ETA) / 5 + tail + Fraction(22, 10**8) < Fraction(2001, 10000)
        and tail + (ALPHA_HIGH - 1 + Fraction(1, 100)) * (1 + ETA) / 3 < Fraction(1984, 10000)
        and Fraction(334, 100000) > (1 + ETA) / 300,
    )
    checker.check(
        '200 * 1.1e-7 = 0.000022; 317 * 6.9e-8 < 0.000022; 5 (1/100 + alpha - 1) < 3',
        200 * Fraction(11, 10**8) == Fraction(22, 10**6)
        and 317 * Fraction(69, 10**9) < Fraction(22, 10**6)
        and 5 * (Fraction(1, 100) + ALPHA_HIGH - 1) < 3,
    )


def check_grid(checker: Checker) -> None:
    """Check Lemma 2.1 with a small side and Lemma 2.2."""
    rng = random.Random(SEED)
    side = 4
    size = 10**6
    good = True
    for _ in range(200):
        count = rng.randint(0, 3)
        places = [rng.randint(0, size) for _ in range(count)]
        found = None
        for g in range(1, side**count + 1):
            m = 100 * g
            labels = [round(Fraction(m * place, size)) for place in places]
            if all(abs(Fraction(m * place, size) - label) <= Fraction(1, side)
                   for place, label in zip(places, labels, strict=True)):
                found = (m, labels)
                break
        if found is None:
            good = False
            continue
        m, labels = found
        d = size // m
        good = good and all(0 <= label <= m for label in labels)
        good = good and all(abs(place - d * label) <= Fraction(d + 1, side) + m
                            for place, label in zip(places, labels, strict=True))
    checker.check(
        'for 200 random lists of at most three positions and cubes of side 1/4: a stride m = 100 g, g <= 4^h,'
        ' exists, with labels in [0, m] and remainders at most (d + 1)/4 + m',
        good,
    )
    weights = True
    for big_r, j in itertools.product(range(7), repeat=2):
        for u in range(-big_r, big_r + 1):
            value = Fraction(6**big_r * 3**j) * Q**u
            weights = weights and value.denominator == 1 and 0 < value <= 9**big_r * 3**j
    checker.check('6^R 3^j q^u is a positive integer at most 9^R 3^j for R, j <= 6 and |u| <= R', weights)


def check_walks(checker: Checker, walks: int, steps: int) -> None:
    """Check identity (3.1) and inequality (3.2) on random two-sided walks."""
    rng = random.Random(SEED + 1)
    good = True
    for _ in range(walks):
        start = rng.randint(1, 10**6)
        state = start
        total = Fraction(start)
        product = Fraction(start)
        paid = 0
        for position in range(steps):
            if state % 2 == 0:
                following = 3 * state // 2
            else:
                sign = 1 if state == 1 else rng.choice((-1, 1))
                following = (state + sign) // 2
                total += sign * 3**paid * Q**position
                product *= 1 + Fraction(sign, state)
                paid += 1
            good = good and following >= 1 and 2 * following <= 3 * state
            state = following
        end = Fraction(2**steps, 3 ** (steps - paid)) * state
        good = good and end == total == product and end >= Q**paid * start
    checker.check(
        f'on {walks} random two-sided walks of {steps} steps: 2^N 3^(-(N-e)) y_N equals the sum and the product'
        ' of (3.1), it is at least q^e y_0, and y_(i+1) <= (3/2) y_i at every step',
        good,
    )


def follower(word: list[int]) -> int:
    """Return the positive integer below 2^len(word), or 2^len(word), whose first letters are the word."""
    start = 0
    for length in range(1, len(word) + 1):
        value = start
        for _ in range(length - 1):
            value = (3 * value + 1) // 2 if value & 1 else value // 2
        if value & 1 != word[length - 1]:
            start += 2 ** (length - 1)
    return start if start > 0 else 2 ** len(word)


def block_data(block: tuple[int, ...]) -> tuple[int, int]:
    """Return (J_A, Delta_A) for a block of letters."""
    intercept = 0
    for position, letter in enumerate(block):
        intercept = 3 * intercept if letter else intercept + 2**position
    return (intercept, 3 ** sum(block) - 2 ** len(block))


def check_blocks(checker: Checker, words: int) -> None:
    """Check identity (4.1) on words that are products of powers of blocks."""
    rng = random.Random(SEED + 2)
    alphabets = (
        ((1,), (0,)),
        ((1, 1, 0), (1, 0), (1,)),
        ((1, 1, 1, 0), (1, 1, 1, 0, 0)),
        ((1, 0, 0), (1, 1, 1, 1, 0), (0,), (1, 1)),
    )
    good = True
    for _ in range(words):
        alphabet = rng.choice(alphabets)
        pieces = []
        while len(pieces) < rng.randint(1, 5):
            block = rng.choice(alphabet)
            if not pieces or pieces[-1][0] != block:
                pieces.append((block, rng.randint(1, 4)))
        word = [letter for block, power in pieces for _ in range(power) for letter in block]
        start = follower(word)
        value = Fraction(start)
        letters = []
        for _ in word:
            letters.append(value.numerator & 1)
            value = shortcut(value)
        good = good and letters == word
        used = {block for block, _ in pieces}
        clearing = math.prod(abs(block_data(block)[1]) for block in used)
        longest = max(len(block) for block in used)
        gamma_bound = 3 ** ((len(used) + 3) * longest)
        fixed = [Fraction(*block_data(block)) for block, _ in pieces]
        gammas = [fixed[0], *(b - a for a, b in itertools.pairwise(fixed)), -fixed[-1]]
        scales = [Fraction(1)]
        length = odd = 0
        for block, power in pieces:
            length += power * len(block)
            odd += power * sum(block)
            scales.append(Fraction(2**length, 3**odd))
        left = start + 1 + sum((g * t for g, t in zip(gammas, scales, strict=True)), Fraction(0))
        right = scales[-1] * (value + 1)
        good = good and left == right and right >= start + 1
        good = good and all((clearing * g).denominator == 1 and abs(clearing * g) <= gamma_bound for g in gammas)
        good = good and all(delta % 2 == 1 and 0 <= jay <= 3 ** len(block) - 2 ** len(block)
                            for block in used for jay, delta in (block_data(block),))
    checker.check(
        f'on {words} words that are products of powers of blocks, each with its positive follower: identity'
        ' (4.1) holds, t_r z_r >= n + 1, each Delta_A is odd, 0 <= J_A <= 3^len - 2^len, and each D_* gamma_i'
        ' is an integer of absolute value at most 3^Gamma',
        good,
    )


def check_rationals(checker: Checker, starts: int) -> None:
    """Check the conventions and identities of section 5."""
    rng = random.Random(SEED + 3)
    good = True
    steps = 80
    for _ in range(starts):
        top = rng.randint(1, 10**5)
        bottom = 2 * rng.randint(0, 500) + 1
        numerator = top
        value = Fraction(top, bottom)
        total = Fraction(top + bottom, bottom)
        even = 0
        for position in range(steps):
            good = good and numerator >= 1 and Fraction(numerator, bottom) == value
            good = good and numerator & 1 == value.numerator & 1
            if numerator & 1:
                numerator = (3 * numerator + bottom) // 2
            else:
                total += 3**even * Q**position
                even += 1
                numerator //= 2
            value = shortcut(value)
            good = good and (numerator + bottom) * 2 ** (position + 1) <= 3 ** (position + 1) * (top + bottom)
        end = Fraction(2**steps, 3 ** (steps - even)) * Fraction(numerator + bottom, bottom)
        good = good and end == total and end.denominator % 2 == 1
    checker.check(
        f'on {starts} positive rationals p/s with s odd and {steps} steps: the numerators over s are positive'
        ' integers with the parity of the rational, p_v + s <= (3/2)^v (p + s), and (3.1) holds with every'
        ' sign +1',
        good,
    )


def check_sum(checker: Checker) -> None:
    """Check the closed form used in Lemma 2.4."""
    good = True
    for start, shift, count in itertools.product(
        (Fraction(1000), Fraction(2003, 2), Fraction(40001, 7)),
        (Fraction(317, 200), Fraction(19, 12)),
        (0, 1, 2, 17, 400),
    ):
        direct = sum((start + 2 * j + shift for j in range(count)), Fraction(0))
        closed = ((start + 2 * count) ** 2 - start**2) / 4 + (shift - 1) * count
        good = good and direct == closed
    checker.check('sum over j < J of (a_0 + 2 j + c) = ((a_0 + 2 J)^2 - a_0^2)/4 + (c - 1) J, on 30 samples', good)


def check_controls(checker: Checker) -> None:
    """Check the three controls of section 6."""
    m, d = (100, 100000)
    big_k = 767
    checker.check(
        'control: m = 100, d = 100000, beta = 0 has K = 767 and K + log2(4 (m + 1)) + 2 <= w m d = 1000, and'
        ' Z + S(x) = x^100 = 2^(d m)/3^(d m) for Z = 1, S = X^100 - 1',
        2 ** (big_k - 1) < (2 * m + 2) ** m * 2 <= 2**big_k
        and 4 * (m + 1) <= 2**9
        and big_k + 9 + 2 <= W * m * d
        and 1 + (Q**d) ** 100 - 1 == Fraction(2 ** (d * m), 3 ** (d * m)),
    )
    cycle = [4, 6, 9]
    steps = [3 * y // 2 if y % 2 == 0 else (y - 1) // 2 for y in cycle]
    odd_first = True
    for k in range(1, 40):
        value = 2**k - 1
        for _ in range(k):
            odd_first = odd_first and value & 1 == 1
            value = (3 * value + 1) // 2
    checker.check(
        'controls: 4, 6, 9 is a two-sided walk with one paid step in three; the start 2^k - 1 has k odd steps'
        ' first, for k < 40',
        steps == [6, 9, 4] and [y % 2 for y in cycle] == [0, 0, 1] and odd_first,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_clause_constants(checker)
    check_application_constants(checker)
    check_grid(checker)
    check_walks(checker, 60 if args.quick else 300, 60 if args.quick else 150)
    check_blocks(checker, 40 if args.quick else 120)
    check_rationals(checker, 60 if args.quick else 200)
    check_sum(checker)
    check_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
