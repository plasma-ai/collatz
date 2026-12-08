#!/usr/bin/env python3
"""Structural and Lie-lattice checks for L13675 (ZilberPinkConjecture)."""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

Mat = list[list[Fraction]]


def mat_mul(a: Mat, b: Mat) -> Mat:
    """Multiply two square Fraction matrices."""
    n = len(a)
    return [
        [sum((a[i][k] * b[k][j] for k in range(n)), Fraction(0)) for j in range(n)]
        for i in range(n)
    ]


def mat_trace(a: Mat) -> Fraction:
    """Trace of a square Fraction matrix."""
    return sum((a[i][i] for i in range(len(a))), Fraction(0))


def mat_eye(n: int) -> Mat:
    """Return the n x n identity matrix over Fraction."""
    return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]


def mat_add(a: Mat, b: Mat) -> Mat:
    """Add two n x n Fraction matrices."""
    n = len(a)
    return [[a[i][j] + b[i][j] for j in range(n)] for i in range(n)]


def mat_scale(c: Fraction, a: Mat) -> Mat:
    """Scale an n x n Fraction matrix by c."""
    return [[c * val for val in row] for row in a]


def main(argv: list[str] | None = None) -> int:
    """Run L13675 structural and Lie-lattice checks."""
    parser = evidence_parser(
        'Check L13675: sl_2 Cartan positivity and G_m^d mixed Shimura datum.'
    )
    args = parser.parse_args(argv)
    _ = args.quick

    chk = Checker()

    # 1. PureShimura witness: sl_2 with basis (h, e, f): [h, e]=2e, [h, f]=-2f, [e, f]=h
    ad_h: Mat = [
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(2), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(-2)],
    ]
    ad_e: Mat = [
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(-2), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0)],
    ]
    ad_f: Mat = [
        [Fraction(0), Fraction(-1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(2), Fraction(0), Fraction(0)],
    ]
    basis_ad = [ad_h, ad_e, ad_f]
    # Killing form B_{ij} = tr(ad_i * ad_j)
    killing: Mat = [
        [mat_trace(mat_mul(basis_ad[i], basis_ad[j])) for j in range(3)]
        for i in range(3)
    ]
    # J_0 = (0, 1/2, -1/2) -> ad(J_0) = (1/2) ad_e - (1/2) ad_f
    ad_j = mat_add(mat_scale(Fraction(1, 2), ad_e), mat_scale(Fraction(-1, 2), ad_f))
    ad_j2 = mat_mul(ad_j, ad_j)
    ad_j3 = mat_mul(ad_j2, ad_j)
    neg_ad_j = mat_scale(Fraction(-1), ad_j)
    # Cartan involution theta = I + 2 ad(J)^2; check M = -(B * theta) is symmetric pos-def
    theta = mat_add(mat_eye(3), mat_scale(Fraction(2), ad_j2))
    m_cartan = mat_scale(Fraction(-1), mat_mul(killing, theta))
    # Sylvester criterion for 3x3 symmetric matrix M
    sym_ok = all(m_cartan[i][j] == m_cartan[j][i] for i in range(3) for j in range(3))
    d1 = m_cartan[0][0]
    d2 = m_cartan[0][0] * m_cartan[1][1] - m_cartan[0][1] * m_cartan[1][0]
    d3 = (
        m_cartan[0][0]
        * (m_cartan[1][1] * m_cartan[2][2] - m_cartan[1][2] * m_cartan[2][1])
        - m_cartan[0][1]
        * (m_cartan[1][0] * m_cartan[2][2] - m_cartan[1][2] * m_cartan[2][0])
        + m_cartan[0][2]
        * (m_cartan[1][0] * m_cartan[2][1] - m_cartan[1][1] * m_cartan[2][0])
    )
    chk.check(
        'PureShimura sl_2 witness: ad(J_0)^3 = -ad(J_0) and -(B * (I + 2 ad(J_0)^2)) is positive definite',
        ad_j3 == neg_ad_j and sym_ok and d1 > 0 and d2 > 0 and d3 > 0,
    )

    # 2. MixedShimura G_m^d realization (d = 1, 2, 3): n = d+1, ad(w) = diag(0, 2, ..., 2)
    gm_ok = True
    for d in (1, 2, 3):
        n = d + 1
        ad_w: Mat = [
            [Fraction(2 if (i == j and i >= 1) else 0) for j in range(n)]
            for i in range(n)
        ]
        eye = mat_eye(n)
        poly = mat_mul(
            ad_w,
            mat_mul(
                mat_add(ad_w, mat_scale(Fraction(-1), eye)),
                mat_add(ad_w, mat_scale(Fraction(-2), eye)),
            ),
        )
        zero_mat = [[Fraction(0) for _ in range(n)] for _ in range(n)]
        if poly != zero_mat:
            gm_ok = False
    chk.check(
        'MixedShimura G_m^d realization (d=1,2,3): ad(w)(ad(w)-1)(ad(w)-2) = 0 with g_2 = Q^d',
        gm_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
