#!/usr/bin/env python3
"""Structural and instance checks for L13650 (EffectiveRidout)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def padic_norm(prime: int, n: int) -> Fraction:
    """Return |n|_p = p^(-v_p(n)) as an exact Fraction for nonzero integer n."""
    m = abs(n)
    power = 1
    while m % prime == 0:
        m //= prime
        power *= prime
    return Fraction(1, power)


def main(argv: list[str] | None = None) -> int:
    """Run L13650 structural and instance checks."""
    parser = evidence_parser(
        'Check L13650: p-adic norms, sqrt(2) Ridout instances, and exponents.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. Exact p-adic norm checks on S = {2, 3}
    s_primes = (2, 3)
    pnorm_ok = (
        padic_norm(2, 24) == Fraction(1, 8)
        and padic_norm(3, 24) == Fraction(1, 3)
        and padic_norm(2, 27) == Fraction(1, 1)
        and padic_norm(3, 27) == Fraction(1, 27)
    )
    chk.check('Exact p-adic norms for S = {2, 3}', pnorm_ok)

    # 2. Sample Ridout inequality on alpha = sqrt(2), f(X) = X^2 - 2 (d = 2, ||f||_1 = 3):
    # (a) Pell convergents coprime to 6 satisfy rhs > y^(-3) directly.
    alpha = math.sqrt(2.0)
    coprime6_pairs = [(7, 5), (41, 29), (239, 169)]
    ridout_ok = True
    for x, y in coprime6_pairs:
        if math.gcd(x, y) != 1 or x == 0 or y <= 0:
            ridout_ok = False
            continue
        prod_s = Fraction(1, 1)
        for p in s_primes:
            prod_s *= padic_norm(p, x) * padic_norm(p, y)
        rhs = abs(alpha - x / y) * float(prod_s)
        if not (prod_s == 1 and rhs > y ** (-3.0)):
            ridout_ok = False
    # (b) Small-y necessity check: at (17, 12) (y = 12 = 2^2 * 3 is {2, 3}-smooth),
    # |sqrt(2) - 17/12| * |12|_2 * |12|_3 < 12^(-3), showing the threshold C(d, t) is essential.
    prod_17_12 = padic_norm(2, 12) * padic_norm(3, 12)
    rhs_17_12 = abs(alpha - 17 / 12) * float(prod_17_12)
    chk.check(
        'sqrt(2) Pell convergents: coprime-to-6 exceed y^(-3); smooth (17, 12) falls below 12^(-3) (threshold needed)',
        ridout_ok and prod_17_12 == Fraction(1, 12) and rhs_17_12 < 12 ** (-3.0),
    )

    # 3. Inner exponent check of ridoutExplicit(d, t) at (d, t) = (2, 0):
    # (2d + 4)^(24*(t+1)^2 + 2) = 8^26 = 2^78
    inner_2_0 = (2 * 2 + 4) ** (24 * ((0 + 1) ** 2) + 2)
    chk.check(
        'ridoutExplicit(2, 0) inner exponent (2d+4)^(24(t+1)^2+2) equals 8^26 = 2^78',
        inner_2_0 == (1 << 78),
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
