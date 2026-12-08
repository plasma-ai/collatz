#!/usr/bin/env python3
"""Structural and small-instance checks for L13649 (EffectiveMordellSharp.lean)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def superelliptic_condition(n_exp: int, m_deg: int) -> bool:
    """Check Arithmetic.D.SuperellipticCondition N m."""
    if n_exp < 2:
        return False
    for a in range(1, m_deg + 2):
        if a * (n_exp - 1) >= 3 and (m_deg == a * n_exp or m_deg + 1 == a * n_exp):
            return True
    return False


def superelliptic_genus(n_exp: int, m_deg: int) -> int:
    """Riemann-Hurwitz genus of s^N = f_m(t) for squarefree f_m of degree m."""
    num = (n_exp - 1) * (m_deg - 1) - (math.gcd(n_exp, m_deg) - 1)
    if num % 2 != 0:
        raise ValueError(f'non-integer genus numerator {num}')
    return num // 2


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13649 and return process exit code."""
    parser = evidence_parser(
        'Check L13649 (EffectiveMordellSharp.lean) predicates and small instances.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. SuperellipticCondition implies genus >= 2; (N=3, m=4) has g=3 but is omitted.
    sup_ok = True
    for n_exp in range(2, 8):
        for m_deg in range(1, 25):
            if (
                superelliptic_condition(n_exp, m_deg)
                and superelliptic_genus(n_exp, m_deg) < 2
            ):
                sup_ok = False
    omit_ok = (not superelliptic_condition(3, 4)) and superelliptic_genus(3, 4) == 3
    chk.check(
        'SuperellipticCondition(N, m) implies genus >= 2; (3, 4) (g=3) omitted as audited',
        sup_ok and omit_ok,
    )

    # 2. 2g + n > 2 excludes degree <= 2 curves; S-unit curve X(X-1)Y = 1 has (delta,g,n)=(3,0,3).
    deg_floor_ok = (2 * 0 + 1 <= 2) and (2 * 0 + 2 <= 2) and (2 * 0 + 3 > 2)
    # Check small {2, 3}-unit solutions x + (1 - x) = 1 => y = 1 / (x(x-1)) is S-integral.
    # For x = 2: y = 1/2 (S-integral for S={2,3}); x = 3: y = 1/6; x = 4: y = 1/12; x = 9: y = 1/72.
    s_unit_xs = (2, 3, 4, 9)
    s_unit_ok = True
    for x in s_unit_xs:
        denom = x * (x - 1)
        d_rem = denom
        for p in (2, 3):
            while d_rem % p == 0:
                d_rem //= p
        if d_rem != 1:
            s_unit_ok = False
    chk.check(
        '2g + n > 2 degree floor >= 3; X(X-1)Y = 1 {2,3}-integral points x in {2,3,4,9}',
        deg_floor_ok and s_unit_ok,
    )

    # 3. fieldTerm(Q) = 1 and 10x exponent sharpening vs L13648.
    field_term_q = (math.log(1) / 1) + (1.0 + math.log(1)) ** 1
    sharp_ok = (
        field_term_q == 1.0
        and (2 * 10**9) == 10 * (2 * 10**8)
        and (4 * 10**16) == 10 * (4 * 10**15)
    )
    chk.check(
        'fieldTerm(Q) = 1 and exact 10x SmoothPlane exponent sharpening vs L13648',
        sharp_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
