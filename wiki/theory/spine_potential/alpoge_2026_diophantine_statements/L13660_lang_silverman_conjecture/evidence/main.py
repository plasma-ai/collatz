#!/usr/bin/env python3
"""Structural checks for L13660 (LangSilvermanConjecture.lean)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def q_form(x: int, y: int) -> Fraction:
    """Evaluate positive-definite quadratic form 2 x^2 + x y + 3 y^2."""
    return Fraction(2 * x * x + x * y + 3 * y * y)


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13660 and return process exit code."""
    parser = evidence_parser(
        'Check L13660 (LangSilvermanConjecture.lean) canonical height and regulator.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Quadratic canonical height limit kills linear term l * n.
    q_val, lin_val, const_val = 2.5, 17.0, -4.0
    n_large = 10**6
    approx = (q_val * (n_large**2) + lin_val * n_large + const_val) / (n_large**2)
    chk.check(
        'h(n P)/n^2 extracts pure quadratic part q (kills linear term l*n)',
        abs(approx - q_val) < 1e-4,
    )

    # 2. Rank-2 Néron-Tate pairing and regulator determinant.
    e1 = (1, 0)
    e2 = (0, 1)
    p11 = Fraction(1, 2) * (q_form(2, 0) - q_form(*e1) - q_form(*e1))
    p22 = Fraction(1, 2) * (q_form(0, 2) - q_form(*e2) - q_form(*e2))
    p12 = Fraction(1, 2) * (q_form(1, 1) - q_form(*e1) - q_form(*e2))
    reg_det = p11 * p22 - p12 * p12
    chk.check(
        'Rank-2 Néron-Tate regulator det = 23/4 > 0 via polarization identity',
        p11 == Fraction(2)
        and p22 == Fraction(3)
        and p12 == Fraction(1, 2)
        and reg_det == Fraction(23, 4),
    )

    # 3. HeightGap T = 0 boundary and rank-2 lattice ball count check.
    b_val = 4
    t0_bound = b_val * (math.isqrt(b_val * 0) + 1) ** 2
    lat_ok = t0_bound == b_val
    for t_val in (0, 1, 2, 5, 10):
        # Count (x, y) in Z^2 with (x^2 + y^2) / b_val <= t_val, i.e. x^2 + y^2 <= b_val * t_val.
        rad_sq = b_val * t_val
        rad = math.isqrt(rad_sq)
        cnt = sum(
            1
            for x in range(-rad, rad + 1)
            for y in range(-rad, rad + 1)
            if x * x + y * y <= rad_sq
        )
        bound = b_val * (math.isqrt(b_val * t_val) + 1) ** 2
        if cnt > bound:
            lat_ok = False
    chk.check(
        'HeightGap T = 0 gives B and bounds rank-2 lattice counts for T in {0,1,2,5,10}',
        lat_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
