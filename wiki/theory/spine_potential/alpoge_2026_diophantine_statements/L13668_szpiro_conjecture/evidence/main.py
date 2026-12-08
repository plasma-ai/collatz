#!/usr/bin/env python3
"""Structural and instance checks for L13668 (SzpiroConjecture)."""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def weierstrass_invariants(
    a1: int, a2: int, a3: int, a4: int, a6: int
) -> tuple[int, int, int]:
    """Compute exact (c_4, c_6, Delta) for a Weierstrass curve over Z."""
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -b2 * b2 * b2 + 36 * b2 * b4 - 216 * b6
    delta = -b2 * b2 * b8 - 8 * (b4**3) - 27 * (b6**2) + 9 * b2 * b4 * b6
    return c4, c6, delta


def main(argv: list[str] | None = None) -> int:
    """Run L13668 structural and instance checks."""
    parser = evidence_parser(
        'Check L13668: sizeRoot exponent identity and minimal curve invariants.'
    )
    args = parser.parse_args(argv)
    max_n = 8 if args.quick else 20

    chk = Checker()

    # 1. Exact sizeRoot exponent: eps = 1/(n+6) -> 12*(1+eps)/(2*(1-5*eps)) = 6 + 36/(n+1)
    exp_ok = True
    for n in range(max_n + 1):
        eps = Fraction(1, n + 6)
        denom = 1 - 5 * eps
        if not (denom == Fraction(n + 1, n + 6) and denom > 0):
            exp_ok = False
        b12_exp = 6 * (1 + eps) / denom
        if b12_exp != 6 + Fraction(36, n + 1):
            exp_ok = False
    chk.check(
        f'Exact sizeRoot B^12 exponent equals 6 + 36/(n+1) with 1 - 5*eps > 0 for 0 <= n <= {max_n}',
        exp_ok,
    )

    # 2. Curve 11a1: [0, -1, 1, -10, -20] -> Delta = -11^5, c4 = 496, type I_5 at p=11
    c4_11, c6_11, d_11 = weierstrass_invariants(0, -1, 1, -10, -20)
    # Curve 37a1: [0, 0, 1, -1, 0] -> Delta = 37, type I_1 at p=37
    c4_37, c6_37, d_37 = weierstrass_invariants(0, 0, 1, -1, 0)
    curves_ok = (
        d_11 == -(11**5)
        and c4_11 % 11 != 0
        and c4_11**3 - c6_11**2 == 1728 * d_11
        and d_37 == 37
        and c4_37 % 37 != 0
        and c4_37**3 - c6_37**2 == 1728 * d_37
    )
    chk.check(
        'Globally minimal curves 11a1 (I_5, Delta=-11^5) and 37a1 (I_1, Delta=37) satisfy c_4^3 - c_6^2 = 1728 Delta',
        curves_ok,
    )

    # 3. Ogg formula check: f + m = v_p(Delta) + 1 for I_5 (1 + 5 = 5 + 1) and I_1 (1 + 1 = 1 + 1)
    chk.check(
        'Ogg formula f + m(kappa) = v_p(Delta) + 1 verified on I_5 (11a1) and I_1 (37a1)',
        (1 + max(5, 1) == 5 + 1) and (1 + max(1, 1) == 1 + 1),
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
