#!/usr/bin/env python3
"""Structural checks for L13665 (SharpMordellConjecture.lean)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def proj_height_int_q(coords: list[Fraction]) -> int:
    """Compute exact projective multiplicative height H([c_0 : ... : c_k]) over Q."""
    lcm_den = 1
    for c in coords:
        lcm_den = math.lcm(lcm_den, c.denominator)
    ints = [c.numerator * (lcm_den // c.denominator) for c in coords]
    g = 0
    for v in ints:
        g = math.gcd(g, abs(v))
    if g == 0:
        return 1
    return max(abs(v) // g for v in ints)


def proj_log_height_q(coords: list[Fraction]) -> arb:
    """Compute certified projective logarithmic height h([c_0 : ... : c_k]) over Q."""
    return arb(proj_height_int_q(coords)).log()


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13665 and return process exit code."""
    parser = evidence_parser(
        'Check L13665 (SharpMordellConjecture.lean) ampleness and diffHeight.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Ampleness threshold 2g + m > 2 <=> 2g + (m + 1) > 3.
    amp_ok = all(
        (2 * g + m > 2) == (2 * g + (m + 1) > 3) for g in range(6) for m in range(6)
    )
    boundary_ok = (
        (2 * 0 + 3 > 2)
        and (2 * 1 + 1 > 2)
        and (2 * 2 + 0 > 2)
        and not (2 * 0 + 2 > 2)
        and not (2 * 1 + 0 > 2)
    )
    chk.check(
        'Ampleness threshold 2g + m > 2 <=> 2g + n > 3 and boundary pairs verified',
        amp_ok and boundary_ok,
    )

    # 2. diffHeight on {0, 1, c/a} for coprime ABC triples a + b = c equals log max(|a|, |b|, |c|).
    abc_triples = [(1, 8, 9), (5, 27, 32), (1, 48, 49), (2, 243, 245)]
    diff_ok = True
    for a, b, c in abc_triples:
        if a + b != c or math.gcd(a, b) != 1:
            diff_ok = False
        x = Fraction(c, a)
        pts = [Fraction(0), Fraction(1), x]
        diffs = [pts[i] - pts[j] for i in range(3) for j in range(3)]
        dh_int = proj_height_int_q(diffs)
        dh = proj_log_height_q(diffs)
        expected_int = max(a, b, c)
        expected = arb(expected_int).log()
        if dh_int != expected_int or not dh.overlaps(expected):
            diff_ok = False
    chk.check(
        'diffHeight({0, 1, c/a}) = log max(a, b, c) on coprime ABC triples',
        diff_ok,
    )

    # 3. HasHeight positive sign check on P^1 with Z = {0, 1, 2}: h([1 : t]) = log max(|p|, |q|) > 0.
    sign_ok = True
    for t in (Fraction(5, 3), Fraction(17, 4), Fraction(101, 7)):
        h_s_int = proj_height_int_q([Fraction(1), t])
        h_b_int = proj_height_int_q([Fraction(1)])
        h_s = proj_log_height_q([Fraction(1), t])
        h_b = proj_log_height_q([Fraction(1)])
        expected_int = max(abs(t.numerator), t.denominator)
        expected = arb(expected_int).log()
        if (
            h_s_int != expected_int
            or h_b_int != 1
            or not (h_s - h_b).overlaps(expected)
        ):
            sign_ok = False
        if not bool(h_s - h_b > 0):
            sign_ok = False
    chk.check(
        'HasHeight sign logHeight(a) - logHeight(b) > 0 matches +h(t) on P^1', sign_ok
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
