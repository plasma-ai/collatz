#!/usr/bin/env python3
"""Exact-arithmetic and 256-bit flint.arb verification for L13627.

Verifies the two-profile 3-adic conservation crossing ceiling at B = 7/4
and the exact s = 2 bound at B_2 = 9/4:
  1. Exhaustive exact integer check that every 1 <= x <= 1024 reaches 1
     under shortcut T with maximum iterate 125252 < 2^17, and exact
     integer check 1538^10000 < 1025^10000 * 2^5855.
  2. 256-bit flint.arb certification of all closed-form constants at
     B = 7/4 (and Remark b_e = 1): 9.65524 < A < 9.65525,
     5.40322 < C < 5.40323, 1/C > 0.18507, realizable R_2 + R_3 <= R_sum,
     and C(b_e = 1) < 5.59.
  3. Analytic prefactor and direct F(r) < (r + 1)^20 * exp(A r + 98)
     checks for r = 2..500 (r = 2..100 with --quick), plus (T1), (T2),
     and L328 -> h_0 auxiliary bounds.
  4. Exact crossing-vector algebra, 3-adic conservation 3^(e_0) <= 3^mu H
     and x_(s-2) <= 1 - mu_1 + log_2(s)/L_H + delta_om, toll elimination,
     two-profile u_(k,v) >= -d_(k,v) and telescoping on 15 real orbit
     windows, plus separated-scale exact integer reverse-diagonal 2-adic
     determinants (s = 2, 3, 4) with a singular duplicate-row control.
  5. Exact s = 2 (r = 1, B_2 = 9/4, q = 1, 242 types) certification of
     F_(9/4)(1) < 2.18 * 10^18 and psi(45) > 1.63 * 10^17 > 0 > psi(44).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def t_step(x: int) -> int:
    """Apply one shortcut Collatz step T(x)."""
    return (3 * x + 1) >> 1 if (x & 1) else (x >> 1)


def exact_int(x: arb) -> int:
    """Extract the unique integer from a certified arb enclosure."""
    val = x.unique_fmpz()
    if val is None:
        raise ValueError(f'ambiguous integer enclosure: {x}')
    return int(val)


def v2_int(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2_int requires a nonzero integer')
    n = abs(n)
    return (n & -n).bit_length() - 1


def v3_int(n: int) -> int:
    """Return the 3-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v3_int requires a nonzero integer')
    n = abs(n)
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def extract_circuits(
    z_start: int, num_circuits: int
) -> list[tuple[int, int, int, int, int]]:
    """Extract consecutive circuits (z, d, a, g, z_next) from odd start."""
    circuits: list[tuple[int, int, int, int, int]] = []
    z = z_start
    for _ in range(num_circuits):
        if (z & 1) == 0:
            raise ValueError('circuit start must be odd')
        d = v2_int(z + 1)
        a = (z + 1) >> d
        exit_even = (3**d) * a - 1
        g = v2_int(exit_even)
        z_next = exit_even >> g
        circuits.append((z, d, a, g, z_next))
        z = z_next
    return circuits


def build_window(
    circs: list[tuple[int, int, int, int, int]], keep_indices: list[int]
) -> tuple[
    list[int],
    list[int],
    list[int],
    list[int],
    list[int],
    list[int],
    list[int],
    list[int],
    int,
    list[int],
    list[int],
    bool,
]:
    """Build exact crossing-vector data for retained circuit indices."""
    s = len(keep_indices)
    d_list = [circs[idx][1] for idx in keep_indices]
    a_list = [circs[idx][2] for idx in keep_indices]
    z_list = [circs[idx][0] for idx in keep_indices]
    g_list: list[int] = []
    o_list: list[int] = []
    b_list: list[int] = []
    stretch_ok = True
    for i in range(s - 1):
        k_cur = keep_indices[i]
        k_nxt = keep_indices[i + 1]
        x = (3 ** circs[k_cur][1]) * circs[k_cur][2] - 1
        if (x & 1) != 0:
            stretch_ok = False
        g_i = 0
        o_i = 0
        b_i = 0
        target_steps = circs[k_cur][3] + sum(
            circs[j][1] + circs[j][3] for j in range(k_cur + 1, k_nxt)
        )
        for _ in range(target_steps):
            if x & 1:
                b_i = 3 * b_i
                o_i += 1
            else:
                b_i = b_i + (1 << g_i)
            g_i += 1
            x = t_step(x)
        if x != circs[k_nxt][0] or b_i <= 0 or (b_i & 1) != 1:
            stretch_ok = False
        if (b_i << o_i) > (1 << g_i) * (3**o_i):
            stretch_ok = False
        g_list.append(g_i)
        o_list.append(o_i)
        b_list.append(b_i)
    l_list = [g_list[i] + d_list[i + 1] for i in range(s - 1)]
    e_step = [d_list[i] + o_list[i] for i in range(s - 1)]
    s_list = [0]
    for l_i in l_list:
        s_list.append(s_list[-1] + l_i)
    n_tot = s_list[-1]
    e_list = [sum(e_step[i:]) for i in range(s - 1)] + [0]
    z_vec = [(3 ** e_list[0]) * a_list[0]] + [
        (1 << s_list[i]) * (3 ** e_list[i + 1]) * b_list[i] for i in range(s - 1)
    ]
    return (
        z_list,
        d_list,
        a_list,
        g_list,
        o_list,
        b_list,
        l_list,
        s_list,
        n_tot,
        e_list,
        z_vec,
        stretch_ok,
    )


