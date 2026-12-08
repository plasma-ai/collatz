#!/usr/bin/env python3
"""Structural and instance checks for L13656 (FourTermEquation)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def proj_mul_height_q(vec: tuple[Fraction, ...]) -> int:
    """Compute exact multiplicative projective height H_Q(vec) for nonzero vec in Q^m."""
    lcm_den = 1
    for q in vec:
        lcm_den = math.lcm(lcm_den, q.denominator)
    ints = [int(q * lcm_den) for q in vec]
    g = 0
    for val in ints:
        g = math.gcd(g, abs(val))
    prim = [val // g for val in ints]
    return max(abs(val) for val in prim)


def ack(m: int, n: int) -> int:
    """Compute small values of the Ackermann-Peter function."""
    if m == 0:
        return n + 1
    if m == 1:
        return n + 2
    if m == 2:
        return 2 * n + 3
    if m == 3:
        return (1 << (n + 3)) - 3
    raise ValueError('only m <= 3 supported in finite check')


def main(argv: list[str] | None = None) -> int:
    """Run L13656 structural and instance checks."""
    parser = evidence_parser(
        'Check L13656: H(c^(-1)) vs H(c), small ack values, and N=7 instances.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. Essential c^(-1) asymmetry: c = (2^7, 3^7, 5^7, 1)
    c_vec = (Fraction(2**7), Fraction(3**7), Fraction(5**7), Fraction(1))
    c_inv = tuple(Fraction(1) / q for q in c_vec)
    h_c = proj_mul_height_q(c_vec)
    h_cinv = proj_mul_height_q(c_inv)
    chk.check(
        'Pointwise inverse height asymmetry: H(c) = 5^7 < 30^7 = H(c^(-1))',
        h_c == 5**7 and h_cinv == 30**7 and h_c < h_cinv,
    )

    # 2. Small Ackermann checks
    chk.check(
        'Ackermann base values: ack(0,5)=6, ack(1,5)=7, ack(2,5)=13, ack(3,4)=125',
        ack(0, 5) == 6 and ack(1, 5) == 7 and ack(2, 5) == 13 and ack(3, 4) == 125,
    )

    # 3. Non-vacuous N = 7 weighted instance off trivial lines:
    # x = (2, 1, 1, 0), x^7 = (128, 1, 1, 0), c = (1, -60, -68, 1) -> sum c_i x_i^7 = 0
    # and no pair sums to 0 (terms are 128, -60, -68, 0).
    x_vec = (2, 1, 1, 0)
    coeffs = (1, -60, -68, 1)
    terms = [coeffs[i] * (x_vec[i] ** 7) for i in range(4)]
    off_lines = all(terms[i] + terms[j] != 0 for i in range(4) for j in range(i + 1, 4))
    chk.check(
        'Non-vacuous N=7 4-term instance (including x_3=0 3-term boundary) off trivial lines',
        all(c != 0 for c in coeffs) and sum(terms) == 0 and off_lines,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
