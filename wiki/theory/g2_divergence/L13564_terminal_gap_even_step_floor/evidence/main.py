#!/usr/bin/env python3
"""Exact checks of the identity and the constants in the proof of L13564.

The two clauses start at 2^1000 steps, so no instance of them is tested.
The run checks the identity with the last gap subtracted on real orbits, the
rational constants of the two proofs, and the position of a long gap. All
arithmetic is exact, in integers and fractions.

Checks:

1. Identities (1.1) and (1.2), for every start n < 2^12 (n < 2^9 with
   --quick) and the lengths N = 5, 9, 13, 16, 24: with s the start of the
   last gap, or N, and e' the even terms before it, the sum over the
   earlier gaps of 3^j q^sigma (2^g - 1) plus n + 1 is
   2^s 3^(-(s-e')) (T^s(n) + 1); less 3^e' q^s it is 2^s 3^(-(s-e')) T^s(n),
   whose 2-adic valuation is at least N; it is at least 2/3 of the first;
   and each earlier gap has j + g <= e'. The run prints the least ratio
   and the range of the surplus valuation.
2. The constants of clause (a): 200 * 2.25e-7 = 0.000045; the budget
   1.01 (8/Q + 0.00009 + eta) + 2 eta < 0.0000987 < 1/10000; the height
   (1 + eta)/5 + 2 (1 + alpha)/(100 Q) < 0.2001 with alpha < 317/200; and
   1/d <= 0.001 m for d >= 10 and m >= 100.
3. The constants of clause (b): 81/101 - 4/5 = 1/505; 2^1600 < 3^1010, so
   (16/9)^505 < 2^420; (2.25/4)(16/9) = 1; and
   log2 N - 2 >= (100/101) log2 N from log2 N = 202 on.
4. A gap of length at least N/4: 3^5 < 2^8, so delta < 3/5, and
   1/4 + (5/3)(1/4 - 1/10) = 1/2; and on every start n < 2^12 (n < 2^9
   with --quick), every gap of the first 400 terms (160 with --quick),
   of length G from the position P, has 2^G <= T^P(n),
   T^P(n) + 1 <= (3/2)^P (n + 1) and 5 G < 3 P + 5 b(n). The run prints
   how many gaps it saw, and how many of them had G >= N/4 in a window
   with N >= 10 (1 + b(n)): starts this small have none.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13564_terminal_gap_even_step_floor/evidence/main.py

Runtime: about a second.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

Q_BOX = 2**20
ETA = Fraction(1, 2**32)
ALPHA_UP = Fraction(317, 200)
RATIO = Fraction(2, 3)


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def gaps_of(orbit: list[int]) -> list[tuple[int, int, int]]:
    """Return (start, length, even terms before) for each maximal block of even terms."""
    out = []
    evens = 0
    position = 0
    while position < len(orbit):
        if orbit[position] % 2 == 0:
            start = position
            while position < len(orbit) and orbit[position] % 2 == 0:
                position += 1
            out.append((start, position - start, evens))
            evens += position - start
        else:
            position += 1
    return out


def check_identity(checker: Checker, top: int) -> None:
    """Check (1.1) and (1.2) on every start below top."""
    good = True
    least = Fraction(1)
    surplus = (10**9, 0)
    for length in (5, 9, 13, 16, 24):
        for n in range(1, top):
            orbit = [n]
            for _ in range(length):
                orbit.append(step(orbit[-1]))
            gaps = gaps_of(orbit[:length])
            ends_even = orbit[length - 1] % 2 == 0
            last = gaps[-1] if ends_even else (length, 0, sum(g for _, g, _ in gaps))
            start, tail, before = last
            earlier = gaps[:-1] if ends_even else gaps
            total = n + 1 + sum(3**j * RATIO**sigma * (2**g - 1) for sigma, g, j in earlier)
            scale = Fraction(2**start, 3 ** (start - before))
            good = good and total == scale * (orbit[start] + 1)
            good = good and all(j + g <= before for _, g, j in earlier)
            if ends_even:
                cut = total - 3**before * RATIO**start
                good = good and cut == scale * orbit[start] and orbit[start] % 2**tail == 0
                numerator = cut.numerator
                valuation = (numerator & -numerator).bit_length() - 1
                good = good and cut.denominator % 2 == 1 and valuation >= length and 3 * cut >= 2 * total
                least = min(least, cut / total)
                surplus = (min(surplus[0], valuation - length), max(surplus[1], valuation - length))
    print(f'  least ratio of the cut sum to the full one: {least}; surplus valuation from {surplus[0]} to {surplus[1]}')
    checker.check(
        f'identities (1.1) and (1.2) for every n < {top} at the lengths 5, 9, 13, 16, 24: the sum of the earlier'
        ' gaps, the sum less 3^e\' q^s, its valuation at least N, the ratio at least 2/3, and j + g <= e\'',
        good and least >= Fraction(2, 3),
    )


def check_constants(checker: Checker) -> None:
    """Check the rational constants of the two clauses."""
    budget = Fraction(101, 100) * (Fraction(8, Q_BOX) + Fraction(9, 100000) + ETA) + 2 * ETA
    height = (1 + ETA) / 5 + 2 * (1 + ALPHA_UP) / (100 * Q_BOX)
    checker.check(
        'clause (a): 200 * 2.25e-7 = 0.000045; the budget is below 0.0000987 < 1/10000; the height is below'
        ' 0.2001 with alpha < 317/200, as 3^200 < 2^317; and 1/d <= 0.001 m at d = 10, m = 100',
        200 * Fraction(225, 10**9) == Fraction(45, 10**6)
        and budget < Fraction(987, 10**7) < Fraction(1, 10000)
        and height < Fraction(2001, 10000)
        and 3**200 < 2**317
        and Fraction(1, 10) <= Fraction(1, 1000) * 100,
    )
    checker.check(
        'clause (b): 81/101 - 4/5 = 1/505; 2^1600 < 3^1010, that is (16/9)^505 < 2^420; (2.25/4)(16/9) = 1;'
        ' and L - 2 >= (100/101) L at L = 202',
        Fraction(81, 101) - Fraction(4, 5) == Fraction(1, 505)
        and 2**1600 < 3**1010
        and 16**505 < 2**420 * 9**505
        and Fraction(225, 400) * Fraction(16, 9) == 1
        and Fraction(100, 101) * 202 <= 202 - 2,
    )


def check_long_gap(checker: Checker, top: int, longest: int) -> None:
    """Check the two inequalities behind the position of a long gap, on every gap of every start."""
    good = 3**5 < 2**8 and Fraction(1, 4) + Fraction(5, 3) * (Fraction(1, 4) - Fraction(1, 10)) == Fraction(1, 2)
    seen = 0
    long_ones = 0
    for n in range(1, top):
        orbit = [n]
        for _ in range(longest):
            orbit.append(step(orbit[-1]))
        bits = n.bit_length()
        for start, size, _ in gaps_of(orbit[:longest]):
            seen += 1
            good = good and 2**size <= orbit[start] and (orbit[start] + 1) * 2**start <= 3**start * (n + 1)
            # hence G < delta P + b(n) with delta < 3/5
            good = good and 5 * size < 3 * start + 5 * bits
            if 4 * size >= longest and longest >= 10 * (1 + bits):
                long_ones += 1
                good = good and 2 * (start + size) > longest
    print(f'  gaps seen: {seen}; of length at least N/4 in a window with N >= 10 (1 + b(n)): {long_ones}')
    checker.check(
        f'for n < {top} and the first {longest} terms: every gap has 2^G <= T^P(n), T^P(n) + 1 <= (3/2)^P (n + 1)'
        ' and 5 G < 3 P + 5 b(n); and 3^5 < 2^8, 1/4 + (5/3)(3/20) = 1/2',
        good and seen > 0,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_identity(checker, 2**9 if args.quick else 2**12)
    check_constants(checker)
    check_long_gap(checker, 2**9 if args.quick else 2**12, 160 if args.quick else 400)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
