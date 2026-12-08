#!/usr/bin/env python3
"""Structural and instance checks for L13654 (ErdosSzemeredi)."""

from __future__ import annotations

import itertools
import sys

from tools import Checker, evidence_parser


def sums_h(h: int, elems: set[int]) -> set[int]:
    """Compute h-fold sumset of elems."""
    return {sum(tup) for tup in itertools.product(elems, repeat=h)}


def prods_h(h: int, elems: set[int]) -> set[int]:
    """Compute h-fold product set of elems."""
    res: set[int] = set()
    for tup in itertools.product(elems, repeat=h):
        prod = 1
        for val in tup:
            prod *= val
        res.add(prod)
    return res


def main(argv: list[str] | None = None) -> int:
    """Run L13654 structural and instance checks."""
    parser = evidence_parser(
        'Check L13654: h-fold sum/product sets and tower-9 parameters.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. Arithmetic progression vs geometric progression at h = 2, 3
    ap = set(range(1, 9))
    gp = {1 << i for i in range(8)}
    ap_s2, ap_p2 = len(sums_h(2, ap)), len(prods_h(2, ap))
    gp_s2, gp_p2 = len(sums_h(2, gp)), len(prods_h(2, gp))
    chk.check(
        'h=2 duality: AP has |A+A|=15 < |A*A|=30; GP has |A*A|=15 < |A+A|=36',
        ap_s2 == 15 and ap_p2 == 30 and gp_p2 == 15 and gp_s2 == 36,
    )

    ap_s3, ap_p3 = len(sums_h(3, ap)), len(prods_h(3, ap))
    gp_s3, gp_p3 = len(sums_h(3, gp)), len(prods_h(3, gp))
    chk.check(
        'h=3 duality: AP |3A|=22 < |A^3|; GP |A^3|=22 < |3A|',
        ap_s3 == 22 and ap_p3 > ap_s3 and gp_p3 == 22 and gp_s3 > gp_p3,
    )

    # 2. Edge case 0 in A for ManyTerms
    zero_only = {0}
    with_zero = {0, 1, 2, 4}
    chk.check(
        'ManyTerms 0 in A edge case: {0} gives max=1; {0,1,2,4} gives |2A|=8 > |A|=4',
        max(len(sums_h(2, zero_only)), len(prods_h(2, zero_only))) == 1
        and len(sums_h(2, with_zero)) == 8,
    )

    # 3. Inner tower arguments at (h, d, n) = (2, 1, 0)
    chk.check(
        'Tower-9 inner arguments at d=1, n=0, h=2: ThreeSets=10^9+1, ManyTerms=16*10^9+2',
        (10**9) * (1**2) + 1 == 1_000_000_001
        and (10**9) * (2**4) * (1**2) + 1 + 1 == 16_000_000_002,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