def det_exact_int(mat: list[list[int]]) -> int:
    """Compute exact integer determinant via Fraction Gaussian elimination."""
    n_m = len(mat)
    m_work = [[Fraction(val) for val in row] for row in mat]
    det = Fraction(1)
    for col in range(n_m):
        piv: int | None = None
        for row in range(col, n_m):
            if m_work[row][col] != 0:
                piv = row
                break
        if piv is None:
            return 0
        if piv != col:
            m_work[col], m_work[piv] = m_work[piv], m_work[col]
            det = -det
        pv = m_work[col][col]
        det *= pv
        for row in range(col + 1, n_m):
            fac = m_work[row][col] / pv
            if fac != 0:
                for j in range(col + 1, n_m):
                    m_work[row][j] -= fac * m_work[col][j]
    if det.denominator != 1:
        raise ValueError('integer matrix determinant must be integral')
    return det.numerator


def main(argv: list[str] | None = None) -> int:
    """Run the L13627 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13627: two-profile 3-adic conservation crossing ceiling and s = 2 bound.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13627 checks [{"quick" if quick else "full"}]')

    # 1. Exhaustive 1 <= x <= 1024 convergence & exact b_e = 5855/10000
    max_peak = 0
    reach_ok = True
    for n in range(1, 1025):
        x = n
        pk = x
        steps = 0
        while x != 1:
            x = t_step(x)
            if x > pk:
                pk = x
            steps += 1
            if steps >= 500:
                reach_ok = False
                break
        if pk > max_peak:
            max_peak = pk
    chk.check(
        '1 <= x <= 1024 reaches 1 with peak 125252 < 2^17 and 1538^10000 < 1025^10000 * 2^5855',
        reach_ok
        and max_peak == 125252
        and max_peak < (1 << 17)
        and (1538**10000) < (1025**10000) * (1 << 5855),
    )

    # 2. Closed-form 256-bit ball constants at B = 7/4 and Remark b_e = 1
    ln2 = arb(2).log()
    ln3 = arb(3).log()
    theta = ln3 / ln2
    b = theta - 1
    lam0 = theta.log()
    ln_b = (arb(7) / 4).log()
    be = arb(5855) / 10000

    d_u = (arb(3) / 4) / b - arb(1) / 120000
    c_u = 1 / d_u
    sig_u = (arb(3) / 4) / b - 1 - (1 + 2 * b) / 120000
    lh_lo = sig_u - arb(1) / (10**6)
    lh_hi = (1 + be) + (1 + (1 + be + b) / 120000 + arb(1) / (10**6)) * c_u
    eta_sav = (1 - (1 + b / 120000) * c_u) / lh_hi
    eps = arb(37) / 10000
    err_om = theta / (40000 * lh_lo)
    delta_grid = eta_sav - eps - err_om - arb(4) / 20000
    r_sum = 2 + arb(1) / ((10**6) * lh_lo) + err_om + arb(1) / 40000
    rho = r_sum / delta_grid

    rate = (rho + 1) * (rho + 1).log() - rho * rho.log()
    a_const = 2 * rate + arb(4).log()
    c_const = a_const * ln_b

    chk.check(
        '256-bit arb enclosures: 9.65524 < A < 9.65525, 5.40322 < C < 5.40323, 1/C > 0.18507',
        bool(arb('9.65524') < a_const)
        and bool(a_const < arb('9.65525'))
        and bool(arb('5.40322') < c_const)
        and bool(c_const < arb('5.40323'))
        and bool(1 / c_const > arb('0.18507'))
        and bool((arb(1538) / 1025).log() / ln2 < be),
    )

    chk.check(
        'Auxiliary scalar bounds and Section 0 truncations',
        bool(sig_u > arb('0.282'))
        and bool(lh_lo > arb('0.28'))
        and bool(lh_hi * (arb(7) / 4) < arb('4.14'))
        and bool((arb(2) / 3) * err_om > arb('9.36e-5'))
        and bool(arb(1) + arb(1) / ((10**6) * lh_lo) + err_om / 3 < arb('1.0005'))
        and bool((1 + b / 120000) / lh_lo < arb(4))
        and bool((arb(7) / 4) / lh_lo < arb(7))
        and bool(arb('1.58496250') < theta)
        and bool(theta < arb('1.58496251'))
        and bool(arb('0.58496250') < b)
        and bool(b < arb('0.58496251'))
        and bool(arb('0.46056074') < lam0)
        and bool(lam0 < arb('0.46056075')),
    )

    # Remark at b_e = 1
    be1 = arb(1)
    lh_hi_1 = (1 + be1) + (1 + (1 + be1 + b) / 120000 + arb(1) / (10**6)) * c_u
    eta_sav_1 = (1 - (1 + b / 120000) * c_u) / lh_hi_1
    delta_grid_1 = eta_sav_1 - eps - err_om - arb(4) / 20000
    rho_1 = r_sum / delta_grid_1
    rate_1 = (rho_1 + 1) * (rho_1 + 1).log() - rho_1 * rho_1.log()
    a_const_1 = 2 * rate_1 + arb(4).log()
    c_const_1 = a_const_1 * ln_b
    pref_const_1 = (
        arb(10)
        * arb(16)
        / 9
        * arb('4.51e18')
        * arb(10**9)
        * (arb(10000) / 37) ** 3
        * 56
        * a_const_1.exp()
    )
    c_t1_1 = 98 - 20 * (a_const_1 / arb('1.01')).log() + (4 * ln_b).log()
    chk.check(
        'Remark b_e = 1: C(1) < 5.59, 4.14 -> 4.87, q <= 10(r+1), ln(pref) < 98, 2C(1)+1 < 13',
        bool(c_const_1 < arb('5.59'))
        and bool(lh_hi_1 * (arb(7) / 4) < arb('4.87'))
        and bool((arb(195000) * 27).log() / ln_b + 1 < 30)
        and bool(pref_const_1.log() < 98)
        and bool(2 * c_const_1 + 1 < 13)
        and bool(arb(4000) / 13 - 21 * arb(4000).log() > c_t1_1)
        and bool(arb(4000) / 13 - 42 > 1),
    )

    # 3. Analytic prefactor, direct F(r) bound for r = 2..r_max, and (T1)-(T2)
    pref_const = (
        arb(10)
        * arb(16)
        / 9
        * arb('4.51e18')
        * arb(10**9)
        * (arb(10000) / 37) ** 3
        * 56
        * a_const.exp()
    )
    chk.check(
        'Analytic prefactor and scalar/log/q(r) inequalities',
        20011 * 20003 * 80001 * 140001 < 45 * (10**17)
        and bool((arb(30000) / 37 * 3).log() < 8 * 3)
        and bool((arb(10000) / 37 * arb(9).log()).log() < 7 * 3)
        and bool((arb(166000) * 27).log() / ln_b + 1 < 30)
        and bool(3 / ln_b < 10)
        and bool(pref_const.log() < 98),
    )

    def s_term(s_val: int) -> arb:
        sc = arb(20011 * s_val) * 20003 * 80001 * 140001
        nef = (
            arb(10**9)
            * (arb(4) ** s_val)
            * (arb(s_val) ** 14)
            * ((1 / eps) ** 3)
            * (3 * (1 / eps) * (s_val + 1)).log()
            * ((1 / eps) * (arb(3) * (s_val + 1)).log()).log()
        )
        return (s_val - 1) * sc * nef * (2 * rate * s_val).exp()

    r_max = 100 if quick else 500
    cum_sum = s_term(2)
    fr_ok = True
    for r_val in range(2, r_max + 1):
        s_max = r_val + 1
        cum_sum += s_term(s_max)
        if r_val <= 15:
            direct_sum = sum((s_term(sv) for sv in range(2, s_max + 1)), arb(0))
            if not bool(abs(cum_sum - direct_sum) < direct_sum * arb('1e-50')):
                fr_ok = False
        q_r = exact_int(((arb(166000) * (s_max**3)).log() / ln_b).ceil())
        i_r = exact_int(((arb(10**6) * (s_max**3)).log() / ln_b).ceil())
        if q_r > 10 * s_max:
            fr_ok = False
        f_r = i_r + q_r * cum_sum
        ub = (arb(s_max) ** 20) * (a_const * r_val + 98).exp()
        if not bool(f_r < ub):
            fr_ok = False
    chk.check(f'Direct F(r) < (r+1)^20 exp(A r + 98) for r = 2..{r_max}', fr_ok)

    c_t1 = 98 - 20 * (a_const / arb('1.01')).log() + (4 * ln_b).log()
    t12_ok = (
        bool(2 * c_const + 1 < 12)
        and bool(arb(4000) / (a_const + 1 / (2 * ln_b)) > 370)
        and bool((2 * arb(4000) + arb(7) / 2) / ln_b + 1 < 5 * arb(4000))
        and bool(arb(120) / ln2 + 1 < 175)
        and bool(arb(175).log() / ln2 < arb(77) / 10)
        and bool((arb(22) / ln2).log() < arb(7) / 2)
        and bool(2 * lam0 < 1)
        and bool(c_t1 < arb('53.9'))
        and bool(arb(4000) / 12 - 21 * arb(4000).log() > arb('53.9'))
        and bool(arb(4000) / 12 - 42 > 1)
    )
    for d_str in ('1', '0.5', '0.1', '0.01', '0.001'):
        d = arb(d_str)
        lam = (1 / d).log()
        x_val = (4000 / d) * (1 + lam)
        eta = d / (2 * ln_b)
        b_st = a_const + eta
        r_f = exact_int((x_val / b_st).floor())
        lhs_t1 = 20 * arb(r_f + 1).log() + a_const * r_f + 98
        rhs_t1 = (eta / 2).log() + x_val - x_val.log()
        if not (
            r_f >= 2
            and bool(r_f + 1 > x_val / b_st)
            and bool(lhs_t1 < rhs_t1)
            and bool(((2 * x_val + arb(7) / 2) / ln_b + 1).log() < rhs_t1)
        ):
            t12_ok = False
    chk.check('(T1), (T2), and L328 -> h_0 auxiliary bounds at T(delta)', t12_ok)

    # 4. Realizable R_2 + R_3 <= R_sum, real orbit windows, and separated-scale determinants
    mu1_real_hi = arb(1) + arb(1) / ((10**6) * lh_lo) + err_om / 3
    r23_ok = True
    for s_test in (2, 3, 5, 20):
        d_mu = arb(1) / (20000 * s_test)
        max_k = exact_int((mu1_real_hi / d_mu).floor())
        for k_idx in (0, 1, max_k // 2, max_k - 1, max_k):
            mu1_lo = k_idx * d_mu
            r2_val = 1 - mu1_lo + arb(1) / ((10**6) * lh_lo) + err_om
            r3_val = 1 + mu1_lo + d_mu
            if not (
                bool(r2_val > d_mu)
                and bool(r2_val > arb('9.36e-5'))
                and bool(r2_val + r3_val <= r_sum + arb('1e-50'))
            ):
                r23_ok = False
    chk.check('Realizable mu_1 satisfies R_2 > Delta_mu and R_2 + R_3 <= R_sum', r23_ok)

    win_ok = True
    for seed in (27, 703, 989345275647):
        circs = extract_circuits(seed, 8)
        if not all(c[0] > 1 for c in circs):
            win_ok = False
        for keep_indices in (
            [0, 1],
            [0, 3],
            [0, 1, 2, 3, 4],
            [0, 2, 4, 6],
            [1, 3, 5, 7],
        ):
            s = len(keep_indices)
            (
                z_list,
                d_list,
                a_list,
                _g_list,
                o_list,
                b_list,
                _l_list,
                s_list,
                n_tot,
                e_list,
                z_vec,
                stretch_ok,
            ) = build_window(circs, keep_indices)
            if not stretch_ok:
                win_ok = False
            acc = 0
            for k in range(s):
                acc += z_vec[k]
                if acc != (1 << s_list[k]) * (3 ** e_list[k]) * a_list[k]:
                    win_ok = False
            if acc != (1 << n_tot) * a_list[-1]:
                win_ok = False
            g_val = math.gcd(*z_vec)
            mu = v3_int(g_val)
            g_prime = g_val // (3**mu)
            h_val = max(z_vec) // g_val
            if not (
                (g_val & 1) == 1
                and a_list[0] % g_prime == 0
                and b_list[-1] % (3**mu) == 0
                and h_val > 1
                and (3 ** e_list[0]) <= (3**mu) * h_val
            ):
                win_ok = False
            lh_val = arb(h_val).log() / ln2
            x_vec = [arb(s_list[k]) / lh_val for k in range(s)]
            y_vec = [theta * arb(e_list[k]) / lh_val for k in range(s)]
            mu_1_val = theta * arb(mu) / lh_val
            alpha_0_val = (arb(a_list[0]).log() / ln2) / lh_val
            beta_last_val = arb(d_list[-1]) / lh_val
            o_val = sum(o_list)
            delta_om_val = theta * arb(o_val) / lh_val
            if not (
                bool(y_vec[0] <= 1 + mu_1_val + arb('1e-30'))
                and bool(
                    x_vec[s - 2]
                    <= 1
                    - mu_1_val
                    + (arb(s).log() / ln2) / lh_val
                    + delta_om_val
                    + arb('1e-30')
                )
            ):
                win_ok = False
            for k in range(1, s - 1):
                lhs_b = arb(b_list[k - 1]).log() / ln2
                rhs_b = (
                    (s_list[k] - s_list[k - 1])
                    - (e_list[k] - e_list[k + 1])
                    + o_list[k]
                    + b * o_list[k - 1]
                )
                if not bool(lhs_b <= rhs_b + arb('1e-30')):
                    win_ok = False
            z_max_log2 = arb(max(z_vec)).log() / ln2
            u_2 = [arb(n_tot) / lh_val, arb(0)] + [
                arb(s_list[k - 1]) / lh_val for k in range(2, s)
            ]
            u_3 = [theta * arb(v3_int(z_vec[k]) - mu) / lh_val for k in range(s)]
            u_inf = [
                (z_max_log2 - arb(z_vec[k]).log() / ln2) / lh_val for k in range(s)
            ]
            d_mu = arb(1) / (20000 * s)
            d_sc = arb(1) / 20000
            d_2 = delta_grid / (2 * s)
            d_3 = delta_grid / (2 * s)
            d_om_bar = (
                err_om / s
                if bool(delta_om_val <= err_om / s)
                else (delta_om_val + arb('1e-10'))
            )
            mu1_lo = (mu_1_val / d_mu).floor() * d_mu
            mu1_hi = mu1_lo + d_mu
            x_last_t = (x_vec[s - 1] / d_sc).floor() * d_sc
            alpha_0_hi = (alpha_0_val / d_sc).ceil() * d_sc
            beta_last_lo = (beta_last_val / d_sc).floor() * d_sc
            x_t = (
                [arb(0)]
                + [(x_vec[k] / d_2).floor() * d_2 for k in range(1, s - 1)]
                + [x_last_t]
            )
            y_t = [(y_vec[k] / d_3).floor() * d_3 for k in range(s - 1)] + [arb(0)]
            d_2_exp = [-x_last_t] + [-x_t[k - 1] for k in range(1, s)]
            d_3_exp = [-(y_t[k] - mu1_hi).max(arb(0)) for k in range(s)]
            d_inf_exp = [-(1 + mu1_lo - y_t[0] - d_3 - alpha_0_hi).max(arb(0))]
            for k in range(1, s - 1):
                val_k = (
                    1
                    + mu1_lo
                    - x_t[k]
                    - d_2
                    - (b / theta) * (y_t[k] + d_3)
                    - (1 / theta) * (y_t[k + 1] + d_3)
                    - d_om_bar
                )
                d_inf_exp.append(-val_k.max(arb(0)))
            d_inf_exp.append(
                -(1 + mu1_lo - x_last_t - d_sc + beta_last_lo - d_om_bar).max(arb(0))
            )
            for k in range(s):
                if not (
                    bool(u_2[k] >= -d_2_exp[k] - arb('1e-30'))
                    and bool(u_3[k] >= -d_3_exp[k] - arb('1e-30'))
                    and bool(u_inf[k] >= -d_inf_exp[k] - arb('1e-30'))
                ):
                    win_ok = False
            neg_sum_d = -(
                sum(d_2_exp, arb(0)) + sum(d_3_exp, arb(0)) + sum(d_inf_exp, arb(0))
            )
            tele_rhs = (
                s
                + y_t[1] / theta
                + beta_last_lo
                - alpha_0_hi
                - (s - 2) * d_2
                - (s - 1) * d_3
                - s * d_mu
                - d_sc
                - (s - 1) * d_om_bar
            )
            d_val = sum(d_list)
            h_f_val = arb(z_list[0] + 1).log() / ln2
            sav_rhs = (
                s
                + (d_val - h_f_val) / lh_val
                - s * (d_2 + d_3)
                - s * d_mu
                - 3 * d_sc
                - (s - 1) * d_om_bar
            )
            if not (
                bool(neg_sum_d >= tele_rhs - arb('1e-30'))
                and bool(neg_sum_d >= sav_rhs - arb('1e-30'))
            ):
                win_ok = False
    chk.check(
        'Crossing vectors, 3-adic conservation, toll elimination, and two-profile telescoping on 15 real windows',
        win_ok,
    )

    long_circs = extract_circuits((1 << 1500) + 27, 900)
    det_ok = all(c[0] > 1 for c in long_circs)
    for s_det, spacings in (
        (2, [1, 15]),
        (3, [1, 12, 80]),
        (4, [1, 10, 60, 260]),
    ):
        z_rows: list[list[int]] = []
        s_rows: list[list[int]] = []
        l_rows: list[list[int]] = []
        for idx_r, sp in enumerate(spacings):
            base_idx = idx_r * 3
            keep_idx = [base_idx + j * sp for j in range(s_det)]
            res = build_window(long_circs, keep_idx)
            if not res[11]:
                det_ok = False
            z_rows.append(res[10])
            s_rows.append(res[7])
            l_rows.append(res[6])
        for a_i in range(s_det):
            for c_i in range(a_i + 1, s_det):
                if max(l_rows[a_i]) >= min(l_rows[c_i]):
                    det_ok = False
        det_val = det_exact_int(z_rows)
        expected_v2 = sum(s_rows[a_i][s_det - 1 - a_i] for a_i in range(s_det))
        dup_rows = [z_rows[0], *z_rows[:-1]]
        if (
            det_val == 0
            or v2_int(det_val) != expected_v2
            or det_exact_int(dup_rows) != 0
        ):
            det_ok = False
    chk.check(
        'Separated-scale reverse-diagonal 2-adic determinant valuation (s = 2, 3, 4) and singular control',
        det_ok,
    )

    # 5. Exact s = 2 (B_2 = 9/4, q = 1, 242 types) certification for (a2) and (c2)
    ln_b2 = (arb(9) / 4).log()
    eta_s2 = ((arb(5) / 4) / b - 1) / theta
    eps2 = arb(1) / 2
    n_ef2 = (
        arb(10**9)
        * 16
        * (2**14)
        * (eps2 ** (-3))
        * (3 * (1 / eps2) * 3).log()
        * ((1 / eps2) * arb(9).log()).log()
    )
    f1_bound = 7 + 242 * n_ef2
    coeff_c2 = lam0 - ln_b2 / 2
    psi_44 = (
        coeff_c2 * arb(44).exp()
        - 2 * 44
        - arb(7) / 2
        - lam0.log()
        - ln_b2 * (1 + f1_bound)
    )
    psi_45 = (
        coeff_c2 * arb(45).exp()
        - 2 * 45
        - arb(7) / 2
        - lam0.log()
        - ln_b2 * (1 + f1_bound)
    )
    chk.check(
        'Exact s = 2 (B_2 = 9/4, q = 1): F_(9/4)(1) < 2.18e18 and psi(44) < 0 < 1.63e17 < psi(45)',
        bool(eta_s2 > arb('0.71729'))
        and bool((arb(9) / 4 - theta) / b > arb('1.1368'))
        and bool(arb('1.1368') * (arb(9) / 4) > theta + arb(1) / 200)
        and exact_int((arb(200).log() / ln_b2).ceil()) == 7
        and bool(arb('1.1368') * 200 - 1 > 226)
        and bool(f1_bound < arb('2.18e18'))
        and bool(coeff_c2 > arb('0.05509'))
        and bool(psi_44 < 0)
        and bool(psi_45 > arb('1.63e17')),
    )

    print(f'Completed L13627 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
