#!/usr/bin/env python3
"""Structural and constant checks for L13653 (EffectiveSubspace)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def log2_single_bound(r: int, num_forms: int, d: int, n: int) -> int:
    """Return exact log_2(singleBound(r, num_forms, d, n))."""
    nat_log = ((d + 1) * (n + 1)).bit_length() - 1
    return (
        ((16 * (r + num_forms + 1)) ** (3 * r + 70))
        * ((d + 1) ** 7)
        * ((n + 1) ** 6)
        * ((nat_log + 1) ** 7)
    )


def padic_norm(prime: int, val: int) -> Fraction:
    """Return |val|_p as an exact Fraction for nonzero integer val."""
    m = abs(val)
    power = 1
    while m % prime == 0:
        m //= prime
        power *= prime
    return Fraction(1, power)


def schmidt_s_unit_lhs(
    x: tuple[int, int, int], primes: tuple[int, ...]
) -> tuple[Fraction, int]:
    """Compute exact Lambda(x) and H_Q(x) for x_0 + x_1 + x_2 = 1 with primitive integer x."""
    # Since gcd(x_0, x_1, x_2) = 1, finite norm ||x||_p = 1 for all p,
    # and H_Q(x) = max(|x_0|, |x_1|, |x_2|).
    h_q = max(abs(c) for c in x)
    # At infinity: drop the coordinate of maximal absolute value and use L_3(x) = 1.
    # Product of remaining 2 coordinates plus L_3(x)=1 divided by ||x||_inf^3:
    abs_sorted = sorted(abs(c) for c in x)
    inf_factor = Fraction(abs_sorted[0] * abs_sorted[1] * 1, h_q**3)
    # At each p in T: ||x||_p = 1, |L_3(x)|_p = 1, and dropping the coordinate
    # with maximal |x_i|_p (= 1) leaves product |x_0|_p |x_1|_p |x_2|_p.
    fin_factor = Fraction(1, 1)
    for p in primes:
        fin_factor *= padic_norm(p, x[0]) * padic_norm(p, x[1]) * padic_norm(p, x[2])
    return inf_factor * fin_factor, h_q


def main(argv: list[str] | None = None) -> int:
    """Run L13653 structural and constant checks."""
    parser = evidence_parser(
        'Check L13653: singleBound exponents, r=2 collapse, and S-unit Lambda(x).'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. Exact L580 setup parameters: r=3, R=4, d=1, n=0
    # 16*(3+4+1) = 128 = 2^7; 3*3+70 = 79 -> 2^(7*79) = 2^553;
    # (1+1)^7 = 2^7; (0+1)^6 = 1; (floor(log2(2)) + 1)^7 = 2^7;
    # total log_2 B(3, 4, 1, 0) = 2^(553 + 7 + 7) = 2^567.
    l2_b3410 = log2_single_bound(3, 4, 1, 0)
    chk.check(
        'L580 setup: log_2 B(3, 4, 1, 0) = 2^567 and hyperplane bound 4^3 * 4^2 = 1024',
        l2_b3410 == (1 << 567) and (4**3) * (4**2) == 1024,
    )

    # 2. r = 2 Ridout collapse: 4^2 * 3^2 = 144 << log_2 B(2, 2, 1, 0) < B(2, 2, 1, 0)
    l2_b2210 = log2_single_bound(2, 2, 1, 0)
    chk.check(
        'r = 2 collapse: hyperplane bound 144 << B(2, 2, 1, 0)',
        (4**2) * (3**2) == 144 and l2_b2210 > 144,
    )

    # 3. Exact Schmidt product on primitive {2, 3}-unit triples x_0 + x_1 + x_2 = 1:
    # Since |x_i| * prod_{p in {2,3}} |x_i|_p = 1 for {2, 3}-units,
    # Lambda(x) = (|x_0| |x_1| |x_2| / H_Q(x)^4) * prod_{p in {2,3}} |x_0 x_1 x_2|_p = H_Q(x)^(-4).
    s_unit_triples = [
        (3, -1, -1),
        (9, -4, -4),
        (27, -18, -8),
        (9, 8, -16),
        (27, 16, -42),  # 42 has prime factor 7, include 7 in T
    ]
    lhs_ok = True
    for triple in s_unit_triples:
        if sum(triple) != 1 or math.gcd(math.gcd(triple[0], triple[1]), triple[2]) != 1:
            lhs_ok = False
            continue
        primes = (2, 3, 7) if 42 in (abs(c) for c in triple) else (2, 3)
        lam, h_q = schmidt_s_unit_lhs(triple, primes)
        if lam != Fraction(1, h_q**4):
            lhs_ok = False
    chk.check(
        'Exact S-unit Schmidt product: Lambda(x) = H_Q(x)^(-4) triggers condition (1) at n = 0',
        lhs_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
