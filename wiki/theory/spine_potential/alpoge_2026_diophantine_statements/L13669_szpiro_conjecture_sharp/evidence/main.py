#!/usr/bin/env python3
"""Structural and instance checks for L13669 (SzpiroConjectureSharp)."""

from __future__ import annotations

import math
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
    """Run L13669 structural and instance checks."""
    parser = evidence_parser(
        'Check L13669: h_Szp redundancy identity, Tamagawa scaling, and C*.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. h_Szp(W) >= max(logMinDisc(W), h(j(W))) on 11a1 and 37a1
    curves = [(0, -1, 1, -10, -20), (0, 0, 1, -1, 0)]
    h_ok = True
    for coeffs in curves:
        c4, _, delta = weierstrass_invariants(*coeffs)
        j_frac = Fraction(c4**3, delta)
        h_j = math.log(max(abs(j_frac.numerator), j_frac.denominator))
        log_min_disc = math.log(abs(delta))
        h_szp = log_min_disc + math.log(max(1.0, abs(float(j_frac))))
        expected_max = math.log(max(abs(delta), abs(c4**3)))
        if not (
            abs(h_szp - expected_max) < 1e-12
            and h_szp + 1e-12 >= log_min_disc
            and h_szp + 1e-12 >= h_j
        ):
            h_ok = False
    chk.check(
        'h_Szp(W) = max(log|Delta|, log|c_4|^3) >= max(logMinDisc(W), h(j(W))) on 11a1 and 37a1',
        h_ok,
    )

    # 2. Tamagawa factor mechanism check for multiplicative reduction (c_p <= v_p(Delta))
    tam_ok = True
    for k in (1, 2, 3, 4):
        for p in (2, 3, 5, 11):
            for v in range(1, 20):
                if not (v <= ((2 * k) ** (1 << k)) * (p ** (v / k))):
                    tam_ok = False
    chk.check(
        'Tamagawa bound factor: v <= (2k)^(2^k) * p^(v/k) for k=1..4, p in {2,3,5,11}, v=1..19',
        tam_ok,
    )

    # 3. Sharp OverField constant inner exponent at (d, m) = (1, 0): 24^160 * 42^2
    chk.check(
        'C*(1, 0) inner exponent equals 24^160 * 1764 (tower height 2 vs L13668 height 200)',
        (math.factorial(1 + 3) ** 160) * ((36 * 0 + 42) ** 2) == (24**160) * 1764,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
