#!/usr/bin/env python3
"""Structural and instance checks for L13650 (EffectiveRidout)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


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
    alpha = arb(2).sqrt()
    coprime6_pairs = [(7, 5), (41, 29), (239, 169)]
    ridout_ok = True
    for x, y in coprime6_pairs:
        if math.gcd(x, y) != 1 or x == 0 or y <= 0:
            ridout_ok = False
            continue
        prod_s = Fraction(1, 1)
        for p in s_primes:
            prod_s *= padic_norm(p, x) * padic_norm(p, y)
        prod_s_arb = arb(prod_s.numerator) / prod_s.denominator
        rhs = abs(alpha - arb(x) / y) * prod_s_arb
        if not (prod_s == 1 and bool(rhs > arb(1) / (y**3))):
            ridout_ok = False
    # (b) Small-y necessity check: at (17, 12) (y = 12 = 2^2 * 3 is {2, 3}-smooth),
    # |sqrt(2) - 17/12| * |12|_2 * |12|_3 < 12^(-3), showing the threshold C(d, t) is essential.
    prod_17_12 = padic_norm(2, 12) * padic_norm(3, 12)
    rhs_17_12 = (
        abs(alpha - arb(17) / 12) * arb(prod_17_12.numerator) / prod_17_12.denominator
    )
    chk.check(
        'sqrt(2) Pell convergents: coprime-to-6 exceed y^(-3); smooth (17, 12) falls below 12^(-3) (threshold needed)',
        ridout_ok
        and prod_17_12 == Fraction(1, 12)
        and bool(rhs_17_12 < arb(1) / (12**3)),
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
