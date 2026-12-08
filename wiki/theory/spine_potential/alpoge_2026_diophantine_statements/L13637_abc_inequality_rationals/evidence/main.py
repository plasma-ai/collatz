#!/usr/bin/env python3
"""Structural and instance checks for L13637 (AbcInequalityRationals)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def natural_radical(m: int) -> int:
    """Compute rad(m) = product of distinct prime factors of m, with rad(0)=rad(1)=1."""
    if m <= 1:
        return 1
    n = m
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


def tower(height: int, x: int) -> int:
    """Compute tower(height, x)."""
    val = x
    for _ in range(height):
        val = 1 << val
    return val


def main(argv: list[str] | None = None) -> int:
    """Run L13637 structural and instance checks."""
    parser = evidence_parser(
        'Check L13637: rad, tower, high-quality abc triples, and Collatz triples.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    chk.check(
        'Edge cases: rad(0)=1, rad(1)=1, rad(72)=6, tower(2, 2)=16',
        natural_radical(0) == 1
        and natural_radical(1) == 1
        and natural_radical(72) == 6
        and tower(2, 2) == 16,
    )

    # Classic high-quality abc triples: (1, 8, 9), (3, 125, 128), Reyssat (2, 3^10*109, 23^5)
    triples = [
        (1, 8, 9),
        (3, 125, 128),
        (2, (3**10) * 109, 23**5),
    ]
    triples_ok = True
    for a, b, c in triples:
        if not (a > 0 and b > 0 and math.gcd(a, b) == 1 and a + b == c):
            triples_ok = False
            continue
        r = natural_radical(a * b * c)
        if not (r >= 2 and c > r):
            triples_ok = False
    chk.check(
        'High-quality abc triples satisfy hypotheses with c > rad(abc) >= 2',
        triples_ok,
    )

    # Collatz single-odd-run peak triples: x_r = 2^d * m - 1 -> 3^d * m - 1 = 2^g * w
    collatz_ok = True
    for d in range(2, 8):
        for m in (1, 5, 7, 11):
            rhs = (3**d) * m - 1
            g = (rhs & -rhs).bit_length() - 1
            w = rhs >> g
            a, b, c = 1, (1 << g) * w, (3**d) * m
            if not (a + b == c and math.gcd(a, b) == 1):
                collatz_ok = False
            if natural_radical(a * b * c) > 6 * natural_radical(m * w):
                collatz_ok = False
    chk.check(
        'Collatz single-odd-run peak triples (1, 2^g w, 3^d m): coprime and rad(abc) <= 6 rad(mw)',
        collatz_ok,
    )

    # Exponent check: at n = 0, inner tower arg is 12*0 + 90 = 90; at n = 1, 102
    chk.check(
        'Tower argument 12n + 90 at n = 0, 1, 2 equals 90, 102, 114',
        [12 * n + 90 for n in range(3)] == [90, 102, 114],
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
