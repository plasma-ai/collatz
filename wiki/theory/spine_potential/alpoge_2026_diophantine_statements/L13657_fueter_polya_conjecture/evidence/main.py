#!/usr/bin/env python3
"""Structural and small-instance checks for L13657 (FueterPolyaConjecture.lean)."""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def cantor_1(x: int, y: int) -> int:
    """Evaluate Cantor pairing polynomial ((x + y)^2 + 3x + y) / 2."""
    num = (x + y) ** 2 + 3 * x + y
    if num % 2 != 0:
        raise ValueError(f'non-integer Cantor value at ({x}, {y})')
    return num // 2


def cantor_2(x: int, y: int) -> int:
    """Evaluate swapped Cantor pairing polynomial ((x + y)^2 + x + 3y) / 2."""
    num = (x + y) ** 2 + x + 3 * y
    if num % 2 != 0:
        raise ValueError(f'non-integer Cantor value at ({x}, {y})')
    return num // 2


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13657 and return process exit code."""
    parser = evidence_parser(
        'Check L13657 (FueterPolyaConjecture.lean) Cantor polynomials and helpers.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Cantor pairing polynomials biject {(x, y) : x + y <= 20} onto {0..230}.
    tri = [(x, y) for s in range(21) for x in range(s + 1) for y in (s - x,)]
    expected_range = set(range(21 * 22 // 2))
    img1 = {cantor_1(x, y) for x, y in tri}
    img2 = {cantor_2(x, y) for x, y in tri}
    cantor_ok = (
        len(tri) == 231
        and img1 == expected_range
        and img2 == expected_range
        and cantor_1(0, 0) == 0
        and cantor_1(0, 1) == 1
        and cantor_1(1, 0) == 2
        and cantor_2(1, 0) == 1
        and cantor_2(0, 1) == 2
    )
    chk.check(
        'Both Cantor pairing polynomials biject {x + y <= 20} onto {0..230}',
        cantor_ok,
    )

    # 2. Early constant-chain helpers and subtraction non-underflow.
    prim_1 = 16 * (1 + 1) ** 3
    norm_1 = 16 * (1 + 2) ** 5
    kappa1_1_1 = 128 * (1 + 2) ** 2 * (1 + 2) ** 5
    block_1 = 32 * (1 + 1) ** 2 * (kappa1_1_1 + norm_1 + prim_1)
    # Check kappa6..kappa10 at N=2, q=3, t=0.
    n_val, q_val, t_val = 2, 3, 0
    k6 = (8 * (q_val + 1) * n_val).bit_length()
    k7 = n_val + (k6 + 1) * n_val + k6
    k8 = k6 + 2 * k7 + 4
    k9 = 16 * n_val * k8 * (t_val + 1)
    k10_exp = (k9 + 3 + k6 + 1) // 2
    chain_ok = (
        prim_1 == 128
        and norm_1 == 3888
        and kappa1_1_1 == 279936
        and block_1 == 128 * (279936 + 3888 + 128)
        and k10_exp >= 2
    )
    chk.check(
        'Early kappa constant-chain values exact and kappa10 exponent >= 2 (no underflow)',
        chain_ok,
    )

    # 3. Small rational grid injectivity of x^5 + 3 y^5; negative controls n = 2 and n = 3.
    rats = sorted({Fraction(p, q) for p in range(-5, 6) for q in range(1, 5)})
    vals_5: set[Fraction] = set()
    inj_5 = True
    for x in rats:
        x5 = x**5
        for y in rats:
            v = x5 + 3 * (y**5)
            if v in vals_5:
                inj_5 = False
                break
            vals_5.add(v)
        if not inj_5:
            break
    n3_collides = (
        (Fraction(-3) ** 3 + 3 * Fraction(2) ** 3)
        == (Fraction(-3, 2) ** 3 + 3 * Fraction(1, 2) ** 3)
        == Fraction(-3)
    )
    even_collides = (Fraction(1) ** 2 + 3 * Fraction(1) ** 2) == (
        Fraction(-1) ** 2 + 3 * Fraction(1) ** 2
    )
    chk.check(
        f'x^5 + 3 y^5 injective on {len(rats)}x{len(rats)} grid; negative controls n=2 and n=3 collide',
        inj_5 and n3_collides and even_collides,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
