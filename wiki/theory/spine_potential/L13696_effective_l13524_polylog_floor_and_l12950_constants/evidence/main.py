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

from tools import Checker, evidence_parser


def binary_entropy(p_val: float) -> float:
    """Return binary entropy H_2(p) in bits."""
    if p_val <= 0.0 or p_val >= 1.0:
        return 0.0
    return -p_val * math.log2(p_val) - (1.0 - p_val) * math.log2(1.0 - p_val)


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
    alpha = math.log2(3.0)
    eta_terras = 1.0 - binary_entropy(1.0 / alpha)
    l_hor = Fraction(44, 25)
    p0 = Fraction(15773, 25000)
    r_bar = Fraction(523769205109, 10**12)
    e_err = Fraction(1, 10**6)
    nu = l_hor * (r_bar + e_err)
    eta_nu = 1 - nu
    eta_beta = Fraction(781, 10000)

    chk.check(
        'Clause (a) exact nu = 5761472256199/6250000000000 and eta_nu > 781/10000',
        nu == Fraction(5761472256199, 6250000000000)
        and eta_nu == Fraction(488527743801, 6250000000000)
        and eta_nu > eta_beta,
    )

    m_ok = (
        1.0 / math.log2(3.0 + 1.0 / 19627) > float(p0)
        and 1.0 / math.log2(3.0 + 1.0 / 19626) < float(p0)
        and 1.0 / math.log2(3.0 + 1.0 / (2**15)) > float(p0)
    )
    chk.check(
        'Clause (a) exact odd-density threshold m >= 19627 clears p_0 = 15773/25000',
        m_ok,
    )

    slope_old = 1.0 / eta_terras
    slope_new = float(1 / eta_nu)
    reduction = 1.0 - slope_new / slope_old
    c1_old = 3.0 * slope_old + 1.0
    c1_new = 3.0 * slope_new
    chk.check(
        'Clause (a) c_A slope drops 35.97...% (19.982226... -> 12.793541..., c_1 -> 38.380624...)',
        19.9822 < slope_old < 19.9823
        and 12.79354 < slope_new < 12.79355
        and 0.3597 < reduction < 0.3598
        and 60.946 < c1_old < 60.947
        and 38.380 < c1_new < 38.381,
    )

    l13528_ok = True
    for h_bits in [5, 6, 10, 50, 1000]:
        p_max = math.floor(10.46 * math.log(2.0) * h_bits / 2.0 + 1.0)
        if p_max > math.floor(3.63 * h_bits + 1.0):
            l13528_ok = False
        if p_max > (h_bits - 1) ** (2.0 * slope_new):
            l13528_ok = False
        lhs_coeff = 2 * h_bits * (p_max + 1) + p_max * (p_max + 1)
        if lhs_coeff > 24 * h_bits * h_bits:
            l13528_ok = False
    chk.check(
        'Clause (a) L13528(a) p <= m compatibility and 24 H^2 start bound for H >= 5',
        l13528_ok,
    )

    reg_ok = True
    for kappa in [0.01, 0.5, 2.0]:
        lam_k = (25.0 * float(eta_nu) * math.log(2.0) / 176.0) * kappa
        h_test = math.ceil((88.0 / (25.0 * kappa * math.log(2.0))) * 202.0 + 2.0)
        q0_lb = math.floor((kappa * math.log(2.0) / 2.0) * (h_test - 1))
        h_prime_lb = (25 * q0_lb) // 44
        if q0_lb < (kappa * math.log(2.0) / 3.0) * h_test:
            reg_ok = False
        if h_prime_lb < (25.0 * kappa * math.log(2.0) / 176.0) * h_test:
            reg_ok = False
        for a_exp in [0.5, 1.0, 3.0]:
            k_reg2 = 12.0 * ((a_exp + 3.0) / (math.e * lam_k * math.log(2.0))) ** (
                a_exp + 3.0
            )
            for h_v in [max(5, int((a_exp + 3.0) / (lam_k * math.log(2.0)))), h_test]:
                if 12.0 * (h_v ** (a_exp + 3.0)) * (2.0 ** (-lam_k * h_v)) > k_reg2 * (
                    1.0 + 1e-9
                ):
                    reg_ok = False
    for q0_val in [10, 50, 100, 1000]:
        hp = (25 * q0_val) // 44
        h_min_r2 = (25 * (q0_val + 1) + 43) // 44
        if h_min_r2 - 1 < hp or (44 * hp) // 25 > q0_val:
            reg_ok = False
    for a_exp in [0.5, 1.0, 2.0, 5.0]:
        lb_min = min(2.0 * (math.log(2.0) ** (-a_exp)), (math.e / a_exp) ** a_exp)
        for x_val in [2.0, 2.5, math.e, math.exp(a_exp), 1e4]:
            if x_val * (math.log(x_val) ** (-a_exp)) < lb_min * (1.0 - 1e-12):
                reg_ok = False
        ub_half = (2.0 * a_exp / math.e) ** a_exp
        for u_val in [math.log(2.0), 1.0, 2.0 * a_exp, 50.0]:
            if (u_val**a_exp) * math.exp(-u_val / 2.0) > ub_half * (1.0 + 1e-12):
                reg_ok = False
    chk.check(
        'Clause (a) Regime I/II block partition, absorption, and X (log X)^(-A) summation bounds',
        reg_ok,
    )

    # 2. Clause (b): L13632 Stieltjes tail and N^(13/12) threshold
    beta = Fraction(9219, 10000)
    eta = Fraction(781, 10000)
    c_stieltjes = float(1 / (1 - beta))
    c_dyadic = (2.0 ** float(beta)) / (1.0 - 2.0 ** (-float(eta)))
    chk.check(
        'Clause (b) Stieltjes constant 10000/781 beats dyadic summation by > 2.80x',
        abs(c_stieltjes - 10000.0 / 781.0) < 1e-12 and c_dyadic / c_stieltjes > 2.80,
    )

    tonelli_ok = True
    pts = [2, 5, 11, 29, 100, 317, 1024]
    v_cut = 10.0
    above = [x_v for x_v in pts if x_v > v_cut]
    for s_exp in [1.0, 12.0 / 13.0, 1.5]:
        exact_sum = sum(x_v ** (-s_exp) for x_v in above)
        integ = 0.0
        for idx, x_v in enumerate(above):
            next_x = above[idx + 1] if idx + 1 < len(above) else float('inf')
            integ += (idx + 1) * (
                x_v ** (-s_exp) - (0.0 if math.isinf(next_x) else next_x ** (-s_exp))
            )
        if abs(exact_sum - integ) >= 1e-12:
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
    rho_uncond = (17.0 / 27.0) * math.log2(3.0)
    theta_uncond = 20.0 / 21.0
    k_smooth = math.ceil(3.05 / (1.0 - rho_uncond))
    ind_ok = (
        3**17 < 2**27
        and 27**567 <= (2**540) * (10**210) * (17**357)
        and binary_entropy(17.0 / 27.0) <= theta_uncond
        and k_smooth == 1481
    )
    k_upper = k_smooth + (40 if quick else 200)
    for k_v in range(k_smooth, k_upper):
        fl_v = math.floor(rho_uncond * k_v) + 2
        if fl_v >= k_v or 2.0 ** (theta_uncond * (fl_v - k_v)) > 0.5:
            ind_ok = False
        if math.log2(k_v) > theta_uncond * k_v:
            ind_ok = False
    chk.check(
        'Clause (c1) unconditional L12950 integer entropy bound and k_0 = 1481 induction',
        ind_ok,
    )

    chk.check(
        'Clause (c1)-(c2) carry exponents 21/3 = 7 (uncond) and 10000/2343 (cond, 781/9219 > 1/12)',
        21 // 3 == 7 and 3 * 781 == 2343 and Fraction(781, 9219) > Fraction(1, 12),
    )

    p_h1 = 1.0 / math.log2(3.0)
    q_h1 = (p_h1 - 0.4) / 0.6
    l1_h1 = -math.log2(q_h1)
    l0_h1 = -math.log2(1.0 - q_h1)
    s_star = 0.6 * binary_entropy(q_h1)
    k1_h1 = p_h1 * (l1_h1 - l0_h1) + 0.6 * l1_h1
    h1_ok = abs(s_star - 0.57685067796) < 1e-8
    eps_grid = [0.5, 0.1, 0.01] if quick else [0.5, 0.1, 0.01, 1e-3]
    cr_grid = [0, 10, 10**4] if quick else [0, 10, 10**4, 10**9]
    for eps in eps_grid:
        r_v = math.ceil(2.0 / eps)
        for c_r in cr_grid:
            a_const = 1.0 + (2.0 + r_v) * (s_star + eps / 2.0)
            l_x = max(
                200.0,
                4.0 * (a_const + 1.0) / eps,
                (4.0 / s_star)
                * math.log2(max(2.0, 32.0 * (k1_h1 + l1_h1 * c_r + r_v + 2.0))),
            )
            for mult in [1.0, 2.0, 10.0]:
                lx = mult * l_x
                if (s_star + eps) * lx < 1.0 + math.log2(lx + 2.0 + r_v):
                    h1_ok = False
                log2_tail = (
                    1.0
                    + math.log2(lx + 2.0 + r_v)
                    + math.log2(k1_h1 * (lx + math.log2(3.0)) + l1_h1 * c_r)
                    - (s_star + eps) * lx
                )
                if log2_tail >= 0.0 or (eps / 2.0) * lx <= a_const + 1.0:
                    h1_ok = False
    chk.check(
        'Clause (c3) L13495 H1-modulus threshold L_X(eps, c_r) across (eps, c_r) grid',
        h1_ok,
    )

    # 4. Clause (d): sweep wall checks
    d_terras = 3.0 / math.log(4.0 / 3.0)
    l_star = 1.0 / ((2.0 - alpha) * (1.0 - 1.0 / alpha))
    cyc_ok = 10.428 < d_terras < 10.429 and 6.528 < l_star < 6.529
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
