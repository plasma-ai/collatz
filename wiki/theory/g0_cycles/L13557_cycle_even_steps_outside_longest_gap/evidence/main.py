#!/usr/bin/env python3
"""Exact checks of the constants, the grouped identity and the cycle bookkeeping in the proof of L13557.

The conclusions of the claim start at 2^1000 steps, and the only positive
integer cycle known is {1, 2}, so no instance of them is tested. The run
checks every rational constant of the proof, the identity of a block of even
terms on real orbits, and the steps that read a cycle from its least element
and from the element after its longest gap, on positive rational cycles,
where each of those steps holds for the same reason. All arithmetic is
exact, in integers and fractions; the random samples use a fixed seed.

Checks:

1. The constants of clause (a): 200 * 2.25e-7 = 0.000045; the budget
   1.01 (8/Q + 0.00009 + eta) + 2 eta < 0.0000987 < 1/10000; the height
   (1 + eta)/5 + 2 (1 + alpha)/(100 Q) < 0.2001 with alpha < 317/200; and
   at N = 2^1000: 10 = L/100 <= N^(4/5)/10^7 and 2.25 > 1.
2. The grouped identity (1.1), on 400 orbit segments (100 with --quick):
   the terms of the even positions of a block add up to
   3^j q^sigma (2^g - 1); the sum over the blocks is
   2^N 3^(-(N-e)) (T^N(n) + 1) - (n + 1); and 3^j (2^g - 1) < 3^e.
3. The constants of section 2: e < 2.7183 by the series; 2^29 > 2.7183^20,
   which gives 120/ln 2 + 1 < 175; 175^50 < 2^373, which gives
   log2 175 < 7.46; and 5 (1/100 + 117/200) < 3.
4. The constants of clause (c): 1002^2 < 402 * 2500;
   (L - 2)^2/400 - 10^6/400 >= L^2/402 - 2500 on a grid of L from 1002 to
   6000; 100 (11 + 14.3 L + L^2/402) is below L^2 from L = 1905 on and
   below 2^1000 at L = 1905.
5. The bookkeeping of sections 2 to 4, on 300 positive rational cycles
   (80 with --quick), each the periodic orbit of a random word with
   2^n > 3^K: 2^n = 3^K prod (1 + 1/(3x)) over the odd elements; the least
   element is odd and the element before it is even; read from the least
   element, the maximal blocks of even terms of one period are the m gaps;
   read from the element z after a longest gap, the first K + E' terms
   hold exactly E' even terms and end in an odd term, and
   z + 1 <= 2^E' (x_min + 1); and for the windows [s, 4s) with s = 4^j
   inside the period, the sum of (rho_j - 1) is at most m.
6. The cycle {1, 2}: K = 1, n = 2, one gap of length 1, E' = 0, and
   x_min = 1 < 174.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/evidence/main.py

Runtime: a few seconds; --quick uses smaller samples.
"""

from __future__ import annotations

import math
import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

SEED = 13557
BIG_Q = 2**20
ETA = Fraction(1, 2**32)
ALPHA_HIGH = Fraction(317, 200)
Q = Fraction(2, 3)


def shortcut(x: Fraction) -> Fraction:
    """Return T(x) for a rational with odd denominator."""
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2


def blocks(letters: list[int]) -> list[tuple[int, int]]:
    """Return (start, length) of the maximal blocks of zeros of a list of parities."""
    found = []
    start = None
    for position, letter in enumerate(letters):
        if letter == 0 and start is None:
            start = position
        if letter == 1 and start is not None:
            found.append((start, position - start))
            start = None
    if start is not None:
        found.append((start, len(letters) - start))
    return found


def check_clause_constants(checker: Checker) -> None:
    """Check the constants of section 1."""
    budget = Fraction(101, 100) * (Fraction(8, BIG_Q) + Fraction(9, 10**5) + ETA) + 2 * ETA
    height = (1 + ETA) / 5 + 2 * (1 + ALPHA_HIGH) / (100 * BIG_Q)
    checker.check(
        '200 * 2.25e-7 = 0.000045; the budget 1.01 (8/Q + 0.00009 + eta) + 2 eta < 0.0000987 < 1/10000;'
        ' the height (1 + eta)/5 + 2 (1 + alpha)/(100 Q) < 0.2001; and at N = 2^1000,'
        ' L/100 = 10 <= N^(4/5)/10^7',
        200 * Fraction(225, 10**9) == Fraction(45, 10**6)
        and budget < Fraction(987, 10**7) < Fraction(1, 10**4)
        and height < Fraction(2001, 10**4)
        and 10 * 10**7 <= 2**800,
    )


def check_grouping(checker: Checker, segments: int) -> None:
    """Check the grouped identity (1.1) on orbit segments."""
    rng = random.Random(SEED)
    good = True
    for _ in range(segments):
        start = rng.randint(1, 10**9)
        length = rng.randint(20, 160)
        value = start
        letters = []
        for _ in range(length):
            letters.append(value & 1)
            value = (3 * value + 1) // 2 if value & 1 else value // 2
        even = letters.count(0)
        single = Fraction(0)
        seen = 0
        for position, letter in enumerate(letters):
            if letter == 0:
                single += 3**seen * Q**position
                seen += 1
        grouped = Fraction(0)
        before = 0
        for place, size in blocks(letters):
            grouped += 3**before * Q**place * (2**size - 1)
            good = good and 3**before * (2**size - 1) < 3**even
            before += size
        end = Fraction(2**length, 3 ** (length - even)) * (value + 1)
        good = good and single == grouped == end - (start + 1) and before == even
    checker.check(
        f'on {segments} orbit segments: the even terms of a block add up to 3^j q^sigma (2^g - 1), the sum over'
        ' the blocks is 2^N 3^(-(N-e)) (T^N(n) + 1) - (n + 1), and 3^j (2^g - 1) < 3^e',
        good,
    )


