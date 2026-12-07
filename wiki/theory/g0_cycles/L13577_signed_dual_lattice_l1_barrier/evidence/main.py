#!/usr/bin/env python3
"""Exact integer and rational checks for L13577 (signed dual-lattice barrier).

Checks:

1. Exhaustive verification over all 6486 nonzero cosets of the K = 10 word
   w = (1, 1, 2, 1, 2, 2, 1, 2, 2, 2) (Delta = q(w) = 6487) that
   min_{1 <= t < 6487} ||h_sig(t)||_1 = 6867/6487 > 1, plus exact
   verification that L^T h_sig(t*) in Z^10 and exact Gauss-Jordan inversion
   of L^T on a minimizing coset.
2. Exact kernel, primitivity, oddness, and Gram-determinant covolume checks
   for L_0 subset H_X on sample words (both coprime and non-coprime
   gcd(Delta, r_0)).

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def smod(a: int, m: int) -> int:
    """Return the unique residue of a mod m in [-(m-1)//2, m//2] for odd m."""
    rem = a % m
    return rem - m if 2 * rem > m else rem


def exact_det_int(matrix: list[list[int]]) -> int:
    """Return the exact determinant of a square integer matrix via Fraction elimination."""
    n = len(matrix)
    a = [[Fraction(entry) for entry in row] for row in matrix]
    det = Fraction(1)
    for col in range(n):
        pivot = None
        for row in range(col, n):
            if a[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            det = -det
        piv = a[col][col]
        det *= piv
        for row in range(col + 1, n):
            factor = a[row][col] / piv
            if factor != 0:
                for k in range(col, n):
                    a[row][k] -= factor * a[col][k]
    if det.denominator != 1:
        msg = f'non-integer determinant: {det}'
        raise ValueError(msg)
    return det.numerator


def solve_linear_exact(
    matrix: list[list[Fraction]], rhs: list[Fraction]
) -> list[Fraction]:
    """Solve matrix * x = rhs exactly via Gauss-Jordan elimination."""
    n = len(rhs)
    aug = [[*matrix[i], rhs[i]] for i in range(n)]
    for col in range(n):
        pivot = next(r for r in range(col, n) if aug[r][col] != 0)
        if pivot != col:
            aug[col], aug[pivot] = aug[pivot], aug[col]
        piv = aug[col][col]
        aug[col] = [val / piv for val in aug[col]]
        for row in range(n):
            if row != col and aug[row][col] != 0:
                factor = aug[row][col]
                aug[row] = [aug[row][k] - factor * aug[col][k] for k in range(n + 1)]
    return [aug[i][n] for i in range(n)]


def build_lt(word: tuple[int, ...]) -> list[list[int]]:
    """Return L^T where (L^T lambda)_j = 2^{e_{j-1}} lambda_{j-1} - 3 lambda_j."""
    k = len(word)
    lt = [[0] * k for _ in range(k)]
    for j in range(k):
        lt[j][(j - 1) % k] = 1 << word[(j - 1) % k]
        lt[j][j] = -3
    return lt


def check_k10_barrier(checker: Checker) -> None:
    """Exhaustively check all 6486 nonzero cosets of the K = 10 word."""
    w = (1, 1, 2, 1, 2, 2, 1, 2, 2, 2)
    k = len(w)
    a_sum = sum(w)
    delta = (1 << a_sum) - 3**k
    checker.check(
        'K = 10 word has A = 16 and Delta = 6487', a_sum == 16 and delta == 6487
    )

    e_pref = [0]
    for e in w[:-1]:
        e_pref.append(e_pref[-1] + e)
    r0 = sum((3 ** (k - 1 - d)) << e_pref[d] for d in range(k))
    checker.check(
        'gcd(Delta, r_0) = 1 so q(w) = 6487', r0 == 123073 and math.gcd(delta, r0) == 1
    )

    inv3 = pow(3, -1, delta)
    v = [(pow(2, e_pref[i], delta) * pow(inv3, i, delta)) % delta for i in range(k)]

    min_l1_num = 10**18
    min_t = 0
    for t in range(1, delta):
        l1_num = sum(abs(smod(t * vi, delta)) for vi in v)
        if l1_num < min_l1_num:
            min_l1_num = l1_num
            min_t = t

    checker.check(
        'min_{1 <= t < 6487} ||h_sig(t)||_1 = 6867/6487 > 1',
        min_l1_num == 6867 and min_l1_num > delta,
    )

    # Verify exact L^T h_sig(min_t) in Z^10 and invert L^T via Gauss-Jordan
    h_min = [Fraction(smod(min_t * vi, delta), delta) for vi in v]
    lt = build_lt(w)
    lt_frac = [[Fraction(entry) for entry in row] for row in lt]
    m_vec = [
        sum((lt_frac[i][j] * h_min[j] for j in range(k)), Fraction(0)) for i in range(k)
    ]
    checker.check(
        'minimizing coset representative satisfies L^T h_sig(t*) in Z^10',
        all(entry.denominator == 1 for entry in m_vec),
    )
    recovered = solve_linear_exact(lt_frac, m_vec)
    checker.check(
        'exact Gauss-Jordan inversion recovers L^(-T) m = h_sig(t*)',
        recovered == h_min,
    )
    checker.check(
        'det(L^T) = (-1)^(K-1) Delta = -6487',
        exact_det_int(lt) == ((-1) ** (k - 1)) * delta,
    )


def check_kernel_identities(checker: Checker) -> None:
    """Verify primitivity, oddness, kernel, and Gram covolume identities for clause (2)."""
    words = [
        (1, 2, 2, 2),  # K = 4, Delta = 47, gcd = 1
        (2, 2, 2),  # K = 3, Delta = 37, gcd = 37 (integral)
        (1, 2, 2, 1, 2, 2),  # K = 6, Delta = 295, gcd > 1
        (1, 1, 2, 1, 2, 2, 1, 2, 2, 2),  # K = 10, Delta = 6487, gcd = 1
    ]

    all_ok = True
    saw_noncoprime = False
    for w in words:
        k = len(w)
        a_sum = sum(w)
        delta = (1 << a_sum) - 3**k
        e_ext = [0]
        for e in w + w:
            e_ext.append(e_ext[-1] + e)
        r = [
            sum((3 ** (k - 1 - d)) << (e_ext[i + d] - e_ext[i]) for d in range(k))
            for i in range(k)
        ]
        g = math.gcd(delta, r[0])
        if g > 1:
            saw_noncoprime = True
        qw = delta // g
        x_int = [ri // g for ri in r]
        if any(ri % g != 0 for ri in r):
            all_ok = False
        if math.gcd(*x_int) != 1 or any((xi & 1) == 0 for xi in x_int):
            all_ok = False
        for i in range(k):
            if (1 << w[i]) * x_int[(i + 1) % k] - 3 * x_int[i] != qw:
                all_ok = False

        # Build the K - 1 cycle-difference generators of L_0
        rows_l = []
        for i in range(k):
            row = [0] * k
            row[i] = -3
            row[(i + 1) % k] = 1 << w[i]
            rows_l.append(row)
        basis_l0 = [
            [rows_l[i][j] - rows_l[0][j] for j in range(k)] for i in range(1, k)
        ]

        # Check v^(i) . X = 0
        for vec in basis_l0:
            if sum(vec[j] * x_int[j] for j in range(k)) != 0:
                all_ok = False

        # Gram determinant of basis_l0 must equal (Delta * ||x||_2)^2 = (g * ||X||_2)^2
        gram = [
            [
                sum(basis_l0[a][j] * basis_l0[b][j] for j in range(k))
                for b in range(k - 1)
            ]
            for a in range(k - 1)
        ]
        det_gram = exact_det_int(gram)
        norm_sq_x = sum(xi * xi for xi in x_int)
        if det_gram != (g * g) * norm_sq_x:
            all_ok = False

    checker.check(
        'primitivity, oddness, orthogonality, and det(L_0) = Delta ||x||_2 hold across coprime and non-coprime words',
        all_ok and saw_noncoprime,
    )


def main() -> int:
    """Run every check and return the Checker exit status."""
    evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    check_k10_barrier(checker)
    check_kernel_identities(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
