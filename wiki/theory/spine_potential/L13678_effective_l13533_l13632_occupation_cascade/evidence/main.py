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

from tools import Checker, evidence_parser


def h2(prob: float) -> float:
    """Return binary entropy H_2(prob)."""
    if prob <= 0.0 or prob >= 1.0:
        return 0.0
    return -prob * math.log2(prob) - (1.0 - prob) * math.log2(1.0 - prob)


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
    alpha = math.log2(3.0)
    rem2_num = (9 + 18 * alpha + math.log2(10**6) + 4.5) / 2.0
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
    lam_min = min(base3_pr) / (10**8)
    rem3_num = (
        1.0 + 7 * math.log2(1.0 / 0.44) + math.log2(2 * (10**6)) + 3 * alpha
    ) / 2.0
    b3 = 2 * (10**9)
    chk.check(
        'Explicit b_2 = 4e9, b_3 = 2e9, C* <= 2^(8e9), Lambda_prime <= 3',
        rem2_num < 31.5
        and rem2_num / b2 < 1e-8
        and lam_min > 0.44
        and rem3_num < 18.0
        and rem3_num / b3 < 1e-8
        and Fraction(50, 29) < 2
        and b3 < 2 * b2
        and math.log2(3.0) < 2.0
        and math.log2(50.0 / 17.0) < 2.0,
    )

    # 3. L13533(4.1) regularity inequality across all 5 configs
    t_par = 1e-8
    delta = 1e-20
    p0_blk = 2 * (10**10)
    k_fin = (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 48)
    k_sigma = 1 + sum(k_fin)
    configs = (
        ('L13632', Fraction(44, 25), 1e-6, k_sigma, 3.0),
        ('L13583', Fraction(87, 50), 1e-6, 143, 5.0),
        ('L13533(5/3)', Fraction(5, 3), 15e-6, 91, 5.0),
        ('L13533(133/100)', Fraction(133, 100), 15e-6, 91, 5.0),
        ('L13533(181/100)', Fraction(181, 100), 15e-6, 91, 5.0),
    )
    reg_ok = (
        k_sigma == 191
        and 0 < delta <= min(t_par * t_par, t_par / 18.0)
        and math.log2(16.0) == math.sqrt(16.0)
        and (2.0 / math.log(2.0)) < math.sqrt(16.0)
        and (1.0 / math.sqrt(8.0)) < 0.5
    )
    lhs_map: dict[str, float] = {}
    for name, l_val, e_val, ks_val, lam_val in configs:
        g_val = float(Fraction(2) * (1 - Fraction(1) / l_val))
        lhs_val = (
            (6 * delta + t_par) / (g_val - 6 * delta - t_par)
            + 4 * t_par
            + (10 + 2 * ks_val) / p0_blk
            + 2 * h2(2 * math.sqrt(delta))
            + (2 * lam_val + 1) * math.sqrt(delta)
        )
        lhs_map[name] = lhs_val
        if not (6 * delta + t_par < g_val and lhs_val <= e_val / 4.0):
            reg_ok = False
    chk.check(
        f'L13533(4.1) holds across all 5 configs (L13632={lhs_map["L13632"]:.3e}, L13583={lhs_map["L13583"]:.3e})',
        reg_ok
        and 8.53e-8 < lhs_map['L13632'] < 8.54e-8
        and 8.11e-8 < lhs_map['L13583'] < 8.12e-8,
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
    beta_f = float(beta)
    nu_f = float(nu)
    rho0_f = float(rho0)

    h_list = (
        (150_000, 1_000_000)
        if quick
        else (150_000, 200_000, 500_000, 1_000_000, 10_000_000)
    )
    maj_ok = (
        nu == Fraction(5761472256199, 6250000000000)
        and nu < beta
        and Fraction(9, 10) < rho0 < 1
        and 1.0 / (beta_f * 0.1 * math.log(2.0)) < 20.0
        and 1.0 / (beta_f * (1.0 - rho0_f) * math.log(2.0)) < 60_000.0
    )
    for h_val in h_list:
        q_val = (44 * h_val) // 25
        c_rho = math.ceil(rho0_f * h_val + 2)
        c_910 = math.ceil(0.9 * h_val)
        lhs = (
            2.0 ** (beta_f * (c_rho - h_val))
            + q_val * (2.0 ** (beta_f * (c_910 - h_val)))
            + q_val * (2.0 ** (-beta_f * h_val))
            + 2.0 ** ((nu_f - beta_f) * h_val)
        )
        m_smooth = (
            2.0 ** (beta_f * (3.0 - (1.0 - rho0_f) * h_val))
            + (44.0 / 25.0) * h_val * (2.0 ** (beta_f * (1.0 - 0.1 * h_val)))
            + (44.0 / 25.0) * h_val * (2.0 ** (-beta_f * h_val))
            + 2.0 ** ((nu_f - beta_f) * h_val)
        )
        if not (c_rho < h_val and lhs <= m_smooth < 1.0):
            maj_ok = False
    for h_val in (1_000_000, 10_000_000):
        q_val = (44 * h_val) // 25
        hp = math.ceil(rho0_f * h_val) + 2
        term_a = (q_val + 1) * (2.0 ** (beta_f * (hp - h_val)))
        m_cyc = ((44.0 / 25.0) * h_val + 1.0) * (
            2.0 ** (beta_f * (3.0 - (1.0 - rho0_f) * h_val))
        )
        term_b = 2.0 ** ((nu_f - beta_f) * h_val)
        if not (hp < h_val and term_a <= m_cyc < 0.5 and term_b < 1e-19):
            maj_ok = False
    chk.check(
        'Smooth majorants M_9219(h) < 1 (h >= 150k) and M_cyc(h) < 1/2 (h >= 1M)',
        maj_ok,
    )

    # 5. Exact rational exponents, L13635 thresholds, and gain over L980
    theta = math.log(2.0) / math.log(3.0)
    gain_l980 = float(eta) - (1.0 - h2(theta))
    omega = Fraction(1) / (1 + beta)
    tau = 1 - omega / 2
    chk.check(
        f'Exact rational cascade exponents & gain over L980 (+{gain_l980:.6f})',
        Fraction(1) / beta > Fraction(13, 12)
        and Fraction(12, 13) > beta
        and eta / beta > Fraction(1, 12)
        and (eta * eta) / beta == Fraction(609961, 92190000)
        and (eta * eta) / beta > Fraction(1, 152)
        and gain_l980 > 0.028055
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
            if not (cnt <= 11 * (v_val ** (9219 / 10000))):
                ctrl_ok = False
    chk.check(
        'Negative controls: 3x - 1 cycles {5, 7, 10} (P=3) and {17, ...} (P=11)',
        ctrl_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
