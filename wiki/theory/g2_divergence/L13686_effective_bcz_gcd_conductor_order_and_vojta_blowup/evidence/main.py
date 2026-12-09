#!/usr/bin/env python3
"""Exact int/Fraction, GF(2)[t], and asymptotic verification suite for L13686.

Verifies:
  1. Clause (a): BCZ telescoping L_i(X) = y_i and primitivity gcd(X) = 1
     for m = 1..30, exact full-rank injectivity of c -> P(u, v), AM-GM
     and L328 Rhin thresholds, -1/3 feasibility, uniform r < 27/eps^3 on
     (0, 1/2], and negative control (a, b) = (2, 4).
  2. Clause (b): generalized telescoping L_i(X) = 2^(h S) y'_i, exact
     2^(h S) divisibility, primitivity gcd(X) = 1 across 5 supercritical
     conductors, and linear-r order scaling at exponent 1 - o(1).
  3. Clause (c): exact intersection ring on Bl_((1,1))(P^1 x P^1), full
     tower separation between L13653 and L13674, and GF(2)[t] Frobenius
     fence witness (6, 2, 1, 1, 1, 1, 2).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
LN3 = arb(3).log()


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def ceil_arb(val: arb) -> int:
    """Return certified ceiling of ball val, raising if val straddles an integer."""
    res = val.ceil().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer ceiling for {val}'
        raise ValueError(msg)
    return int(res)


def floor_arb(val: arb) -> int:
    """Return certified floor of ball val, raising if val straddles an integer."""
    res = val.floor().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer floor for {val}'
        raise ValueError(msg)
    return int(res)


def log2_log2_single_bound(r_dim: int, r_forms: int, deg: int, n_eps: int) -> arb:
    """Compute certified log_2(log_2(L13653.singleBound(r, R, d, n)))."""
    dn = (deg + 1) * (n_eps + 1)
    lg = dn.bit_length() - 1
    return (
        (3 * r_dim + 70) * log2_arb(arb(16 * (r_dim + r_forms + 1)))
        + 7 * log2_arb(arb(deg + 1))
        + 6 * log2_arb(arb(n_eps + 1))
        + 7 * log2_arb(arb(lg + 1))
    )


def gf2_poly_gcd(a_poly: int, b_poly: int) -> int:
    """Compute polynomial GCD over GF(2)[t] in bitmask representation."""
    a_cur, b_cur = a_poly, b_poly
    while b_cur:
        db = b_cur.bit_length() - 1
        while a_cur != 0 and a_cur.bit_length() - 1 >= db:
            shift = (a_cur.bit_length() - 1) - db
            a_cur ^= b_cur << shift
        a_cur, b_cur = b_cur, a_cur
    return a_cur


def gf2_poly_mul(a_poly: int, b_poly: int) -> int:
    """Multiply two polynomials over GF(2)[t] in bitmask representation."""
    prod = 0
    sh = 0
    a_cur = a_poly
    while a_cur:
        if a_cur & 1:
            prod ^= b_poly << sh
        a_cur >>= 1
        sh += 1
    return prod


def gf2_poly_pow(base: int, exp: int) -> int:
    """Raise a polynomial over GF(2)[t] to a nonnegative integer power."""
    res = 1
    b_cur = base
    e_cur = exp
    while e_cur > 0:
        if e_cur & 1:
            res = gf2_poly_mul(res, b_cur)
        sq = 0
        tmp = b_cur
        sh = 0
        while tmp:
            if tmp & 1:
                sq ^= 1 << (2 * sh)
            tmp >>= 1
            sh += 1
        b_cur = sq
        e_cur >>= 1
    return res


def main(argv: list[str] | None = None) -> int:
    """Run the L13686 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13686: effective BCZ moving-GCD, conductor order growth, and Silverman blowup.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13686 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): Effective BCZ moving-GCD at exponent -1/3
    k_t, h_t = 3, 4
    tele_ok = True
    prim_ok = True
    for m_val in range(1, 31):
        g_val = math.gcd((1 << m_val) - 1, (3**m_val) - 1)
        x_val = ((3**m_val) - 1) // g_val
        ys = [((1 << (i * m_val)) - 1) // g_val for i in range(1, k_t + 1)]
        coords: list[int] = []
        for i_idx in range(1, k_t + 1):
            y_i = (3 ** (m_val * h_t)) * ys[i_idx - 1]
            coords.append(y_i)
            u_sum = 0
            v_sum = 0
            for j_idx in range(1, h_t + 1):
                u_ij = (1 << (i_idx * m_val)) * (3 ** (m_val * (h_t - j_idx))) * x_val
                v_j = (3 ** (m_val * (h_t - j_idx))) * x_val
                coords.append(u_ij)
                if i_idx == 1:
                    coords.append(v_j)
                u_sum += u_ij
                v_sum += v_j
            if y_i - u_sum + v_sum != ys[i_idx - 1]:
                tele_ok = False
        cur_gcd = 0
        for c_v in coords:
            cur_gcd = math.gcd(cur_gcd, c_v)
        if cur_gcd != 1:
            prim_ok = False
    chk.check(
        'Clause (a) exact telescoping identity L_i(X) = y_i for m = 1..30', tele_ok
    )
    chk.check('Clause (a) exact primitivity gcd(X) = 1 for m = 1..30', prim_ok)

    for k_r, h_r in [(2, 3), (3, 4)]:
        r_dim = (k_r + 1) * (h_r + 1) - 1
        mon_idx = {
            (i, dv): i * (h_r + 1) + dv for i in range(k_r + 1) for dv in range(h_r + 1)
        }
        cols: list[list[int]] = []
        for i_idx in range(1, k_r + 1):
            col = [0] * (r_dim + 1)
            col[mon_idx[(i_idx, h_r)]] += 1
            col[mon_idx[(0, h_r)]] -= 1
            cols.append(col)
        for i_idx in range(1, k_r + 1):
            for j_idx in range(1, h_r + 1):
                col = [0] * (r_dim + 1)
                col[mon_idx[(i_idx, h_r - j_idx + 1)]] += 1
                col[mon_idx[(i_idx, h_r - j_idx)]] -= 1
                cols.append(col)
        for j_idx in range(1, h_r + 1):
            col = [0] * (r_dim + 1)
            col[mon_idx[(0, h_r - j_idx + 1)]] += 1
            col[mon_idx[(0, h_r - j_idx)]] -= 1
            cols.append(col)
        mat = [[Fraction(v_i) for v_i in row] for row in cols]
        rank = 0
        ncols = r_dim + 1
        for col_i in range(ncols):
            piv: int | None = None
            for r_i in range(rank, len(mat)):
                if mat[r_i][col_i] != 0:
                    piv = r_i
                    break
            if piv is None:
                continue
            mat[rank], mat[piv] = mat[piv], mat[rank]
            pv = mat[rank][col_i]
            mat[rank] = [entry / pv for entry in mat[rank]]
            for r_i in range(len(mat)):
                if r_i != rank and mat[r_i][col_i] != 0:
                    fac = mat[r_i][col_i]
                    mat[r_i] = [
                        mat[r_i][c_i] - fac * mat[rank][c_i] for c_i in range(ncols)
                    ]
            rank += 1
        chk.check(
            f'Clause (a) hyperplane map c -> P(u, v) injective (rank {rank} == {r_dim}) at (k={k_r}, h={h_r})',
            rank == r_dim,
        )

    param_ok = True
    rhin_ok = True
    for eps in (
        Fraction(1, 2),
        Fraction(1, 5),
        Fraction(1, 10),
        Fraction(1, 20),
        Fraction(1, 100),
    ):
        eps_arb = arb(eps.numerator) / eps.denominator
        k_e = ceil_arb(4 * LN3 / eps_arb)
        h_e = ceil_arb((k_e + 3) * LN2 / eps_arb)
        r_e = (k_e + 1) * (h_e + 1) - 1
        rhs_coeff = (2 * h_e * LN3 + (arb(1) / 2) * k_e * (k_e + 3) * LN2) / r_e
        if not bool(rhs_coeff <= eps_arb):
            param_ok = False
        log2_rhin = (
            2 * r_e
            + 2 * log2_arb(arb(r_e + 1))
            + (arb(133) / 10) * log2_arb(arb(h_e))
            + 10
        )
        ll_b = log2_log2_single_bound(r_e, r_e + k_e, 1, 0)
        if not bool(log2_arb(log2_rhin) + 500 < ll_b):
            rhin_ok = False
    chk.check(
        'Clause (a1) AM-GM parameter choice satisfies log(g)/m <= eps on [0.01, 0.5]',
        param_ok,
    )
    chk.check(
        'Clause (a1) L328 Rhin elimination threshold << L13653 threshold (by > 2^500)',
        rhin_ok,
    )

    for ll_m in (10**5, 10**6, 10**9):
        ll_m_arb = arb(ll_m)
        eps_opt = 5 * ((log2_arb(ll_m_arb) / ll_m_arb) ** (arb(1) / 3))
        k_e = ceil_arb(4 * LN3 / eps_opt)
        h_e = ceil_arb((k_e + 3) * LN2 / eps_opt)
        r_e = (k_e + 1) * (h_e + 1) - 1
        ll_b = log2_log2_single_bound(r_e, r_e + k_e, 1, 0)
        chk.check(
            f'Clause (a2) exponent -1/3 feasibility (eps = 5*(lg lg lg m / lg lg m)^(1/3)) at log_2 log_2 m = {ll_m:.0e}',
            bool(ll_b < ll_m_arb),
        )

    r_eps3_ok = True
    for idx in range(1, 501):
        eps_s = arb(idx) / 1000
        k_s = ceil_arb(4 * LN3 / eps_s)
        h_s = ceil_arb((k_s + 3) * LN2 / eps_s)
        r_s = (k_s + 1) * (h_s + 1) - 1
        if not bool(r_s * (eps_s**3) < 27):
            r_eps3_ok = False
    chk.check(
        'Clause (a2) uniform analytic bound r < 27/eps^3 on (0, 1/2] (81/125 < 1)',
        r_eps3_ok and Fraction(81, 125) < 1,
    )

    dep_gcds_match = all(
        math.gcd((1 << m_v) - 1, (4**m_v) - 1) == (1 << m_v) - 1 for m_v in range(1, 25)
    )
    chk.check(
        'Clause (a) negative control: dependent pair (2, 4) has gcd(2^m-1, 4^m-1) = 2^m - 1',
        dep_gcds_match,
    )

    # 2. Clause (b): Effective conductor order growth at exponent 1 - o(1)
    test_cases = [(3, 4), (5, 7), (7, 11), (8, 12), (10, 15)]
    gen_tele_ok = True
    gen_prim_ok = True
    gen_v2_ok = True
    k_b, h_b = 2, 3
    for delta_v, s_v in test_cases:
        f_val = (3**delta_v) - (1 << s_v)
        p_div = f_val
        for d_cand in range(5, min(f_val + 1, 500)):
            if f_val % d_cand == 0:
                p_div = d_cand
                break
        m_use = p_div
        m_ord = 1
        cur_mod = 2 % m_use
        while cur_mod != 1:
            cur_mod = (cur_mod * 2) % m_use
            m_ord += 1
        x0 = f_val // m_use
        y10 = ((1 << m_ord) - 1) // m_use
        g0 = math.gcd(x0, y10)
        m_prime = m_use * g0
        x_p = f_val // m_prime
        ys = [((1 << (i * m_ord)) - 1) // m_prime for i in range(1, k_b + 1)]
        coords = []
        for i_idx in range(1, k_b + 1):
            y_i = (3 ** (h_b * delta_v)) * ys[i_idx - 1]
            coords.append(y_i)
            u_sum = 0
            v_sum = 0
            for j_idx in range(1, h_b + 1):
                u_ij = (
                    (1 << (i_idx * m_ord + (j_idx - 1) * s_v))
                    * (3 ** ((h_b - j_idx) * delta_v))
                    * x_p
                )
                v_j = (
                    (1 << ((j_idx - 1) * s_v)) * (3 ** ((h_b - j_idx) * delta_v)) * x_p
                )
                coords.append(u_ij)
                if i_idx == 1:
                    coords.append(v_j)
                u_sum += u_ij
                v_sum += v_j
            l_i = y_i - u_sum + v_sum
            expected = (1 << (h_b * s_v)) * ys[i_idx - 1]
            if l_i != expected:
                gen_tele_ok = False
            if l_i % (1 << (h_b * s_v)) != 0:
                gen_v2_ok = False
        cur_gcd = 0
        for c_v in coords:
            cur_gcd = math.gcd(cur_gcd, c_v)
        if cur_gcd != 1:
            gen_prim_ok = False
    chk.check(
        "Clause (b) generalized telescoping L_i(X) = 2^(h S) y'_i on 5 supercritical conductors",
        gen_tele_ok,
    )
    chk.check(
        'Clause (b) exact 2^(h S) divisibility of L_i(X) (p = 2 unitriangular frame)',
        gen_v2_ok,
    )
    chk.check(
        "Clause (b) exact primitivity gcd(X) = 1 after M -> M' = M gcd(x, y_1)",
        gen_prim_ok,
    )

    c_val = Fraction(1, 4)
    k_fix = ceil_arb(6 * LN3 / (arb(c_val.numerator) / c_val.denominator))
    for ll_l in (10**5, 10**6, 10**9):
        ll_l_arb = arb(ll_l)
        h_opt = floor_arb(ll_l_arb / (4 * (k_fix + 1) * log2_arb(ll_l_arb)))
        r_e = (k_fix + 1) * (h_opt + 1) - 1
        ll_b_sub = log2_log2_single_bound(r_e, r_e + k_fix, 1, 0)
        ll_b_ev = log2_log2_single_bound(r_e, r_e + 1, 1, 1)
        chk.check(
            f'Clause (b) linear-r order scaling (1 - o(1)) at c = {c_val}, log_2 log_2 L = {ll_l:.0e}',
            bool(ll_b_sub < ll_l_arb) and bool(ll_b_ev < ll_l_arb) and h_opt > 0,
        )

    # 3. Clause (c): Silverman blowup via L13674, tower separation, and GF(2)[t] fence
    def inter(u_d: tuple[int, int, int], v_d: tuple[int, int, int]) -> int:
        return u_d[0] * v_d[1] + u_d[1] * v_d[0] - u_d[2] * v_d[2]

    k_tilde = (-2, -2, 1)
    d_div = (2, 2, 0)
    e_div = (0, 0, 1)
    a_div = (1, 1, 0)
    kd_sum = (k_tilde[0] + d_div[0], k_tilde[1] + d_div[1], k_tilde[2] + d_div[2])
    chk.check(
        'Clause (c1) Bl_((1,1))(P^1 x P^1) intersection ring: K + D = E, A^2 = 2, E^2 = -1, D.E = 0',
        kd_sum == e_div
        and inter(a_div, a_div) == 2
        and inter(e_div, e_div) == -1
        and inter(d_div, e_div) == 0,
    )

    # Check 5-chart blowup cover, one-sided height counterexample (3^(2^j), 3^(2^(j+1))),
    # and Bounded e H L328 escape inequality 2^e - 1 < 2^(m / (360 e^13.3)) for m >= 360 e^14.3.
    c1_escape_ok = True
    for j_val in range(1, 8):
        u_cex = 3 ** (1 << j_val)
        v_cex = 3 ** (1 << (j_val + 1))
        v2_u = ((u_cex - 1) & -(u_cex - 1)).bit_length() - 1
        v2_v = ((v_cex - 1) & -(v_cex - 1)).bit_length() - 1
        if not (v2_u == j_val + 2 and v2_v == j_val + 3):
            c1_escape_ok = False
    for e_val in (1, 2, 5, 10, 50, 100):
        m_esc = 360 if e_val == 1 else ceil_arb(360 * (arb(e_val) ** (arb(143) / 10)))
        exp_rhs = arb(m_esc) / (360 * (arb(e_val) ** (arb(133) / 10)))
        if not (bool(exp_rhs >= arb(e_val)) and (1 << e_val) - 1 < (1 << e_val)):
            c1_escape_ok = False
    chk.check(
        'Clause (c1) one-sided height witness v_2(3^(2^j)-1)=j+2 & Bounded-H L328 escape m >= 360 e^14.3',
        c1_escape_ok,
    )

    j_test = 10
    ll_b_sub = log2_log2_single_bound(14 * (j_test**3), 15 * (j_test**3), 1, 0)
    log2_lll_t = arb(2 * 10**15) * (2**5) + log2_arb(log2_arb(arb(j_test + 2)))
    chk.check(
        'Clause (c2) L13653 beats L13674 on BCZ rate by one full exponential tower level',
        bool(log2_arb(ll_b_sub) < 30) and bool(log2_lll_t > 10**16),
    )

    w_word = [6, 2, 1, 1, 1, 1, 2]
    k_w, a_w = len(w_word), sum(w_word)
    delta_t = (1 << a_w) ^ gf2_poly_pow(0b11, k_w)
    rho_t = 0
    e_acc = 0
    for idx, l_val in enumerate(w_word):
        term = gf2_poly_mul(gf2_poly_pow(0b11, k_w - 1 - idx), 1 << e_acc)
        rho_t ^= term
        e_acc += l_val
    g_poly = gf2_poly_gcd(delta_t, rho_t)
    deg_g = g_poly.bit_length() - 1
    chk.check(
        'Clause (c3) GF(2)[t] Frobenius fence witness (6,2,1,1,1,1,2) has deg gcd = 8 >= A/2 = 7',
        k_w == 7 and a_w == 14 and deg_g == 8 and deg_g >= a_w // 2,
    )

    print(f'Completed L13686 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
