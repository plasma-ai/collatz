#!/usr/bin/env python3
"""Exact checks for the collective cycle margin by block balances.

Notation: T(x) = x/2 (x even), (3x+1)/2 (x odd); D = 28019077177231758495;
for a start x with iterates x_i = T^i(x), the balance of the block of r
steps is B(x, r) = (sum of 1/x_i over odd x_i, i < r) + 8/x - 8/x_r. Along
a parity word, V starts at 8, an odd letter maps V to 3 (V + 1) / 2 and an
even letter maps V to V / 2. A word of length m survives when it starts
with an odd letter and V > 127/16 after each of its m letters. All
arithmetic is in exact integers and fractions.

Checks:

1. The constants of the argument: 12 * 2^61 < D < 2^65; 24 * 3^37 < D;
   8000 / (3 D) < 1/16; the eight reciprocals 1/12 + 1/13 + 1/15 + 1/16 +
   1/18 + 1/19 + 1/21 + 1/22 = 6719267/13693680 < 1/2; and
   15 (3x + 1) - 4 (11x + 9) = x - 21, which gives B(x, 1) <= 15 / (4x)
   for odd x >= 21.
2. The parity lemma on every x = b 2^d + u with 0 <= b <= 23,
   0 < u < 2^d and d <= 10 (d <= 8 with --quick): the parities of the
   first d iterates depend only on u, distinct u give distinct words, and
   b 3^k < T^d(x) < (b + 1) 3^k with k the number of odd letters.
3. The negative test on 240 odd sample starts x above D, of sizes from D
   to 2^200 D: for every prefix length t <= floor(log2(x/12)) whose
   inputs all exceed D,
   x B(x, t) <= alpha_t (V_t - 8 + 8000 / (3 D)), and V_t <= 127/16
   implies B(x, t) < 0. The sample must meet the test's threshold at
   least once.
4. The rounded test against the exact one, on every word of length at
   most 14 that starts with an odd letter (12 with --quick): a word the
   rounded test discards has V_t <= 127/16 at some t, and the transfer
   count of the words the rounded test keeps equals the direct count.
5. The finite count: the number of words of length m with at least 38
   odd letters that the rounded test keeps, by a transfer over the grid
   states, for m = 61..1000 (m = 61..200 with --quick). Five values are
   pinned to the values printed in Table 12 of the preprint of Nikzad,
   Frinkle and Bagherzadeh (hexagon:2611.00033v1). In the full run the
   sum of count / 2^m over m = 61..1000 is below 3/32 and its first 29
   decimals are pinned to the value in that preprint's display (164).
6. The shells above 2^1001: 27 * 20^3 < 19^3 * 32, so 3 / 2^(5/3) < 19/20;
   (5/4)^5 (2/3)^3 < (981/1000)^5; and (15/4) ((3^600 - 1) / 2^1001 +
   (2/3) (19/20)^601 / (1/20) + (3/5) (981/1000)^1001 / (19/1000))
   < 10^-6.
7. The conclusion: (15/8) (3/32) + 10^-6 = 45/256 + 10^-6; 56/81 is the
   sum of the first two terms of 2 artanh(1/3) = ln 2; and
   (45/256 + 10^-6) / (3 * 56/81) < 85/1000.
8. The tail exponent: (3^(3/5) / 2)^5 = 27/32 < 25000/27648 =
   ((5/4) (2/3)^(3/5))^5, and delta = (1/5) log2(3456/3125) satisfies
   29/1000 < delta < 291/10000 < 1/20, as integer comparisons.
9. Controls, each of which must fail the conclusion it is named for:
   without the negative test, the words with at least 38 odd letters give
   a sum above 3/32; and the trivial cycle {1, 2} has reciprocal sum 1,
   above 45/256 + 10^-6.

Usage, from the repository root:

    uv run --no-sync python \
        wiki/research/g0_cycles/cycle_margin_block_balances/evidence/main.py

The full run takes two to three seconds; --quick uses the shorter ranges
named above and omits the sum of check 5. Dependencies: the repository
environment only. The
program reads no input and writes no file. Exit status 0 means every check
passed. The checks accompany the argument on the research page and do not
replace it; in particular no cycle is examined, since none is known.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product
from math import comb

from tools import Checker, evidence_parser

# the floor: no point of a nontrivial cycle is at most D
FLOOR = 28019077177231758495
# the threshold of the negative test and the loss term of its proof
THRESHOLD = Fraction(127, 16)
LOSS = Fraction(8000, 3 * FLOOR)
# word lengths of the finite count and the floor on odd letters
FIRST, LAST, QUICK_LAST = 61, 1000, 200
ODD_FLOOR = 38
# values printed in Table 12 of the preprint, and the digits of its (164)
PINNED_COUNTS = {
    61: 9397196782201115,
    62: 17959590990646997,
    63: 34603440856372965,
    80: 2049497689622316548691,
    100: 894278252354101043785255555,
}
PINNED_DIGITS = '09365729120321290556420574807'
# ranges of the exhaustive checks
PARITY_D, QUICK_PARITY_D = 10, 8
WORD_LENGTH, QUICK_WORD_LENGTH = 14, 12
# the admissible leading coefficients, two in each triple of 12..23
LEADERS = (12, 13, 15, 16, 18, 19, 21, 22)


def step(x: int) -> int:
    """Return T(x) for a positive integer x."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


