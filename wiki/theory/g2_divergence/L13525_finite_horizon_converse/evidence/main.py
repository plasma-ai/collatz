#!/usr/bin/env python3
"""Checks for L13525 (the converse of the finite-horizon criterion).

C is the ordinary map: n/2 for even n and 3n + 1 for odd n. The claim is
conditional on a preprint statement, uses an asymptotic clause of L13524 and
assumes the conjecture, so no computation tests it. The run checks the steps
of its proof that are exact.

Checks:

1. The constants, in ball arithmetic. d = 3/log(4/3) lies between 10.42817
   and 10.42818. The coefficient
   c(B) = 1/log 2 + (1 + log2(3 + 1/B)) / log(4/3) of the clock of a hit is
   above d, decreases along B = 2, 5, 16, 64, 1024, 10^6, and is within
   10^-5 of d at B = 10^6; and 1/log 2 + (1 + log2 3)/log(4/3) = d.
2. The clock of a hit. For every n up to 4096 and each B in 2, 5, 16, 64:
   with n = 2^a m, m odd, and u_j the first odd term of the orbit of m that
   is at most B, reached after the exponents v_0, ..., v_(j-1): the ordinary
   orbit of n is at u_j at the time h = a + j + v_0 + ... + v_(j-1), and
   2^(v_0 + ... + v_(j-1)) u_j B^j <= (3B + 1)^j m, which is the inequality
   2^(sum v) u_j <= (3 + 1/B)^j m in integers.
3. The finite set. For B = 64, the orbits of 1, ..., B reach 1; their union
   has 203 values; every value at least 3 in it reaches a smaller value,
   after at most 96 steps.

What the run cannot show: the two statements the claim rests on, and the
claim itself. The program reads no input and writes no file. Exit status 0
means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13525_finite_horizon_converse/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import sys

from flint import arb, ctx

from tools import Checker, evidence_parser


def ordinary(x: int) -> int:
    """Return the ordinary map at x."""
    return x // 2 if x % 2 == 0 else 3 * x + 1


def check_constants(checker: Checker) -> None:
    """Check the constants of the clock of a hit."""
    ctx.prec = 200
    ln2 = arb(2).log()
    ln43 = (arb(4) / 3).log()
    d = 3 / ln43
    checker.check(
        'd = 3/log(4/3) lies between 10.42817 and 10.42818',
        bool(d > arb('10.42817')) and bool(d < arb('10.42818')),
    )

    def coefficient(bound: int) -> arb:
        return 1 / ln2 + (1 + (3 + arb(1) / bound).log() / ln2) / ln43

    values = [coefficient(bound) for bound in (2, 5, 16, 64, 1024, 10**6)]
    decreasing = all(bool(values[i] > values[i + 1]) for i in range(len(values) - 1))
    checker.check(
        'the coefficient of the clock of a hit is above d, decreases with B,'
        ' and is within 1e-5 of d at B = 10^6',
        decreasing and bool(values[-1] > d) and bool(values[-1] - d < arb('1e-5')),
    )
    limit = 1 / ln2 + (1 + arb(3).log() / ln2) / ln43
    checker.check(
        '1/log 2 + (1 + log2 3)/log(4/3) = 3/log(4/3)',
        bool(abs(limit - d) < arb('1e-50')),
    )


def check_clock(checker: Checker, top: int) -> None:
    """Check the ordinary time of the first odd term at most B, and its bound."""
    good = True
    cases = 0
    for bound in (2, 5, 16, 64):
        for n in range(1, top + 1):
            a = (n & -n).bit_length() - 1
            m = n >> a
            u = m
            j = 0
            total = 0
            while u > bound:
                z = 3 * u + 1
                v = (z & -z).bit_length() - 1
                total += v
                u = z >> v
                j += 1
            h = a + j + total
            x = n
            for _ in range(h):
                x = ordinary(x)
            good = (
                good and x == u and 2**total * u * bound**j <= (3 * bound + 1) ** j * m
            )
            cases += 1
    checker.check(
        f'{cases} cases: the orbit is at the first small odd term at the time h,'
        ' and 2^(sum v) u_j <= (3 + 1/B)^j m',
        good,
    )


def check_finite_set(checker: Checker) -> None:
    """Check that the values on the orbits of 1, ..., 64 all drop below themselves."""
    values = set()
    for start in range(1, 65):
        x = start
        while x != 1:
            values.add(x)
            x = ordinary(x)
        values.add(1)
    longest = 0
    good = True
    for y in values:
        if y < 3:
            continue
        x = y
        steps = 0
        while x >= y:
            x = ordinary(x)
            steps += 1
            if steps > 10**5:
                good = False
                break
        longest = max(longest, steps)
    checker.check(
        f'the orbits of 1, ..., 64 hold {len(values)} values; each value at least 3'
        f' reaches a smaller one, after at most {longest} steps',
        good and len(values) == 203 and longest == 96,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_constants(checker)
    check_clock(checker, 1024 if args.quick else 4096)
    check_finite_set(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
