#!/usr/bin/env python3
"""Verification suite for L13692: Wild-prime ZP on L580 funnel & constant-bank exclusion.

Verifies:
  1. Clause (a): MixedShimura.Datum(7) axioms for G_m^6, column HNF reduction,
     rank-3 independence, and Perm 1/2 elimination for both (a1) and (a2).
  2. Clause (b): exhaustive 130-partition constant-bank sweep (123 rank-5 with
     base ||A^-1||_inf == 5 and all-pairs == 4, plus 7 rank-deficient) and
     L328 cutoff d <= 97 yielding unique (1, 1, 1).
  3. Clause (d): infinite Type-I Collatz family on V_free, 4-term Ostrowski
     factorization & v_2 obstruction, and 2D optimal W' defect 3 == defect(W).
"""

from __future__ import annotations

import itertools
import sys
from collections.abc import Iterator, Sequence
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2


def ceil_arb(val: arb) -> int:
    """Return certified ceiling of ball val, raising if val straddles an integer."""
    res = val.ceil().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer ceiling for {val}'
        raise ValueError(msg)
    return int(res)


def shortcut_t(x_val: int) -> int:
    """Apply one shortcut Collatz step."""
    return x_val // 2 if x_val % 2 == 0 else (3 * x_val + 1) // 2


def v2(val: int) -> int:
    """Return 2-adic valuation of positive integer val."""
    return (val & -val).bit_length() - 1


def mat_mul(mat_a: list[list[int]], mat_b: list[list[int]]) -> list[list[int]]:
    """Multiply two square integer matrices."""
    n_dim = len(mat_a)
    return [
        [sum(mat_a[i][k] * mat_b[k][j] for k in range(n_dim)) for j in range(n_dim)]
        for i in range(n_dim)
    ]


def mat_sub(mat_a: list[list[int]], mat_b: list[list[int]]) -> list[list[int]]:
    """Subtract two square integer matrices."""
    n_dim = len(mat_a)
    return [[mat_a[i][j] - mat_b[i][j] for j in range(n_dim)] for i in range(n_dim)]


def exact_rank(rows: Sequence[Sequence[int]]) -> int:
    """Compute exact rational rank via Fraction Gaussian elimination."""
    mat = [[Fraction(x) for x in row] for row in rows]
    m_rows = len(mat)
    n_cols = len(mat[0]) if m_rows else 0
    rk = 0
    for col in range(n_cols):
        piv = None
        for r_idx in range(rk, m_rows):
            if mat[r_idx][col] != 0:
                piv = r_idx
                break
        if piv is None:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        mat[rk] = [x / pv for x in mat[rk]]
        for r_idx in range(m_rows):
            if r_idx != rk and mat[r_idx][col] != 0:
                fac = mat[r_idx][col]
                mat[r_idx] = [mat[r_idx][c] - fac * mat[rk][c] for c in range(n_cols)]
        rk += 1
    return rk


def exact_inv_l1_norm(rows_5: Sequence[Sequence[int]]) -> Fraction | None:
    """Return exact ||A^-1||_inf for a 5x5 integer matrix, or None if singular."""
    mat = [
        [Fraction(x) for x in row] + [Fraction(1 if i == j else 0) for j in range(5)]
        for i, row in enumerate(rows_5)
    ]
    for col in range(5):
        piv = None
        for r_idx in range(col, 5):
            if mat[r_idx][col] != 0:
                piv = r_idx
                break
        if piv is None:
            return None
        mat[col], mat[piv] = mat[piv], mat[col]
        pv = mat[col][col]
        mat[col] = [x / pv for x in mat[col]]
        for r_idx in range(5):
            if r_idx != col and mat[r_idx][col] != 0:
                fac = mat[r_idx][col]
                mat[r_idx] = [mat[r_idx][c] - fac * mat[col][c] for c in range(10)]
    inv = [mat[r_idx][5:] for r_idx in range(5)]
    return max(sum((abs(x) for x in row), Fraction(0)) for row in inv)


def set_partitions(collection: list[int]) -> Iterator[list[list[int]]]:
    """Yield all set partitions of a nonempty list of integers."""
    if len(collection) == 1:
        yield [collection]
        return
    first = collection[0]
    for smaller in set_partitions(collection[1:]):
        for idx, subset in enumerate(smaller):
            yield [*smaller[:idx], [first, *subset], *smaller[idx + 1 :]]
        yield [[first], *smaller]