# ------ the grid of the rounded test


def build_grid() -> tuple[list[Fraction], list[int], list[int]]:
    """Return the grid and its even and odd transitions.

    The grid holds (h/64) 2^e for 64 <= h <= 127 and 3 <= e <= 23. State
    len(grid) is the overflow state; the even transition -1 discards.
    """
    grid = sorted(Fraction(h, 64) * 2**e for e in range(3, 24) for h in range(64, 128))
    overflow = len(grid)

    def up(value: Fraction) -> int:
        """Return the index of the least grid value not below value."""
        low, high = 0, overflow
        while low < high:
            middle = (low + high) // 2
            if grid[middle] < value:
                low = middle + 1
            else:
                high = middle
        return low

    even = [-1 if value < 16 else up(value / 2) for value in grid] + [overflow]
    odd = [up(3 * (value + 1) / 2) for value in grid] + [overflow]
    return grid, even, odd


def transfer(even: list[int], odd: list[int], last: int, odd_floor: int) -> list[int]:
    """Return, for each length up to last, the number of kept words.

    A kept word starts with an odd letter, is never discarded by the
    rounded test, and has at least odd_floor odd letters. Entry m of the
    result is the count at length m; entry 0 is unused.
    """
    states = len(even)
    counts = [[0] * (odd_floor + 1) for _ in range(states)]
    counts[odd[0]][1] = 1
    kept = [0, sum(row[odd_floor] for row in counts)]
    for _ in range(2, last + 1):
        following = [[0] * (odd_floor + 1) for _ in range(states)]
        for i, row in enumerate(counts):
            for k, ways in enumerate(row):
                if not ways:
                    continue
                if even[i] >= 0:
                    following[even[i]][k] += ways
                following[odd[i]][min(odd_floor, k + 1)] += ways
        counts = following
        kept.append(sum(row[odd_floor] for row in counts))
    return kept


# ------ checks


def check_constants(checker: Checker) -> None:
    """Check the numerical side conditions of the argument."""
    checker.check('12 * 2^61 < D < 2^65', 12 * 2**61 < FLOOR < 2**65)
    checker.check('24 * 3^37 < D', FLOOR > 24 * 3**37)
    checker.check('8000 / (3 D) < 1/16', Fraction(1, 16) > LOSS)
    total = sum(Fraction(1, b) for b in LEADERS)
    checker.check(
        'the eight reciprocals sum to 6719267/13693680 < 1/2',
        total == Fraction(6719267, 13693680) < Fraction(1, 2),
    )
    checker.check(
        '15 (3x + 1) - 4 (11x + 9) = x - 21 for 1 <= x <= 1000',
        all(15 * (3 * x + 1) - 4 * (11 * x + 9) == x - 21 for x in range(1, 1001)),
    )


