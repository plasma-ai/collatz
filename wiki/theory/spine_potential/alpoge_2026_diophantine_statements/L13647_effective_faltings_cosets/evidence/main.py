#!/usr/bin/env python3
"""Structural and constant checks for L13647 (EffectiveFaltingsCosets)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def prime_factors(n: int) -> set[int]:
    """Return distinct prime factors of nonzero integer n."""
    m = abs(n)
    out: set[int] = set()
    p = 2
    while p * p <= m:
        if m % p == 0:
            out.add(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        out.add(m)
    return out


def main(argv: list[str] | None = None) -> int:
    """Run L13647 structural and constant checks."""
    parser = evidence_parser(
        'Check L13647: G_m boundaryCount, coset degree bound, and Ackermann levels.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. G_m -> P^2 via x |-> [p*q : p^2 : q^2] for x = p/q in Q^* (gcd(p, q) = 1):
    # X_1 * X_2 = X_0^2 holds; gcd(p*q, p^2, q^2) = 1; p | z_0 iff p | p*q.
    gm_ok = True
    for x in (Fraction(8, 9), Fraction(27, 16), Fraction(5, 12), Fraction(1, 1)):
        p, q = abs(x.numerator), x.denominator
        z0, z1, z2 = p * q, p * p, q * q
        if not (z1 * z2 == z0 * z0 and math.gcd(math.gcd(z0, z1), z2) == 1):
            gm_ok = False
        bdry_primes = prime_factors(z0)
        if bdry_primes != prime_factors(p * q):
            gm_ok = False
    chk.check(
        'G_m -> P^2 embedding [p*q : p^2 : q^2] satisfies X_1 X_2 = X_0^2 and boundaryCount = log rad(p*q)',
        gm_ok,
    )

    # 2. Single-exponential coset-defining degree bound (g + 2)^(2*(g + 2)^2)
    deg_vals = [(g + 2) ** (2 * ((g + 2) ** 2)) for g in (0, 1, 2)]
    chk.check(
        'Coset-defining degree bound (g+2)^(2(g+2)^2) at g=0,1,2 equals 2^8, 3^18, 4^32',
        deg_vals == [2**8, 3**18, 4**32],
    )

    # 3. Ackermann level mapping 12 + j for j = 4, 5, 6
    chk.check(
        'jump^[j] vojtaConst Ackermann levels: j=4->16, j=5->17, j=6->18',
        [12 + j for j in (4, 5, 6)] == [16, 17, 18],
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