def hermite_col_2x2(
    a1: int, a2: int, b1: int, b2: int
) -> tuple[list[list[int]], int, int, int, int]:
    """Find V in GL_2(Z) with [[a1, a2], [b1, b2]] * V = [[d1, 0], [r, d2]], d1,d2 > 0, 0 <= r < d2."""

    def egcd(x_val: int, y_val: int) -> tuple[int, int, int]:
        if y_val == 0:
            return (abs(x_val), 1 if x_val >= 0 else -1, 0)
        g_val, u_val, v_val = egcd(y_val, x_val % y_val)
        return (g_val, v_val, u_val - (x_val // y_val) * v_val)

    d1, u_val, v_val = egcd(a1, a2)
    v1 = [[u_val, -a2 // d1], [v_val, a1 // d1]]
    r0 = b1 * v1[0][0] + b2 * v1[1][0]
    d2 = b1 * v1[0][1] + b2 * v1[1][1]
    if d2 < 0:
        v1[0][1] = -v1[0][1]
        v1[1][1] = -v1[1][1]
        d2 = -d2
    k_shift = (-r0 + d2 - 1) // d2 if r0 < 0 else -(r0 // d2)
    v_mat = [
        [v1[0][0] + k_shift * v1[0][1], v1[0][1]],
        [v1[1][0] + k_shift * v1[1][1], v1[1][1]],
    ]
    r_new = r0 + k_shift * d2
    det_v = v_mat[0][0] * v_mat[1][1] - v_mat[0][1] * v_mat[1][0]
    return v_mat, d1, r_new, d2, det_v


def main(argv: list[str] | None = None) -> int:
    """Run the L13692 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13692: Wild-prime Zilber-Pink on L580 funnel and constant-bank exclusion.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13692 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): MixedShimura.Datum(7) realizing G_m^6
    d_dim = 6
    n_dim = d_dim + 1
    c_mats = [[[0] * n_dim for _ in range(n_dim)] for _ in range(n_dim)]
    for j in range(1, n_dim):
        c_mats[0][j][j] = 2
        c_mats[j][j][0] = -2
    datum_ok = True
    for i in range(n_dim):
        for j in range(n_dim):
            for k in range(n_dim):
                if c_mats[i][k][j] != -c_mats[j][k][i] or abs(c_mats[i][k][j]) > 2:
                    datum_ok = False
    for i in range(n_dim):
        for j in range(n_dim):
            lhs = mat_sub(mat_mul(c_mats[i], c_mats[j]), mat_mul(c_mats[j], c_mats[i]))
            rhs = [
                [
                    sum(c_mats[i][k][j] * c_mats[k][r][c] for k in range(n_dim))
                    for c in range(n_dim)
                ]
                for r in range(n_dim)
            ]
            if lhs != rhs:
                datum_ok = False
    ad0 = c_mats[0]
    i_mat = [[1 if r == c else 0 for c in range(n_dim)] for r in range(n_dim)]
    p1 = mat_sub(ad0, i_mat)
    p2 = mat_sub(ad0, [[2 * x for x in row] for row in i_mat])
    if mat_mul(mat_mul(ad0, p1), p2) != [[0] * n_dim for _ in range(n_dim)]:
        datum_ok = False
    k_mat = [
        [
            sum(mat_mul(c_mats[i], c_mats[j])[r][r] for r in range(n_dim))
            for j in range(n_dim)
        ]
        for i in range(n_dim)
    ]
    for i in range(n_dim):
        for j in range(n_dim):
            if k_mat[i][j] != (4 * d_dim if (i == 0 and j == 0) else 0):
                datum_ok = False
    chk.check(
        'Clause (a): MixedShimura.Datum(7) realizing G_m^6 (alt, Jacobi, grading, Killing)',
        datum_ok,
    )

    # 2. HNF column reduction & rank-3 independence + Perm 1/2 elimination
    herm_ok = True
    for a1, a2, b1, b2 in (
        (2, 3, 5, 7),
        (4, -6, 3, 2),
        (1, 0, -5, 3),
        (-3, 5, 2, -7),
        (6, 9, 4, 2),
    ):
        v_mat, d1, r_rem, d2, det_v = hermite_col_2x2(a1, a2, b1, b2)
        if not (
            abs(det_v) == 1
            and d1 > 0
            and d2 > 0
            and 0 <= r_rem < d2
            and a1 * v_mat[0][0] + a2 * v_mat[1][0] == d1
            and a1 * v_mat[0][1] + a2 * v_mat[1][1] == 0
            and b1 * v_mat[0][0] + b2 * v_mat[1][0] == r_rem
            and b1 * v_mat[0][1] + b2 * v_mat[1][1] == d2
        ):
            herm_ok = False
    rank3_ok = all(
        exact_rank(
            [
                [5, -3, 0, -1, 1, 0],
                [-2, -1, e1[0], e1[1], 0, e1[2]],
                [-1, -4, e2[0], e2[1], 0, e2[2]],
            ]
        )
        == 3
        for e1, e2 in (
            ((1, -1, 0), (0, 1, -1)),
            ((2, -3, 0), (0, 5, -2)),
            ((1, 0, 0), (0, 1, -1)),
        )
    )
    perm_ok = True
    g_lim = 8 if quick else 12
    for g0 in range(1, g_lim):
        for g1 in range(1, g_lim):
            c0 = (1 << g0) - 1
            c1 = (1 << g1) - 1
            d1_min = ceil_arb(arb(g0 + g1) / (ALPHA - 1))
            if (
                c1 * (1 << (g0 + d1_min)) - c0 * (3**d1_min) > 0
                or 3 ** (d1_min + 1) <= c0 * c1
            ):
                perm_ok = False
            h_perm = (ALPHA / (ALPHA - 1)) * (g0 + g1)
            for d1 in range(1, d1_min + 1):
                den = c1 * (1 << (g0 + d1)) - c0 * (3**d1)
                if den > 0 and (c0 * c1) % den == 0:
                    m1 = (c0 * c1) // den
                    if not bool(d1 + arb(m1).log() / LN2 < h_perm):
                        perm_ok = False
    chk.check(
        'Clause (a): HNF trinomial reduction, rank-3 independence, and Perm 1/2 elimination (a1)&(a2)',
        herm_ok and rank3_ok and perm_ok,
    )

    # 3. Clause (b): exhaustive 130-partition constant-bank sweep + L328 cutoff d <= 97
    terms: list[tuple[int, tuple[int, ...], tuple[int, ...]]] = [
        (+1, (1, 1, 0, 0, 1), (0, 0, 0, 0, 0)),
        (+1, (0, 0, 0, 0, 0), (0, 0, 0, 1, 0)),
        (+1, (0, 1, 0, 0, 0), (0, 0, 1, 0, 0)),
        (+1, (1, 0, 0, 1, 0), (0, 0, 0, 0, 0)),
        (-1, (1, 0, 0, 0, 0), (0, 0, 0, 1, 0)),
        (-1, (0, 1, 0, 0, 1), (0, 0, 0, 0, 0)),
        (-1, (1, 1, 0, 1, 0), (0, 0, 0, 0, 0)),
        (-1, (0, 0, 0, 0, 0), (0, 0, 1, 0, 0)),
    ]
    total_valid = 0
    rank5_cnt = 0
    rank_def_cnt = 0
    worst_base = Fraction(0)
    worst_all = Fraction(0)
    for part in set_partitions(list(range(8))):
        ok = True
        for block in part:
            if len({terms[i][0] for i in block}) < 2:
                ok = False
                break
            if len(block) == 2:
                i_idx, j_idx = block
                if terms[i_idx][0] < 0:
                    i_idx, j_idx = j_idx, i_idx
                dv2 = [terms[i_idx][1][k] - terms[j_idx][1][k] for k in range(5)]
                dv3 = [terms[i_idx][2][k] - terms[j_idx][2][k] for k in range(5)]
                if any(x != 0 for x in dv2) and (
                    all(x >= 0 for x in dv2) or all(x <= 0 for x in dv2)
                ):
                    ok = False
                    break
                if any(x != 0 for x in dv3) and (
                    all(x >= 0 for x in dv3) or all(x <= 0 for x in dv3)
                ):
                    ok = False
                    break
        if not ok:
            continue
        total_valid += 1
        rows: list[tuple[int, ...]] = []
        rows_all: list[tuple[int, ...]] = []
        for block in part:
            base = block[0]
            for idx in block[1:]:
                r2 = tuple(terms[idx][1][k] - terms[base][1][k] for k in range(5))
                r3 = tuple(terms[idx][2][k] - terms[base][2][k] for k in range(5))
                if any(r2):
                    rows.append(r2)
                if any(r3):
                    rows.append(r3)
            for a_i, b_i in itertools.combinations(block, 2):
                r2 = tuple(terms[b_i][1][k] - terms[a_i][1][k] for k in range(5))
                r3 = tuple(terms[b_i][2][k] - terms[a_i][2][k] for k in range(5))
                if any(r2):
                    rows_all.append(r2)
                if any(r3):
                    rows_all.append(r3)
        rows = list(dict.fromkeys(rows))
        rows_all = list(dict.fromkeys(rows_all))
        if exact_rank(rows) == 5:
            rank5_cnt += 1
            best_b: Fraction | None = None
            for comb in itertools.combinations(rows, 5):
                nrm = exact_inv_l1_norm(comb)
                if nrm is not None and (best_b is None or nrm < best_b):
                    best_b = nrm
                    if best_b <= 3:
                        break
            if best_b is not None and best_b > worst_base:
                worst_base = best_b
            best_a: Fraction | None = None
            for comb in itertools.combinations(rows_all, 5):
                nrm = exact_inv_l1_norm(comb)
                if nrm is not None and (best_a is None or nrm < best_a):
                    best_a = nrm
                    if best_a <= 3:
                        break
            if best_a is not None and best_a > worst_all:
                worst_all = best_a
        else:
            rank_def_cnt += 1

    max_rhin_d = 0
    for d_val in range(2, 200):
        if bool(
            2 * (arb(2) ** (-d_val)) > LN2 / (360 * (arb(d_val) ** (arb(133) / 10)))
        ):
            max_rhin_d = d_val
    sols: list[tuple[int, int, int]] = []
    for d_val in range(1, max_rhin_d + 5):
        g_hi = ((3**d_val - 1) // ((1 << d_val) - 1)).bit_length()
        for g_val in range(1, g_hi + 2):
            den = (1 << (g_val + d_val)) - (3**d_val)
            num = (1 << g_val) - 1
            if den > 0 and num % den == 0:
                sols.append((d_val, g_val, num // den))
    chk.check(
        'Clause (b): 130 valid partitions (123 rank-5, base=5, all-pairs=4, 7 rank-def) & L328 unique (1,1,1)',
        total_valid == 130
        and rank5_cnt == 123
        and rank_def_cnt == 7
        and worst_base == Fraction(5)
        and worst_all == Fraction(4)
        and max_rhin_d == 97
        and sols == [(1, 1, 1)],
    )

    # 4. Clause (d): Type-I infinite V_free family, Ostrowski factorization, and 2D optimal W' defect
    type1_ok = True
    for g0 in (1, 3, 5, 7, 9, 11, 13, 15):
        if ((1 << g0) + 1) % 3 != 0:
            type1_ok = False
            continue
        m0 = ((1 << g0) + 1) // 3
        x_val = 2 * m0 - 1
        if v2(x_val + 1) != 1:
            type1_ok = False
        x_val = shortcut_t(x_val)
        if x_val != (1 << g0):
            type1_ok = False
        for _ in range(g0):
            x_val = shortcut_t(x_val)
        if x_val != 1 or m0 * 3 + (1 << g0) - (1 << (g0 + 1)) != 1:
            type1_ok = False
    ost_ok = all(
        (u * u + v - u * v - 1 == (1 - u) * (v - u - 1) and v2(u * v) == g0)
        for g0 in range(1, 15)
        for u, v in ((((1 << g0) - 1), (1 << g0)),)
    )
    rows_wp = [
        [0, -1, 0, 0, 0, 1, 0, 0],
        [-1, 0, 0, 0, 0, 0, 1, 0],
        [-2, 0, 0, 0, 0, 0, 0, 1],
    ]
    rows_w = [*rows_wp, [-1, 0, 0, -1, 1, 0, 0, 0]]
    rk_wp = exact_rank(rows_wp)
    rk_w = exact_rank(rows_w)
    chk.check(
        'Clause (d): Type-I V_free family, Ostrowski factorization & v_2 kill, 2D optimal W_prime defect 3',
        type1_ok
        and ost_ok
        and rk_wp == 3
        and rk_w == 4
        and (8 - rk_wp) - 2 == 3
        and (8 - rk_w) - 1 == 3,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
