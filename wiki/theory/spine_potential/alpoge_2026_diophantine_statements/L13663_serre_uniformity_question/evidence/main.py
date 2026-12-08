#!/usr/bin/env python3
"""Structural and constant checks for L13663 (SerreUniformityQuestion.lean)."""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def weierstrass_invariants(
    a1: int, a2: int, a3: int, a4: int, a6: int
) -> tuple[int, int, int]:
    """Compute exact Weierstrass invariants (c4, c6, Delta) over Z."""
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -(b2**3) + 36 * b2 * b4 - 216 * b6
    delta = -(b2 * b2 * b8) - 8 * (b4**3) - 27 * (b6**2) + 9 * b2 * b4 * b6
    return c4, c6, delta


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13663 and return process exit code."""
    parser = evidence_parser(
        'Check L13663 (SerreUniformityQuestion.lean) invariants and bound hierarchy.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Weierstrass invariant normalization g_2 = c_4/12, g_3 = c_6/216.
    curves = [
        ((0, -1, 1, 0, 0), -11),  # 11a1: Y^2 + Y = X^3 - X^2
        ((0, 0, 0, -1, 1), -368),  # Y^2 = X^3 - X + 1
    ]
    inv_ok = True
    for coeffs, expected_delta in curves:
        c4, c6, delta = weierstrass_invariants(*coeffs)
        g2 = Fraction(c4, 12)
        g3 = Fraction(c6, 216)
        if delta != expected_delta or (g2**3 - 27 * (g3**2)) != Fraction(delta):
            inv_ok = False
        if (c4**3 - c6**2) != 1728 * delta:
            inv_ok = False
    chk.check(
        'Weierstrass normalization g_2 = c_4/12, g_3 = c_6/216 satisfies g_2^3 - 27 g_3^2 = Delta',
        inv_ok,
    )

    # 2. Hierarchy of the four explicit prime bounds.
    # For all d >= 1: 360 d^2 + 13 >= 373 > 20; at d = 1: 161 < 2^20.
    hier_ok = (
        all(360 * d * d + 13 >= 373 > 20 for d in range(1, 20))
        and 161 < (1 << 20)
        and (252500 * (1 << 1) + 8) < (1 << 20)
    )
    chk.check(
        'Bound hierarchy: StrongUniformity exponent >= 373 > 20; Q bound 2^(2^161) sharpest',
        hier_ok,
    )

    # 3. Direct enumeration of SL_2(F_p) and GL_2(F_p) for p in {2, 3, 5}.
    grp_ok = True
    for p in (2, 3, 5):
        sl_cnt = 0
        gl_cnt = 0
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    for d in range(p):
                        det = (a * d - b * c) % p
                        if det != 0:
                            gl_cnt += 1
                            if det == 1:
                                sl_cnt += 1
        if sl_cnt != p * (p * p - 1) or gl_cnt != (p - 1) * p * (p * p - 1):
            grp_ok = False
    chk.check('Direct SL_2(F_p) and GL_2(F_p) group counts for p in {2, 3, 5}', grp_ok)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