def check_least_constants(checker: Checker) -> None:
    """Check the constants of section 2."""
    series = sum((Fraction(1, math.factorial(k)) for k in range(13)), Fraction(0))
    series += Fraction(1, math.factorial(12) * 12)
    checker.check(
        'e < 2.7183 by the series to 1/12! with its remainder; 2^29 > 2.7183^20, so 174 ln 2 > 120;'
        ' 175^50 < 2^373, so log2 175 < 7.46; and 5 (1/100 + 117/200) < 3',
        series < Fraction(27183, 10**4)
        and Fraction(27183, 10**4) ** 20 < 2**29
        and 175**50 < 2**373
        and 5 * (Fraction(1, 100) + Fraction(117, 200)) < 3,
    )


def check_cycle_constants(checker: Checker) -> None:
    """Check the constants of clause (c)."""
    grid = True
    for size in range(1002, 6001):
        lam = Fraction(size)
        grid = grid and ((lam - 2) ** 2 - 10**6) / 400 >= lam**2 / 402 - 2500
    below = True
    for size in range(1905, 6001):
        lam = Fraction(size)
        below = below and 100 * (11 + Fraction(143, 10) * lam + lam**2 / 402) < lam**2
    slope = 2 * (1 - Fraction(100, 402)) * 1905 > 1430
    checker.check(
        '1002^2 < 402 * 2500; ((L - 2)^2 - 10^6)/400 >= L^2/402 - 2500 for L = 1002, ..., 6000, and'
        ' L^2/80400 >= L/100 from L = 804 on; 100 (11 + 14.3 L + L^2/402) < L^2 for L = 1905, ..., 6000,'
        ' the difference increases from there, and the left side is below 2^1000 at L = 1905',
        1002**2 < 402 * 2500
        and grid
        and Fraction(804**2, 80400) >= Fraction(804, 100)
        and below
        and slope
        and 100 * (11 + Fraction(143, 10) * 1905 + Fraction(1905**2, 402)) < 2**1000,
    )


def periodic_orbit(word: list[int]) -> list[Fraction] | None:
    """Return one least period of the rational cycle of a word with 2^n > 3^K, or None if the word is unusable."""
    odd = sum(word)
    length = len(word)
    if 2**length <= 3**odd or odd == 0:
        return None
    intercept = 0
    for position, letter in enumerate(word):
        intercept = 3 * intercept if letter else intercept
        if letter:
            intercept += 2**position
    start = Fraction(intercept, 2**length - 3**odd)
    orbit = [start]
    value = shortcut(start)
    while value != start:
        orbit.append(value)
        value = shortcut(value)
    return orbit


def check_bookkeeping(checker: Checker, cycles: int) -> None:
    """Check the reading of a cycle from its least element and from the element after a longest gap."""
    rng = random.Random(SEED + 1)
    good = True
    done = 0
    while done < cycles:
        length = rng.randint(4, 60)
        word = [1 if rng.random() < 0.55 else 0 for _ in range(length)]
        orbit = periodic_orbit(word)
        if orbit is None:
            continue
        done += 1
        period = len(orbit)
        parity = [x.numerator & 1 for x in orbit]
        odd = sum(parity)
        product = Fraction(1)
        for x, letter in zip(orbit, parity, strict=True):
            if letter:
                product *= 1 + 1 / (3 * x)
        good = good and all(x > 0 for x in orbit) and 2**period == 3**odd * product
        low = min(range(period), key=lambda i: orbit[i])
        turned = parity[low:] + parity[:low]
        circuits = sum(1 for i in range(period) if parity[i] == 1 and parity[i - 1] == 0)
        gaps = blocks(turned)
        good = good and turned[0] == 1 and turned[-1] == 0 and len(gaps) == circuits
        place, longest = max(gaps, key=lambda gap: gap[1])
        after = (low + place + longest) % period
        outside = period - odd - longest
        from_z = parity[after:] + parity[:after]
        head = from_z[: odd + outside]
        good = good and head.count(0) == outside and head[-1] == 1 and from_z[0] == 1
        good = good and len(blocks(head)) == circuits - 1
        good = good and orbit[after] + 1 <= 2**outside * (orbit[low] + 1)
        total = 0
        size = 1
        while 4 * size <= period:
            total += len(blocks(turned[size : 4 * size])) - 1
            size *= 4
        good = good and total <= circuits
    checker.check(
        f'on {cycles} positive rational cycles: 2^n = 3^K prod (1 + 1/(3x)); the least element is odd and the'
        ' one before it even; from the least element the blocks of even terms of a period are the m gaps; from'
        ' the element z after a longest gap the first K + E\' terms hold E\' even terms in m - 1 blocks and end'
        ' in an odd term; z + 1 <= 2^E\' (x_min + 1); and the windows [4^j, 4^(j+1)) have sum (rho_j - 1) <= m',
        good,
    )


def check_trivial_cycle(checker: Checker) -> None:
    """Check the cycle {1, 2}."""
    orbit = [Fraction(1), shortcut(Fraction(1))]
    checker.check(
        'the cycle {1, 2}: T(1) = 2, T(2) = 1, K = 1, n = 2, one gap of length 1, E\' = 0, and 1 < 174',
        orbit[1] == 2 and shortcut(orbit[1]) == 1 and blocks([1, 0]) == [(1, 1)],
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_clause_constants(checker)
    check_grouping(checker, 100 if args.quick else 400)
    check_least_constants(checker)
    check_cycle_constants(checker)
    check_bookkeeping(checker, 80 if args.quick else 300)
    check_trivial_cycle(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
