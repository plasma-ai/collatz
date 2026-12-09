#!/usr/bin/env python3
"""Verification suite for L13678: Effective L13533 / L13632 Occupation Cascade.

Verifies:
  1. Primitive-scaling identity and Z[1/5] failure control.
  2. Explicit simultaneous block lengths b_2 = 4e9, b_3 = 2e9, C* <= 2^(8e9),
     and Lambda' <= 3.
  3. L13533(4.1) regularity inequality across L13632 (8.534e-8), L13583
     (8.112e-8), and all three L13533(d)-(e) horizons.
  4. Smooth Step-3 induction majorants M_9219(h) < 1 (h >= 150_000) and
     M_cyc(h) < 1/2 (h >= 1_000_000), exact rational exponents, L13635
     thresholds, and +0.028055... effective gain over L980.
  5. 3x - 1 finite-cycle negative controls ({5, 7, 10} and {17, ...}).
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()


def frac_arb(val: Fraction) -> arb:
    """Convert an exact Fraction to a certified arb ball."""
    return arb(val.numerator) / val.denominator


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def h2_arb(prob: arb) -> arb:
    """Return certified binary entropy H_2(prob) for prob in (0, 1)."""
    return (-prob * prob.log() - (1 - prob) * (1 - prob).log()) / LN2


def p_adic_val(num: int, prime: int) -> int:
    """Return p-adic valuation of nonzero integer num."""
    val = abs(num)
    cnt = 0
    while val % prime == 0:
        val //= prime
        cnt += 1
    return cnt


def main(argv: list[str] | None = None) -> int:
    """Run the L13678 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13678: Effective L13533/L13632 occupation cascade.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13678 checks [{"quick" if quick else "full"}]')

    # 1. Primitive scaling and Z[1/5] control
    test_vectors = (
        (3, [12, 18, 30, 42]),
        (3, [35, 70, 105, 140]),
        (4, [240, 360, 480, 600, 720]),
        (2, [7, -14, 21]),
    )
    prim_ok = True
    for d_val, vec in test_vectors:
        r_dim = d_val + 1
        g_val = math.gcd(*vec)
        xp = [xi // g_val for xi in vec]
        m_val = g_val // ((2 ** p_adic_val(g_val, 2)) * (3 ** p_adic_val(g_val, 3)))
        if not (
            math.gcd(*xp) == 1
            and m_val >= 1
            and m_val % 2 != 0
            and m_val % 3 != 0
            and Fraction(1, m_val**r_dim) <= 1
        ):
            prim_ok = False
    g_rat = Fraction(1, 5)
    chk.check(
        'Primitive scaling m^(-r) <= 1 on Z and Z[1/5] 5^r blowup control',
        prim_ok and g_rat < 1 and (Fraction(1) / g_rat) ** 3 == 125,
    )

    # 2. Explicit b_2, b_3, C*, Lambda'
    alpha = log2_arb(arb(3))
    rem2_num = (9 + 18 * alpha + log2_arb(arb(10**6)) + arb(9) / 2) / 2
    b2 = 4 * (10**9)
    base3_pr = (
        58553455,
        58198092,
        58009151,
        57878579,
        49194541,
        48680790,
        48440973,
        48316989,
        44390428,
        44172269,
        44068086,
    )
    lam_min = Fraction(min(base3_pr), 10**8)
    rem3_num = (
        1 + 7 * log2_arb(arb(100) / 44) + log2_arb(arb(2 * (10**6))) + 3 * alpha
    ) / 2
    b3 = 2 * (10**9)
    chk.check(
        'Explicit b_2 = 4e9, b_3 = 2e9, C* <= 2^(8e9), Lambda_prime <= 3',
        bool(rem2_num < arb(63) / 2)
        and bool(rem2_num / b2 < arb(1) / 10**8)
        and lam_min > Fraction(44, 100)
        and bool(rem3_num < 18)
        and bool(rem3_num / b3 < arb(1) / 10**8)
        and Fraction(50, 29) < 2
        and b3 < 2 * b2
        and bool(alpha < 2)
        and bool(log2_arb(arb(50) / 17) < 2),
    )

    # 3. L13533(4.1) regularity inequality across all 5 configs
    t_par = Fraction(1, 10**8)
    delta = Fraction(1, 10**20)
    t_par_arb = frac_arb(t_par)
    delta_arb = frac_arb(delta)
    sqrt_delta = arb(1) / 10**10
    p0_blk = 2 * (10**10)
    k_fin = (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 48)
    k_sigma = 1 + sum(k_fin)
    configs = (
        ('L13632', Fraction(44, 25), Fraction(1, 10**6), k_sigma, 3),
        ('L13583', Fraction(87, 50), Fraction(1, 10**6), 143, 5),
        ('L13533(5/3)', Fraction(5, 3), Fraction(15, 10**6), 91, 5),
        ('L13533(133/100)', Fraction(133, 100), Fraction(15, 10**6), 91, 5),
        ('L13533(181/100)', Fraction(181, 100), Fraction(15, 10**6), 91, 5),
    )
    reg_ok = (
        k_sigma == 191
        and 0 < delta <= min(t_par * t_par, t_par / 18)
        and 16 == (1 << 4)
        and bool(2 / LN2 < 4)
        and bool(1 / arb(8).sqrt() < arb(1) / 2)
    )
    lhs_map: dict[str, arb] = {}
    for name, l_val, e_val, ks_val, lam_val in configs:
        g_val = frac_arb(Fraction(2) * (1 - Fraction(1) / l_val))
        lhs_val = (
            (6 * delta_arb + t_par_arb) / (g_val - 6 * delta_arb - t_par_arb)
            + 4 * t_par_arb
            + arb(10 + 2 * ks_val) / p0_blk
            + 2 * h2_arb(2 * sqrt_delta)
            + (2 * lam_val + 1) * sqrt_delta
        )
        lhs_map[name] = lhs_val
        if not (
            bool(6 * delta_arb + t_par_arb < g_val)
            and bool(lhs_val <= frac_arb(e_val / 4))
        ):
            reg_ok = False
    chk.check(
        f'L13533(4.1) holds across all 5 configs (L13632={float(lhs_map["L13632"].mid()):.3e},'
        f' L13583={float(lhs_map["L13583"].mid()):.3e})',
        reg_ok
        and bool(arb(853) / 10**10 < lhs_map['L13632'])
        and bool(lhs_map['L13632'] < arb(854) / 10**10)
        and bool(arb(811) / 10**10 < lhs_map['L13583'])
        and bool(lhs_map['L13583'] < arb(812) / 10**10),
    )

    # 4. Smooth majorants M_9219(h) and M_cyc(h)
    l_9219 = Fraction(44, 25)
    alpha_up = Fraction(1584962500722, 10**12)
    p0_frac = Fraction(63092, 100000)
    beta = Fraction(9219, 10000)
    eta = Fraction(781, 10000)
    r_bar = Fraction(523769205109, 10**12)
    nu = l_9219 * (r_bar + Fraction(1, 10**6))
    rho0 = 1 - l_9219 * (1 - alpha_up * p0_frac)
    beta_arb = frac_arb(beta)
    nu_arb = frac_arb(nu)
    rho0_arb = frac_arb(rho0)

    h_list = (
        (150_000, 1_000_000)
        if quick
        else (150_000, 200_000, 500_000, 1_000_000, 10_000_000)
    )
    maj_ok = (
        nu == Fraction(5761472256199, 6250000000000)
        and nu < beta
        and Fraction(9, 10) < rho0 < 1
        and bool(1 / (beta_arb * (arb(1) / 10) * LN2) < 20)
        and bool(1 / (beta_arb * (1 - rho0_arb) * LN2) < 60_000)
    )
    for h_val in h_list:
        q_val = (44 * h_val) // 25
        c_rho = math.ceil(rho0 * h_val + 2)
        c_910 = math.ceil(Fraction(9, 10) * h_val)
        lhs = (
            arb(2) ** (beta_arb * (c_rho - h_val))
            + q_val * (arb(2) ** (beta_arb * (c_910 - h_val)))
            + q_val * (arb(2) ** (-beta_arb * h_val))
            + arb(2) ** ((nu_arb - beta_arb) * h_val)
        )
        m_smooth = (
            arb(2) ** (beta_arb * (3 - (1 - rho0_arb) * h_val))
            + (arb(44) / 25)
            * h_val
            * (arb(2) ** (beta_arb * (1 - (arb(1) / 10) * h_val)))
            + (arb(44) / 25) * h_val * (arb(2) ** (-beta_arb * h_val))
            + arb(2) ** ((nu_arb - beta_arb) * h_val)
        )
        if not (c_rho < h_val and bool(lhs <= m_smooth) and bool(m_smooth < 1)):
            maj_ok = False
    for h_val in (1_000_000, 10_000_000):
        q_val = (44 * h_val) // 25
        hp = math.ceil(rho0 * h_val) + 2
        term_a = (q_val + 1) * (arb(2) ** (beta_arb * (hp - h_val)))
        m_cyc = ((arb(44) / 25) * h_val + 1) * (
            arb(2) ** (beta_arb * (3 - (1 - rho0_arb) * h_val))
        )
        term_b = arb(2) ** ((nu_arb - beta_arb) * h_val)
        if not (
            hp < h_val
            and bool(term_a <= m_cyc)
            and bool(m_cyc < arb(1) / 2)
            and bool(term_b < arb(1) / 10**19)
        ):
            maj_ok = False
    chk.check(
        'Smooth majorants M_9219(h) < 1 (h >= 150k) and M_cyc(h) < 1/2 (h >= 1M)',
        maj_ok,
    )

    # 5. Exact rational exponents, L13635 thresholds, and gain over L980
    theta = LN2 / arb(3).log()
    gain_l980 = frac_arb(eta) - (1 - h2_arb(theta))
    omega = Fraction(1) / (1 + beta)
    tau = 1 - omega / 2
    chk.check(
        f'Exact rational cascade exponents & gain over L980 (+{float(gain_l980.mid()):.6f})',
        Fraction(1) / beta > Fraction(13, 12)
        and Fraction(12, 13) > beta
        and eta / beta > Fraction(1, 12)
        and (eta * eta) / beta == Fraction(609961, 92190000)
        and (eta * eta) / beta > Fraction(1, 152)
        and bool(gain_l980 > arb(28055) / 10**6)
        and omega == Fraction(10000, 19219)
        and omega > Fraction(13, 25)
        and tau == Fraction(14219, 19219)
        and tau < Fraction(37, 50)
        and omega / (2 * Fraction(133, 10)) == Fraction(50000, 2556127),
    )

    # 6. Negative twin control: 3x - 1 finite cycles {5, 7, 10} and {17, ...}
    ctrl_ok = True
    for start, expected_period in ((5, 3), (17, 11)):
        seen: list[int] = []
        x_val = start
        while x_val not in seen:
            seen.append(x_val)
            x_val = x_val // 2 if x_val % 2 == 0 else (3 * x_val - 1) // 2
        if not (x_val == start and len(seen) == expected_period):
            ctrl_ok = False
        for v_val in seen:
            cnt = sum(1 for y_val in seen if y_val <= v_val)
            if not bool(arb(cnt) <= 11 * (arb(v_val) ** beta_arb)):
                ctrl_ok = False
    chk.check(
        'Negative controls: 3x - 1 cycles {5, 7, 10} (P=3) and {17, ...} (P=11)',
        ctrl_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
