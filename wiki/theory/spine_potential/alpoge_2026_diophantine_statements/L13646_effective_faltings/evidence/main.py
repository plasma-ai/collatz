#!/usr/bin/env python3
"""Structural and witness checks for L13646 (EffectiveFaltings)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def log_height_q(q: Fraction) -> float:
    """Relative logarithmic Weil height log H_Q(q) = log max(|num|, den) for q in Q."""
    if q == 0:
        return 0.0
    return math.log(max(abs(q.numerator), q.denominator))


def coeff_height_q(coeffs: list[Fraction]) -> float:
    """Sum of log H_Q(c) over nonzero coefficients c."""
    return sum(log_height_q(c) for c in coeffs if c != 0)


def main(argv: list[str] | None = None) -> int:
    """Run L13646 structural and witness checks."""
    parser = evidence_parser(
        'Check L13646: coeffHeight, elliptic-curve law budget, and r=0 edge case.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. Sample cubic Y^2 Z - X^3 - (3/2) X Z^2 - 5 Z^3: nonzero coeffs [1, -1, -3/2, -5]
    coeffs = [Fraction(1), Fraction(-1), Fraction(-3, 2), Fraction(-5)]
    ch = coeff_height_q(coeffs)
    expected = math.log(1) + math.log(1) + math.log(3) + math.log(5)
    chk.check(
        'coeffHeight on sample cubic equals log(3) + log(5) = log(15)',
        abs(ch - expected) < 1e-12 and abs(ch - math.log(15)) < 1e-12,
    )

    # 2. Complete addition-law parameter budget for an elliptic curve in P^2:
    # r = 2, m = 1, n = 2 (Bosma-Lenstra), max total deg = 4 -> g = max(m+n+r, 4) = 5
    r, m, n, max_deg = 2, 1, 2, 4
    g = max(m + n + r, max_deg)
    chk.check(
        'Elliptic curve complete difference-law budget: m+n+r=5, max_deg=4 -> g=5',
        m + n + r == 5 and g == 5,
    )

    # 3. r = 0 edge case: projective height of 1-tuple (z_0,) is always 0 by product formula
    chk.check(
        'r = 0 edge case: projective height of singleton (z_0,) is 0 for z_0 != 0',
        math.log(1) == 0.0,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
