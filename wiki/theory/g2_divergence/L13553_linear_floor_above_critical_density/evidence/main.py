#!/usr/bin/env python3
"""Exact checks of the steps in the proof of L13553 (a linear floor above the critical density).

The hypothesis of clause (a) is open, so no instance of (a) is tested. The
run checks the identities that the proof uses and clause (b). All arithmetic
is exact, in integers and fractions.

Checks:

1. The step identity (1) in product form, on the orbits of the starts up to
   2000 (500 with --quick) for 80 steps: with y_j = T^j(n) + 1, O odd and
   E even steps before t,
   y_t = y_0 (3/2)^O (1/2)^E times the product of 1 + 1/y_j over the even
   steps j < t.
2. The constant: 0.36907 < c_0 = 1 - log_3 2 < 0.36908, which is
   3^63092 < 2^100000 < 3^63093; and 2^(2 - alpha) = 4/3, so that the
   bound 1/(3 (2^gamma - 1)) of (a2) is 1 at c = 1/2.
3. The cycle {1, 2}: 2^2 = 3 + 1/1, and (2) reads 2 >= 1/(1 - c) exactly
   when c <= 1/2.
4. Clause (b), for every K from 1 to 14 (8 with --quick) and every N with
   2^N > 3^K and N <= 3K + 3: x = (3^K - 2^K)/(2^N - 3^K) is positive with
   odd denominator, its first K steps are odd, the next N - K are even,
   and T^N(x) = x.
5. Pairs below given constants: for c = c_0 + 1/100, c_0 + 1/1000 and
   c_0 + 1/10000 (taken as 0.37908, 0.37008 and 0.36918) there is a pair
   with 2^N > 3^K and (N - K)/N < c, and the least K of such a pair is
   printed.
6. The remark on the sign: T has the cycle -5, -7, -10 on the negative
   integers, with one even step in three; with y = x + 1 and its mirror
   image -y, this is the cycle 4, 6, 9 of the walk that sends an even y
   to 3y/2 and an odd y to (y + 1)/2 or (y - 1)/2, with the choice
   (9 - 1)/2; and 1/3 < c_0, which is 2^3 < 3^2.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13553_linear_floor_above_critical_density/evidence/main.py

Runtime: about a second, with or without --quick.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: Fraction) -> Fraction:
    """Return T(x) for a rational with odd denominator."""
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2


def check_identity(checker: Checker, top: int) -> None:
    """Check the product form of identity (1) on real orbits."""
    good = True
    for start in range(1, top + 1):
        x = start
        product = Fraction(1)
        odd = even = 0
        for _ in range(80):
            if x & 1:
                odd += 1
                x = (3 * x + 1) // 2
            else:
                product *= 1 + Fraction(1, x + 1)
                even += 1
                x //= 2
            good = good and x + 1 == (start + 1) * Fraction(3, 2) ** odd / 2**even * product
    checker.check(
        f'for starts up to {top} and 80 steps: y_t = y_0 (3/2)^O (1/2)^E prod (1 + 1/y_j) over the even steps',
        good,
    )


def check_constants(checker: Checker) -> None:
    """Check the enclosure of c_0, the value at c = 1/2, and the trivial cycle."""
    checker.check(
        '0.36907 < c_0 = 1 - log_3 2 < 0.36908, that is 3^63092 < 2^100000 < 3^63093',
        3**63092 < 2**100000 < 3**63093,
    )
    checker.check(
        '2^(2 - alpha) = 4/3, that is 2^2 = (4/3) * 3; and on {1, 2}: 2^2 = 3 + 1/1, 2 >= 1/(1 - c) iff c <= 1/2',
        Fraction(4, 3) * 3 == 2**2
        and 3 + Fraction(1, 1) == 2**2
        and all((1 / (1 - c) <= 2) == (c <= Fraction(1, 2)) for c in (Fraction(i, 100) for i in range(1, 100))),
    )


def check_rationals(checker: Checker, top: int) -> None:
    """Check clause (b) on every pair up to K = top."""
    good = True
    pairs = 0
    for big_k in range(1, top + 1):
        for big_n in range(big_k + 1, 3 * big_k + 4):
            if 2**big_n <= 3**big_k:
                continue
            pairs += 1
            x = Fraction(3**big_k - 2**big_k, 2**big_n - 3**big_k)
            good = good and x > 0 and x.denominator & 1 == 1
            value = x
            word = []
            for _ in range(big_n):
                word.append(value.numerator & 1)
                value = step(value)
            good = good and word == [1] * big_k + [0] * (big_n - big_k) and value == x
    checker.check(
        f'for K <= {top} and 2^N > 3^K, N <= 3K + 3 ({pairs} pairs): x = (3^K - 2^K)/(2^N - 3^K) is positive'
        ' with odd denominator, its parity word is 1^K 0^(N-K) and T^N(x) = x',
        good,
    )


def check_density(checker: Checker) -> None:
    """Exhibit pairs whose density of even steps is below constants just above c_0."""
    found = []
    for bound in (Fraction(37908, 10**5), Fraction(37008, 10**5), Fraction(36918, 10**5)):
        big_k = 1
        while True:
            big_n = big_k + 1
            while 2**big_n <= 3**big_k:
                big_n += 1
            if Fraction(big_n - big_k, big_n) < bound:
                found.append((big_k, big_n))
                break
            big_k += 1
    print('  least K with 2^N > 3^K and (N - K)/N below 0.37908, 0.37008, 0.36918: '
          + ', '.join(f'K = {k}, N = {n}' for k, n in found))
    checker.check('for each of the three constants there is a pair with 2^N > 3^K and (N - K)/N below it',
                  len(found) == 3)


def check_sign(checker: Checker) -> None:
    """Check the cycle of the remark on the sign and that its density of halvings is below c_0."""
    cycle = [Fraction(-5), Fraction(-7), Fraction(-10)]
    mirror = [-(x + 1) for x in cycle]
    walk = [3 * y / 2 if y.numerator % 2 == 0 else (y - 1) / 2 for y in mirror]
    checker.check(
        'T has the cycle -5, -7, -10 with one even step in three; its mirror image in y = x + 1 is 4, 6, 9,'
        ' with 3 * 4/2 = 6, 3 * 6/2 = 9 and (9 - 1)/2 = 4; and 1/3 < c_0, that is 2^3 < 3^2',
        [step(x) for x in cycle] == cycle[1:] + cycle[:1]
        and [x.numerator % 2 for x in cycle] == [1, 1, 0]
        and mirror == [4, 6, 9]
        and walk == mirror[1:] + mirror[:1]
        and 2**3 < 3**2,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_identity(checker, 500 if args.quick else 2000)
    check_constants(checker)
    check_rationals(checker, 8 if args.quick else 14)
    check_density(checker)
    check_sign(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
