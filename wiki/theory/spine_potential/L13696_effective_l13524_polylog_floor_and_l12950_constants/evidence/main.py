#!/usr/bin/env python3
"""Exact Fraction and floating-point verification suite for L13696.

Verifies:
  1. Clause (a): exact eta_nu, odd-density threshold m >= 19627, > 35.9% c_A
     reduction, L13528(a) p <= m and 24 H^2 start bound, Regime I/II split,
     and X (log X)^(-A) summation bounds.
  2. Clause (b): Stieltjes/Tonelli reciprocal tail identity, > 2.80x ratio
     over dyadic summation, and exact N^(13/12) exponent 40000/51.
  3. Clause (c): unconditional L12950 k_0 = 1481 induction, B_m exponents
     7 and 10000/2343, and L13495 H1-modulus threshold grid.
  4. Clause (d): 3x - 1 cycle wall at 3 / log(4/3) and L13535 horizon L^*.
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
ALPHA = LN3 / LN2
E_CONST = arb(1).exp()


def frac_arb(val: Fraction) -> arb:
    """Convert an exact Fraction to a certified arb ball."""
    return arb(val.numerator) / val.denominator


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def binary_entropy_arb(p_val: arb) -> arb:
    """Return certified binary entropy H_2(p) in bits for p in (0, 1)."""
    return (-p_val * p_val.log() - (1 - p_val) * (1 - p_val).log()) / LN2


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


def main(argv: list[str] | None = None) -> int:
    """Run the L13696 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13696: effective L13524(d), L13632 Stieltjes tail, L12950, and L13495.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13696 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): L13524(d) exact eta_nu, threshold, and c_A reduction
    eta_terras = 1 - binary_entropy_arb(1 / ALPHA)
    l_hor = Fraction(44, 25)
    p0 = Fraction(15773, 25000)
    p0_arb = frac_arb(p0)
    r_bar = Fraction(523769205109, 10**12)
    e_err = Fraction(1, 10**6)
    nu = l_hor * (r_bar + e_err)
    eta_nu = 1 - nu
    eta_nu_arb = frac_arb(eta_nu)
    eta_beta = Fraction(781, 10000)

    chk.check(
        'Clause (a) exact nu = 5761472256199/6250000000000 and eta_nu > 781/10000',
        nu == Fraction(5761472256199, 6250000000000)
        and eta_nu == Fraction(488527743801, 6250000000000)
        and eta_nu > eta_beta,
    )

    m_ok = (
        bool(1 / log2_arb(3 + arb(1) / 19627) > p0_arb)
        and bool(1 / log2_arb(3 + arb(1) / 19626) < p0_arb)
        and bool(1 / log2_arb(3 + arb(1) / (1 << 15)) > p0_arb)
    )
    chk.check(
        'Clause (a) exact odd-density threshold m >= 19627 clears p_0 = 15773/25000',
        m_ok,
    )

    slope_old = 1 / eta_terras
    slope_new_fr = 1 / eta_nu
    slope_new = frac_arb(slope_new_fr)
    reduction = 1 - slope_new / slope_old
    c1_old = 3 * slope_old + 1
    c1_new = 3 * slope_new_fr
    chk.check(
        'Clause (a) c_A slope drops 35.97...% (19.982226... -> 12.793541..., c_1 -> 38.380624...)',
        bool(arb(199822) / 10**4 < slope_old)
        and bool(slope_old < arb(199823) / 10**4)
        and Fraction(1279354, 10**5) < slope_new_fr < Fraction(1279355, 10**5)
        and bool(arb(3597) / 10**4 < reduction)
        and bool(reduction < arb(3598) / 10**4)
        and bool(arb(60946) / 10**3 < c1_old)
        and bool(c1_old < arb(60947) / 10**3)
        and Fraction(38380, 10**3) < c1_new < Fraction(38381, 10**3),
    )

    l13528_ok = True
    for h_bits in [5, 6, 10, 50, 1000]:
        p_max = floor_arb((arb(1046) / 100) * LN2 * h_bits / 2 + 1)
        if p_max > math.floor(Fraction(363, 100) * h_bits + 1):
            l13528_ok = False
        if not bool(arb(p_max) <= arb(h_bits - 1) ** (2 * slope_new)):
            l13528_ok = False
        lhs_coeff = 2 * h_bits * (p_max + 1) + p_max * (p_max + 1)
        if lhs_coeff > 24 * h_bits * h_bits:
            l13528_ok = False
    chk.check(
        'Clause (a) L13528(a) p <= m compatibility and 24 H^2 start bound for H >= 5',
        l13528_ok,
    )

    reg_ok = True
    for kappa_fr in (Fraction(1, 100), Fraction(1, 2), Fraction(2)):
        kappa = frac_arb(kappa_fr)
        lam_k = (25 * eta_nu_arb * LN2 / 176) * kappa
        h_test = ceil_arb((88 / (25 * kappa * LN2)) * 202 + 2)
        q0_lb = floor_arb((kappa * LN2 / 2) * (h_test - 1))
        h_prime_lb = (25 * q0_lb) // 44
        if not bool(arb(q0_lb) >= (kappa * LN2 / 3) * h_test):
            reg_ok = False
        if not bool(arb(h_prime_lb) >= (25 * kappa * LN2 / 176) * h_test):
            reg_ok = False
        for a_fr in (Fraction(1, 2), Fraction(1), Fraction(3)):
            a_exp = frac_arb(a_fr)
            k_reg2 = 12 * (((a_exp + 3) / (E_CONST * lam_k * LN2)) ** (a_exp + 3))
            h_crit = max(5, floor_arb((a_exp + 3) / (lam_k * LN2)))
            for h_v in (h_crit, h_test):
                lhs_r2 = 12 * (arb(h_v) ** (a_exp + 3)) * (arb(2) ** (-lam_k * h_v))
                if not bool(lhs_r2 < k_reg2):
                    reg_ok = False
    for q0_val in [10, 50, 100, 1000]:
        hp = (25 * q0_val) // 44
        h_min_r2 = (25 * (q0_val + 1) + 43) // 44
        if h_min_r2 - 1 < hp or (44 * hp) // 25 > q0_val:
            reg_ok = False
    for a_fr in (Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5)):
        a_exp = frac_arb(a_fr)
        lb_2 = 2 * (LN2 ** (-a_exp))
        lb_e = (E_CONST / a_exp) ** a_exp
        lb_min = lb_2.min(lb_e)
        if not bool(lb_e < lb_2):
            reg_ok = False
        for tag, x_val in (
            ('two', arb(2)),
            ('2.5', arb(5) / 2),
            ('e', E_CONST),
            ('exp_a', a_exp.exp()),
            ('1e4', arb(10**4)),
        ):
            val_x = x_val * (x_val.log() ** (-a_exp))
            at_min = tag == 'exp_a' or (tag == 'e' and a_fr == 1)
            if at_min:
                if not (
                    val_x.overlaps(lb_min)
                    and bool(abs(val_x - lb_min) < arb(1) / 10**50)
                ):
                    reg_ok = False
            elif not bool(val_x > lb_min):
                reg_ok = False
        ub_half = (2 * a_exp / E_CONST) ** a_exp
        for tag, u_val in (
            ('ln2', LN2),
            ('one', arb(1)),
            ('2a', 2 * a_exp),
            ('50', arb(50)),
        ):
            val_u = (u_val**a_exp) * (-u_val / 2).exp()
            at_max = tag == '2a' or (tag == 'one' and a_fr == Fraction(1, 2))
            if at_max:
                if not (
                    val_u.overlaps(ub_half)
                    and bool(abs(val_u - ub_half) < arb(1) / 10**50)
                ):
                    reg_ok = False
            elif not bool(val_u < ub_half):
                reg_ok = False
    chk.check(
        'Clause (a) Regime I/II block partition, absorption, and X (log X)^(-A) summation bounds',
        reg_ok,
    )

    # 2. Clause (b): L13632 Stieltjes tail and N^(13/12) threshold
    beta = Fraction(9219, 10000)
    eta = Fraction(781, 10000)
    c_stieltjes = Fraction(1, 1) / (1 - beta)
    c_dyadic = (arb(2) ** frac_arb(beta)) / (1 - arb(2) ** (-frac_arb(eta)))
    chk.check(
        'Clause (b) Stieltjes constant 10000/781 beats dyadic summation by > 2.80x',
        c_stieltjes == Fraction(10000, 781)
        and bool(c_dyadic / frac_arb(c_stieltjes) > arb(280) / 100),
    )

    tonelli_ok = True
    pts = [2, 5, 11, 29, 100, 317, 1024]
    v_cut = 10
    above = [x_v for x_v in pts if x_v > v_cut]
    tol_ton = arb(1) / 10**50
    for s_fr in (Fraction(1), Fraction(12, 13), Fraction(3, 2)):
        s_exp = frac_arb(s_fr)
        exact_sum = sum((arb(x_v) ** (-s_exp) for x_v in above), arb(0))
        integ = arb(0)
        for idx, x_v in enumerate(above):
            next_term = (
                arb(0) if idx + 1 == len(above) else arb(above[idx + 1]) ** (-s_exp)
            )
            integ += (idx + 1) * ((arb(x_v) ** (-s_exp)) - next_term)
        if not (exact_sum.overlaps(integ) and bool(abs(exact_sum - integ) < tol_ton)):
            tonelli_ok = False
    chk.check(
        'Clause (b) exact Tonelli/Stieltjes piecewise integral identity on sample sequences',
        tonelli_ok,
    )

    margin = Fraction(10000, 9219) - Fraction(13, 12)
    exp_n = Fraction(10000, 9219) / margin
    chk.check(
        'Clause (b) exact running-maximum margin 17/12292 and N_(13/12) exponent 40000/51',
        margin == Fraction(17, 12292) and exp_n == Fraction(40000, 51),
    )

    # 3. Clause (c): L12950 unconditional/conditional constants and L13495 H1-modulus
    rho_uncond = (arb(17) / 27) * ALPHA
    theta_uncond = arb(20) / 21
    k_smooth = ceil_arb((arb(305) / 100) / (1 - rho_uncond))
    ind_ok = (
        3**17 < 2**27
        and 27**567 <= (2**540) * (10**210) * (17**357)
        and bool(binary_entropy_arb(arb(17) / 27) <= theta_uncond)
        and k_smooth == 1481
    )
    k_upper = k_smooth + (40 if quick else 200)
    for k_v in range(k_smooth, k_upper):
        fl_v = floor_arb(rho_uncond * k_v) + 2
        if fl_v >= k_v or not bool(
            arb(2) ** (theta_uncond * (fl_v - k_v)) <= arb(1) / 2
        ):
            ind_ok = False
        if not bool(log2_arb(arb(k_v)) <= theta_uncond * k_v):
            ind_ok = False
    chk.check(
        'Clause (c1) unconditional L12950 integer entropy bound and k_0 = 1481 induction',
        ind_ok,
    )

    chk.check(
        'Clause (c1)-(c2) carry exponents 21/3 = 7 (uncond) and 10000/2343 (cond, 781/9219 > 1/12)',
        21 // 3 == 7 and 3 * 781 == 2343 and Fraction(781, 9219) > Fraction(1, 12),
    )

    p_h1 = 1 / ALPHA
    q_h1 = (p_h1 - arb(2) / 5) / (arb(3) / 5)
    l1_h1 = -log2_arb(q_h1)
    l0_h1 = -log2_arb(1 - q_h1)
    s_star = (arb(3) / 5) * binary_entropy_arb(q_h1)
    k1_h1 = p_h1 * (l1_h1 - l0_h1) + (arb(3) / 5) * l1_h1
    h1_ok = bool(abs(s_star - arb(57685067796) / 10**11) < arb(1) / 10**8)
    eps_grid = (
        (Fraction(1, 2), Fraction(1, 10), Fraction(1, 100))
        if quick
        else (Fraction(1, 2), Fraction(1, 10), Fraction(1, 100), Fraction(1, 1000))
    )
    cr_grid = [0, 10, 10**4] if quick else [0, 10, 10**4, 10**9]
    for eps_fr in eps_grid:
        eps = frac_arb(eps_fr)
        r_v = math.ceil(2 / eps_fr)
        for c_r in cr_grid:
            a_const = 1 + (2 + r_v) * (s_star + eps / 2)
            l_x = (
                arb(200)
                .max(4 * (a_const + 1) / eps)
                .max(
                    (4 / s_star)
                    * log2_arb(arb(2).max(32 * (k1_h1 + l1_h1 * c_r + r_v + 2)))
                )
            )
            for mult in (1, 2, 10):
                lx = mult * l_x
                if not bool((s_star + eps) * lx >= 1 + log2_arb(lx + 2 + r_v)):
                    h1_ok = False
                log2_tail = (
                    1
                    + log2_arb(lx + 2 + r_v)
                    + log2_arb(k1_h1 * (lx + ALPHA) + l1_h1 * c_r)
                    - (s_star + eps) * lx
                )
                if not (bool(log2_tail < 0) and bool((eps / 2) * lx > a_const + 1)):
                    h1_ok = False
    chk.check(
        'Clause (c3) L13495 H1-modulus threshold L_X(eps, c_r) across (eps, c_r) grid',
        h1_ok,
    )

    # 4. Clause (d): sweep wall checks
    d_terras = 3 / (arb(4) / 3).log()
    l_star = 1 / ((2 - ALPHA) * (1 - 1 / ALPHA))
    cyc_ok = (
        bool(arb(10428) / 1000 < d_terras)
        and bool(d_terras < arb(10429) / 1000)
        and bool(arb(6528) / 1000 < l_star)
        and bool(l_star < arb(6529) / 1000)
    )
    for start, exp_len in [(5, 3), (17, 11)]:
        cur = start
        seen: list[int] = []
        for _ in range(exp_len):
            seen.append(cur)
            cur = cur // 2 if cur % 2 == 0 else (3 * cur - 1) // 2
        if cur != start or len(set(seen)) != exp_len:
            cyc_ok = False
    chk.check(
        'Clause (d) 3x - 1 cycle wall at 3/log(4/3) = 10.4281... and L13535 horizon L^* = 6.528...',
        cyc_ok,
    )

    print(f'Completed L13696 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
