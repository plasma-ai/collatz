#!/usr/bin/env python3
"""Checks for L13519 (repeat separation on a cycle).

T is the shortcut map: x/2 at an even step and (3x + 1)/2 at an odd step.
For a word w of n letters with K ones and 2^n > 3^K, the states are
x_s = rho(sigma^s w) / (2^n - 3^K), and q is their common denominator.

Checks:

1. Every word of 2 to 14 letters with 2^n > 3^K and least period n. The
   states obey the map with w as their word of branches, are positive and
   different, and have one denominator q = Delta / gcd(Delta, rho(w)). For
   every pair of different positions, with l the number of letters on
   which they agree (read cyclically) and a the ones among them:
   2^l D_l = 3^a D_0, q |D_0| >= 2^l and q |D_l| >= 3^a. Then
   q (x_max - x_min) >= 2^(l_rep).
2. The cycles of x -> x/2, (3x + q)/2 through the odd starts below 3000,
   for the odd q below 60 prime to 3: the same inequalities on each cycle,
   with the denominator reduced. Among them are the cycle 1, 2 of T and
   the two cycles of 27 letters at q = 5.
3. The word of 73 letters of the research page on roots and repeats: its
   denominator and its first state are the ones printed there, and the
   inequalities hold on all 2628 pairs.
4. Control. The word 1010 is not of least period 4: its positions 0 and 2
   agree on every letter and have the same state, so the inequality fails.

What the run cannot show: the claim for every word. The run checks it on
the finite sets above; the proof is on the card. All arithmetic is exact.
The program reads no input and writes no file. Exit status 0 means every
check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13519_cycle_repeat_separation/evidence/main.py

Runtime: about ten seconds; a few seconds with --quick.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

LONG_WORD = '1101110011000111100010101111101111111010111001111100001110101101001101110'
LONG_DENOMINATOR = 581794846086789331463
LONG_NUMERATOR = 231059512426128012955133


def numerator(word: str) -> int:
    """Return rho(word)."""
    rho = 0
    for position, letter in enumerate(word):
        if letter == '1':
            rho = 3 * rho + (1 << position)
    return rho


def is_primitive(word: str) -> bool:
    """Return True when no proper rotation fixes the word."""
    return (word + word).find(word, 1) == len(word)


def states(word: str) -> list[Fraction]:
    """Return the states x_0, ..., x_(n-1) of the cycle of a word."""
    delta = (1 << len(word)) - 3 ** word.count('1')
    return [Fraction(numerator(word[s:] + word[:s]), delta) for s in range(len(word))]


def separation(word: str) -> tuple[bool, int]:
    """Check the claim on one primitive word; return the result and l_rep."""
    n, values = len(word), states(word)
    delta = (1 << n) - 3 ** word.count('1')
    q = delta // gcd(delta, numerator(word))
    good = all(x > 0 and x.denominator == q for x in values) and len(set(values)) == n
    for s, letter in enumerate(word):
        following = (3 * values[s] + 1) / 2 if letter == '1' else values[s] / 2
        good = good and following == values[(s + 1) % n]
    longest = 0
    for s, other in itertools.combinations(range(n), 2):
        shared, ones = 0, 0
        while word[(s + shared) % n] == word[(other + shared) % n]:
            ones += word[(s + shared) % n] == '1'
            shared += 1
        first = values[s] - values[other]
        last = values[(s + shared) % n] - values[(other + shared) % n]
        good = good and 2**shared * last == 3**ones * first
        good = good and q * abs(first) >= 2**shared and q * abs(last) >= 3**ones
        longest = max(longest, shared)
    good = good and q * (max(values) - min(values)) >= 2**longest
    if q == 1:
        good = good and 2**longest < max(values)
    return good, longest


def check_words(checker: Checker, quick: bool) -> None:
    """Check 1: every primitive word of small length with a positive cycle."""
    good, count, top = True, 0, 11 if quick else 14
    for n in range(2, top + 1):
        for letters in itertools.product('01', repeat=n):
            word = ''.join(letters)
            if (1 << n) > 3 ** word.count('1') and is_primitive(word):
                good = good and separation(word)[0]
                count += 1
    checker.check(
        f'the separation holds on all {count} primitive words of 2 to {top} letters',
        good,
    )


def check_cycles(checker: Checker, quick: bool) -> None:
    """Check 2: cycles of the maps with an odd q prime to 3."""
    good, found, lengths = True, set(), set()
    for q in range(1, 30 if quick else 60, 2):
        if q % 3 == 0:
            continue
        for start in range(1, 1000 if quick else 3000, 2):
            seen, x = {}, start
            while x not in seen:
                seen[x] = len(seen)
                x = (3 * x + q) // 2 if x % 2 else x // 2
            cycle = [value for value, index in seen.items() if index >= seen[x]]
            least = min(cycle)
            if (q, least) in found:
                continue
            found.add((q, least))
            word = ''.join(str(value % 2) for value in cycle)
            good = good and is_primitive(word) and separation(word)[0]
            good = good and states(word)[0] == Fraction(cycle[0], q)
            if q == 5:
                lengths.add(len(word))
    checker.check(
        f'the separation holds on the {len(found)} cycles found for odd q prime to 3',
        good,
    )
    checker.check(
        'the cycle 1, 2 of T and the cycles of 27 letters at q = 5 are among them',
        (1, 1) in found and 27 in lengths,
    )


def check_long_word(checker: Checker) -> None:
    """Check 3: the word of 73 letters."""
    values = states(LONG_WORD)
    printed = values[0] == Fraction(LONG_NUMERATOR, LONG_DENOMINATOR)
    printed = printed and values[0].denominator == LONG_DENOMINATOR
    checker.check(
        'the word of 73 letters has 46 ones and the printed first state',
        printed and LONG_WORD.count('1') == 46,
    )
    result, longest = separation(LONG_WORD)
    checker.check(
        'the separation holds on its 2628 pairs, and its longest repeat has 9 letters',
        result and longest == 9,
    )


def check_control(checker: Checker) -> None:
    """Check 4: the least period is needed."""
    values = states('1010')
    checker.check(
        'the word 1010 has q = 1 and equal states at positions 0 and 2',
        not is_primitive('1010') and values == [1, 2, 1, 2],
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_words(checker, args.quick)
    check_cycles(checker, args.quick)
    check_long_word(checker)
    check_control(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