def check_parity_lemma(checker: Checker, top: int) -> None:
    """Check the word-residue correspondence and the endpoint bounds."""
    words_ok = bounds_ok = True
    cases = 0
    for d in range(1, top + 1):
        modulus = 1 << d
        word_of = {}
        for u in range(1, modulus):
            for b in range(24):
                value, word, odd_letters = b * modulus + u, 0, 0
                for i in range(d):
                    word |= (value & 1) << i
                    odd_letters += value & 1
                    value = step(value)
                words_ok &= word_of.setdefault(u, word) == word
                power = 3**odd_letters
                bounds_ok &= b * power < value < (b + 1) * power
                cases += 1
        words_ok &= len(set(word_of.values())) == modulus - 1
    checker.check(
        f'word depends only on x mod 2^d and determines it, d <= {top}',
        words_ok,
    )
    checker.check(
        f'b 3^k < T^d(b 2^d + u) < (b + 1) 3^k on {cases} starts, d <= {top}',
        bounds_ok,
    )


def check_negative_test(checker: Checker) -> None:
    """Check the bound on x B(x, t) and the negative test on samples."""
    starts = [
        ((FLOOR << shift) + 2 * 7919 * i + 2) | 1
        for shift in (0, 1, 5, 20, 60, 200)
        for i in range(40)
    ]
    bound_ok = test_ok = True
    prefixes = triggered = 0
    for x in starts:
        inspected = (x // 12).bit_length() - 1
        value, alpha, beta, odd_sum = x, Fraction(1), Fraction(0), Fraction(0)
        for _ in range(inspected):
            if value <= FLOOR:
                break
            if value & 1:
                odd_sum += Fraction(1, value)
                beta += alpha
                alpha = alpha * 2 / 3
            else:
                alpha *= 2
            value = step(value)
            potential = (8 + beta) / alpha
            balance = odd_sum + Fraction(8, x) - Fraction(8, value)
            bound_ok &= x * balance <= alpha * (potential - 8 + LOSS)
            if potential <= THRESHOLD:
                triggered += 1
                test_ok &= balance < 0
            prefixes += 1
    checker.check(
        f'x B(x, t) <= alpha_t (V_t - 8 + 8000/(3D)) on {prefixes} prefixes',
        bound_ok,
    )
    checker.check(
        f'V_t <= 127/16 implies B(x, t) < 0 ({triggered} prefixes at threshold)',
        test_ok and triggered > 0,
    )


def check_rounded_test(
    checker: Checker, grid: list[Fraction], even: list[int], odd: list[int], top: int
) -> None:
    """Compare the rounded test with the exact one on all short words."""
    sound = majorized = True
    direct = [0] * (top + 1)
    for length in range(1, top + 1):
        for tail in product((0, 1), repeat=length - 1):
            exact, state, discarded, exact_hit = Fraction(8), 0, False, False
            for letter in (1, *tail):
                exact = 3 * (exact + 1) / 2 if letter else exact / 2
                exact_hit |= exact <= THRESHOLD
                if discarded:
                    continue
                state = odd[state] if letter else even[state]
                if state < 0:
                    discarded = True
                elif state < len(grid):
                    majorized &= grid[state] >= exact
            sound &= exact_hit or not discarded
            direct[length] += not discarded
    checker.check(
        f'a word the rounded test discards meets 127/16, length <= {top}',
        sound,
    )
    checker.check(
        f'the rounded value is at least the exact one, length <= {top}',
        majorized,
    )
    checker.check(
        f'transfer count equals direct count, length <= {top}',
        transfer(even, odd, top, 1)[1:] == direct[1:],
    )


def check_count(checker: Checker, even: list[int], odd: list[int], quick: bool) -> None:
    """Check the finite count, its pinned values and its sum."""
    last = QUICK_LAST if quick else LAST
    kept = transfer(even, odd, last, ODD_FLOOR)
    for length, value in PINNED_COUNTS.items():
        checker.check(
            f'count at length {length} equals the printed value',
            kept[length] == value,
        )
    if quick:
        return
    numerator = sum(kept[m] << (LAST - m) for m in range(FIRST, LAST + 1))
    checker.check(
        'sum of count / 2^m over m = 61..1000 is below 3/32',
        32 * numerator < 3 * 2**LAST,
    )
    digits = str(numerator * 10**29 // 2**LAST).zfill(29)
    checker.check(
        f'the sum begins 0.{PINNED_DIGITS}',
        digits == PINNED_DIGITS,
        digits,
    )


def check_shells(checker: Checker) -> None:
    """Check the bound for the shells above 2^1001."""
    checker.check('3 / 2^(5/3) < 19/20: 27 * 20^3 < 19^3 * 32', 27 * 20**3 < 19**3 * 32)
    checker.check(
        '(5/4) (2/3)^(3/5) < 981/1000 (fifth powers)',
        Fraction(5, 4) ** 5 * Fraction(2, 3) ** 3 < Fraction(981, 1000) ** 5,
    )
    p, q = Fraction(19, 20), Fraction(981, 1000)
    shells = (
        Fraction(3**600 - 1, 2**1001)
        + Fraction(2, 3) * p**601 / (1 - p)
        + Fraction(3, 5) * q**1001 / (1 - q)
    )
    checker.check(
        '(15/4) * (three shell terms) < 10^-6',
        Fraction(15, 4) * shells < Fraction(1, 10**6),
    )


def check_conclusion(checker: Checker) -> None:
    """Check the reciprocal budget and the margin bound."""
    budget = Fraction(15, 8) * Fraction(3, 32) + Fraction(1, 10**6)
    checker.check(
        '(15/8) (3/32) + 10^-6 = 45/256 + 10^-6',
        budget == Fraction(45, 256) + Fraction(1, 10**6),
    )
    checker.check(
        '56/81 = 2 (1/3 + 1/81), two terms of 2 artanh(1/3)',
        Fraction(56, 81) == 2 * (Fraction(1, 3) + Fraction(1, 3 * 3**3)),
    )
    checker.check(
        '(45/256 + 10^-6) / (3 * 56/81) < 85/1000',
        budget / (3 * Fraction(56, 81)) < Fraction(85, 1000),
    )


def check_tail_exponent(checker: Checker) -> None:
    """Check the exponent of the tail that the same counts give."""
    checker.check(
        '(3^(3/5) / 2)^5 = 27/32 < 25000/27648 = ((5/4) (2/3)^(3/5))^5',
        Fraction(27, 32)
        < Fraction(5, 4) ** 5 * Fraction(2, 3) ** 3
        == Fraction(25000, 27648),
    )
    checker.check(
        '29/1000 < (1/5) log2(3456/3125): 3456^1000 > 2^145 * 3125^1000',
        3456**1000 > 2**145 * 3125**1000,
    )
    checker.check(
        '(1/5) log2(3456/3125) < 291/10000: 3456^2000 < 2^291 * 3125^2000',
        3456**2000 < 2**291 * 3125**2000,
    )


def check_controls(checker: Checker) -> None:
    """Check that each control fails the conclusion it is named for."""
    untested = sum(
        Fraction(sum(comb(m - 1, k - 1) for k in range(ODD_FLOOR, m + 1)), 2**m)
        for m in range(FIRST, 201)
    )
    checker.check(
        'control: without the negative test the sum exceeds 3/32',
        untested > Fraction(3, 32),
    )
    checker.check(
        'control: the trivial cycle {1, 2} has reciprocal sum 1 > 45/256 + 10^-6',
        step(1) == 2 and step(2) == 1 and Fraction(45, 256) + Fraction(1, 10**6) < 1,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    grid, even, odd = build_grid()
    check_constants(checker)
    check_parity_lemma(checker, QUICK_PARITY_D if args.quick else PARITY_D)
    check_negative_test(checker)
    check_rounded_test(
        checker, grid, even, odd, QUICK_WORD_LENGTH if args.quick else WORD_LENGTH
    )
    check_count(checker, even, odd, args.quick)
    check_shells(checker)
    check_conclusion(checker)
    check_tail_exponent(checker)
    check_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
