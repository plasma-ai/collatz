#!/usr/bin/env python3
"""Exact constant shadows for claim L538 (the far-band window cap).

This program proves with exact rational arithmetic and dyadic-block inductions:

* 0.0498j > 3 log2(j) for all integer j >= 994;
* 0.0498j > 4 log2(j) for all integer j >= 1279;
* 0.6637j > 0.6309j+1 first holds at integer j=31, hence for j>=40.

These imply consistency of the bare 0.9502j exponent with the displayed j^3
and j^4 shapes.  They do not define r(j), enumerate windows, or prove either
cap. Exit 0 means only these constant checks passed.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

arguments = evidence_parser(
    "Check L538's bare-exponent j^3/j^4 crossovers and displayed "
    'Theta-versus-radius threshold arithmetic exactly.'
).parse_args()
checker = Checker()


def ceil_log2(n: int) -> int:
    """Compute ceil log2."""
    if not (n >= 1):
        raise AssertionError('check failed: n >= 1')
    return (n - 1).bit_length()


def dyadic_crossover(a: Fraction, k: int, j0: int) -> bool:
    """Certificate that a*j > k*log2(j) for every integer j >= j0."""

    n = ceil_log2(j0)
    initial_block = a * j0 > k * n
    transition = a * (1 << n) > k * (n + 1)
    # Once a*2^m > k(m+1), doubling yields the next inequality because
    # 2(m+1) >= m+2. This finite check records the induction's base algebra.
    induction_algebra = 2 * k * (n + 1) >= k * (n + 2)
    return initial_block and transition and induction_algebra


deficit = Fraction(498, 10_000)
checker.check(
    'displayed exponent deficit is exactly 1 - 0.9502 = 0.0498',
    1 - Fraction(9502, 10_000) == deficit,
)
checker.check(
    '0.0498j > 3 log2(j) for every integer j >= 994',
    dyadic_crossover(deficit, 3, 994),
)
checker.check(
    '0.0498j > 4 log2(j) for every integer j >= 1279',
    dyadic_crossover(deficit, 4, 1279),
)

theta = Fraction(6637, 10_000)
radius = Fraction(6309, 10_000)
margin = theta - radius
checker.check(
    '0.6637j > 0.6309j+1 first holds at integer j=31',
    margin * 31 > 1 and margin * 30 <= 1,
)
checker.check(
    'the threshold comparison therefore holds throughout j >= 40',
    margin > 0 and margin * 40 > 1,
)

print(
    'scope note: bare-exponent and linear-threshold arithmetic only; '
    'r(j), window counts, and asymptotic multipliers remain external.'
)
sys.exit(checker.finish())
