#!/usr/bin/env python3
"""Exact crossover shadow for source-registry row L382.

The quoted analytic shape has bare exponent 0.94996j.  This program proves
with exact rational arithmetic and a dyadic-block induction that

    0.05004 j > 4 log2(j)  for every integer j >= 2311,

so 2^(0.94996j) < 2^j/j^4.  It does NOT control the unspecified O(log j)
term, enumerate corridor windows, or establish the source threshold.
Exit 0 means only the displayed-form consistency check passed.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

arguments = evidence_parser(
    'Check exactly that the bare 0.94996j exponent beats the j^4 '
    'charge from j=2311 onward; the source O(log j) term is excluded.'
).parse_args()
checker = Checker()


def ceil_log2(n: int) -> int:
    """Compute ceil log2."""
    if not (n >= 1):
        raise AssertionError('check failed: n >= 1')
    return (n - 1).bit_length()


def dyadic_crossover(a: Fraction, k: int, j0: int) -> bool:
    """Certificate that a*j > k*log2(j) for every integer j >= j0.

    Put n=ceil(log2(j0)). On [j0,2^n], log2(j)<=n and the left side is
    increasing, so it suffices that a*j0>k*n. At the next block and all
    later blocks it suffices that a*2^m>k*(m+1). The m=n case is checked
    below; induction is exact because doubling the left side gives
    2k(m+1) >= k(m+2) for m>=0.
    """

    n = ceil_log2(j0)
    initial_block = a * j0 > k * n
    transition = a * (1 << n) > k * (n + 1)
    induction_algebra = 2 * k * (n + 1) >= k * (n + 2)
    return initial_block and transition and induction_algebra


deficit = Fraction(5004, 100_000)
certificate = dyadic_crossover(deficit, 4, 2311)
checker.check(
    '0.05004j > 4 log2(j) for every integer j >= 2311 (exact dyadic-block certificate)',
    certificate,
)
checker.check(
    'displayed exponent deficit is exactly 1 - 0.94996 = 0.05004',
    1 - Fraction(94_996, 100_000) == deficit,
)

print(
    'scope note: this certifies only the bare-exponent ordering; '
    'the O(log j) constant and exact window count are not in-tree.'
)
sys.exit(checker.finish())
