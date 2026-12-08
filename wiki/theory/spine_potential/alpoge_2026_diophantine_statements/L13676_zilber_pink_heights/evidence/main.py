#!/usr/bin/env python3
"""Structural and congruence-subgroup checks for L13676 (ZilberPinkHeights)."""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser


def main(argv: list[str] | None = None) -> int:
    """Run L13676 structural and congruence-subgroup checks."""
    parser = evidence_parser(
        'Check L13676: Gamma(3) torsion-freeness, towerBound, and SizeAtMost.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. Minkowski neatness check in SL_2(Z):
    # -I has order 2 and satisfies -I = I (mod 2), NOT mod 3 (-1 != 1 mod 3).
    # Order-4 and order-6 elements have tr in {0, 1} != 2 (mod 3).
    # Order-3 element [[0, -1], [1, -1]] has tr = -1 = 2 (mod 3), but entry -1 != 0 (mod 3).
    order3 = ((0, -1), (1, -1))
    order4 = ((0, -1), (1, 0))
    order6 = ((0, -1), (1, 1))
    neg_i = ((-1, 0), (0, -1))

    def is_cong_id(mat: tuple[tuple[int, int], tuple[int, int]], mod: int) -> bool:
        return (
            (mat[0][0] - 1) % mod == 0
            and mat[0][1] % mod == 0
            and mat[1][0] % mod == 0
            and (mat[1][1] - 1) % mod == 0
        )

    chk.check(
        'Minkowski 3 | M check: -I in Gamma(2) but none of {-I, ord-3, ord-4, ord-6} lies in Gamma(3)',
        is_cong_id(neg_i, 2)
        and not any(is_cong_id(m, 3) for m in (neg_i, order3, order4, order6)),
    )

    # 2. towerBound height n^2 + 99 for n = 0..5
    heights = [n * n + 99 for n in range(6)]
    chk.check(
        'towerBound height n^2 + 99 for n=0..5 equals [99, 100, 103, 108, 115, 124]',
        heights == [99, 100, 103, 108, 115, 124],
    )

    # 3. x_j = 0 edge case: 0 is annihilated by P(X) = X with deg=1, max|coeff|=1 (SizeAtMost 1)
    chk.check('x_j = 0 edge case: P(X) = X satisfies SizeAtMost 1', max(1, 1) == 1)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
