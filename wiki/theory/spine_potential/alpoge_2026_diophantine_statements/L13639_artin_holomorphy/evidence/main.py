#!/usr/bin/env python3
"""Structural and small-instance checks for L13639 (ArtinHolomorphy.lean)."""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

Mat2 = tuple[tuple[int, int], tuple[int, int]]


def mat_mul(a: Mat2, b: Mat2) -> Mat2:
    """Multiply two 2x2 integer matrices."""
    return (
        (
            a[0][0] * b[0][0] + a[0][1] * b[1][0],
            a[0][0] * b[0][1] + a[0][1] * b[1][1],
        ),
        (
            a[1][0] * b[0][0] + a[1][1] * b[1][0],
            a[1][0] * b[0][1] + a[1][1] * b[1][1],
        ),
    )


def euler_poly_coeffs(m: Mat2) -> tuple[int, int, int]:
    """Return coefficients (c0, c1, c2) of det(I - z M) = c0 + c1 z + c2 z^2."""
    tr = m[0][0] + m[1][1]
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return (1, -tr, det)


def eval_poly(coeffs: tuple[int, ...], z: Fraction) -> Fraction:
    """Evaluate a polynomial c0 + c1 z + ... at z."""
    total = Fraction(0)
    power = Fraction(1)
    for c in coeffs:
        total += c * power
        power *= z
    return total


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13639 and return process exit code."""
    parser = evidence_parser('Check L13639 (ArtinHolomorphy.lean) small instances.')
    parser.parse_args(argv)

    chk = Checker()

    # Standard 2D irreducible representation of S_3 over Z:
    # r = 3-cycle, s = transposition.
    ident: Mat2 = ((1, 0), (0, 1))
    r: Mat2 = ((0, -1), (1, -1))
    r2 = mat_mul(r, r)
    s: Mat2 = ((0, 1), (1, 0))
    sr = mat_mul(s, r)
    sr2 = mat_mul(s, r2)

    group_ok = (
        mat_mul(r2, r) == ident
        and mat_mul(s, s) == ident
        and mat_mul(s, r) == mat_mul(r2, s)
        and len({ident, r, r2, s, sr, sr2}) == 6
    )
    chk.check('S_3 2D irreducible representation group relations (order 6)', group_ok)

    # Exact Euler factors det(I - z rho(g)) across conjugacy classes.
    p_id = euler_poly_coeffs(ident)
    p_s = euler_poly_coeffs(s)
    p_r = euler_poly_coeffs(r)
    factors_ok = (
        p_id == (1, -2, 1)
        and p_s == (1, 0, -1)
        and euler_poly_coeffs(sr) == p_s
        and euler_poly_coeffs(sr2) == p_s
        and p_r == (1, 1, 1)
        and euler_poly_coeffs(r2) == p_r
    )
    chk.check(
        'Conjugacy-class Euler factors: (1-z)^2, 1-z^2, 1+z+z^2',
        factors_ok,
    )

    # Local Artin factorization: zeta_L = zeta_Q * L(sign) * L(rho)^2 at unramified primes.
    # Regular factor: (1 - z^ord)^(6 / ord).
    z_test = Fraction(1, 5)
    reg_id = (1 - z_test) ** 6
    reg_s = (1 - z_test**2) ** 3
    reg_r = (1 - z_test**3) ** 2
    artin_ok = (
        (1 - z_test) * (1 - z_test) * eval_poly(p_id, z_test) ** 2 == reg_id
        and (1 - z_test) * (1 + z_test) * eval_poly(p_s, z_test) ** 2 == reg_s
        and (1 - z_test) * (1 - z_test) * eval_poly(p_r, z_test) ** 2 == reg_r
    )
    chk.check(
        'Regular-representation Euler factor decomposition zeta_L = zeta_Q L(eps) L(rho)^2',
        artin_ok,
    )

    # Inertia-invariant subspaces:
    # For I_Q = <s_trans> (order 2), fixed subspace is span{(1, 1)} (dim 1).
    # For I_Q = <r> (order 3), fixed subspace is {0} (dim 0, Euler factor 1).
    fixed_s = [
        (x, y)
        for x in range(-2, 3)
        for y in range(-2, 3)
        if s[0][0] * x + s[0][1] * y == x and s[1][0] * x + s[1][1] * y == y
    ]
    fixed_r = [
        (x, y)
        for x in range(-2, 3)
        for y in range(-2, 3)
        if r[0][0] * x + r[0][1] * y == x and r[1][0] * x + r[1][1] * y == y
    ]
    inertia_ok = (
        all(x == y for x, y in fixed_s) and len(fixed_s) == 5 and fixed_r == [(0, 0)]
    )
    chk.check(
        'Inertia-invariant subspaces: dim V^(C_2) = 1, dim V^(C_3) = 0',
        inertia_ok,
    )

    # Nonvanishing at |z| = N(v)^(-Re(s)) <= 1/2 (Re(s) > 1, N(v) >= 2).
    nonvan_ok = all(
        eval_poly(p, Fraction(1, nv)) > 0
        for p in (p_id, p_s, p_r)
        for nv in (2, 3, 5, 7)
    )
    chk.check('Euler factors strictly positive at real z = 1/N(v) <= 1/2', nonvan_ok)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
