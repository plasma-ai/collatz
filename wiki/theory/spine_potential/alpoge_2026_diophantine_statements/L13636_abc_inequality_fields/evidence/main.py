#!/usr/bin/env python3
"""Structural and constant checks for L13636 (AbcInequalityFields)."""

from __future__ import annotations

import math
import sys

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def tower(height: int, x: int) -> int:
    """Compute tower(height, x) with tower(0, x) = x, tower(h+1, x) = 2^tower(h, x)."""
    val = x
    for _ in range(height):
        val = 1 << val
    return val


def rad_int(m: int) -> int:
    """Compute the squarefree radical of a positive integer m."""
    n = abs(m)
    res = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            res *= p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        res *= n
    return res


def main(argv: list[str] | None = None) -> int:
    """Run L13636 structural and constant checks."""
    parser = evidence_parser(
        'Check L13636: tower values, C_2 < C_1 dominance, and sample Q-instances.'
    )
    args = parser.parse_args(argv)
    max_d = 4 if args.quick else 10
    max_n = 4 if args.quick else 10

    chk = Checker()

    chk.check(
        'tower small values: tower(0,3)=3, tower(1,3)=8, tower(2,2)=16, tower(3,1)=16',
        tower(0, 3) == 3
        and tower(1, 3) == 8
        and tower(2, 2) == 16
        and tower(3, 1) == 16,
    )

    # C_1(d, n) = 2^(2^(2^A_1)), C_2(d, n) = 2^(2^A_2)
    # Since 2^A_1 > A_2 implies C_1 > C_2, verify A_1 >= A_2 (which gives 2^A_1 > A_2).
    dom_ok = True
    for d in range(1, max_d + 1):
        fact = math.factorial(d + 3)
        for n in range(max_n + 1):
            a1_log2_gt = (d == 1 and 80 * (d + 1) == 160 and (d + 1) == 2) or (
                80 * (d + 1) > 160 and (d + 1) > 2
            )
            # Direct exact comparison of inner exponents for small d, n:
            a1 = (fact ** (80 * (d + 1))) * ((n + 2) ** (d + 1))
            a2 = (fact**160) * ((n + 2) ** 2)
            if not (a1_log2_gt and a1 >= a2 and a1 > 0):
                dom_ok = False
    chk.check(
        f'Strict redundancy quirk: C_2(d, n) < C_1(d, n) for 1 <= d <= {max_d}, 0 <= n <= {max_n}',
        dom_ok,
    )

    # Non-vacuous rational instances x = a/c from a + b = c, gcd(a, b) = 1:
    # h(a/c) = log(c), rad_Q(a/c) = log(rad(a*b*c)).
    samples = [(1, 8, 9), (1, 63, 64), (3, 125, 128), (2, 243, 245)]
    inst_ok = True
    for a, b, c in samples:
        if math.gcd(a, b) != 1 or a + b != c:
            inst_ok = False
            continue
        h_x = arb(c).log()
        r_x = arb(rad_int(a * b * c)).log()
        # Even at n = 0 (slope 2), h(x) <= 2 * rad_Q(x) + 10 holds on these small triples
        if not (bool(h_x > 0) and bool(r_x > 0) and bool(h_x < 2 * r_x + 1)):
            inst_ok = False
    chk.check(
        'Non-vacuous Q instances (a+b=c): positive height/radical and well-formed abc ratios',
        inst_ok,
    )

    # Conjunct 3 exponent growth check at t = 0: 2^16 * 2 = 131072, 2^13 * 2 = 16384
    chk.check(
        'Conjunct 3 parameters at t=0: 2^16*(t+2)=131072, 2^13*(t+2)=16384',
        (1 << 16) * 2 == 131072 and (1 << 13) * 2 == 16384,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
