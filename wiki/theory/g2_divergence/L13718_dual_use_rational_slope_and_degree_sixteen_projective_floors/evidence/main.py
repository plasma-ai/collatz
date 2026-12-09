#!/usr/bin/env python3
"""Exact rational and 140-dps mpmath.iv verification for L13718.

Verifies:
  1. Seed Lemma: linear finite-grid floor > 0.2074 for all even m' >= 88,
     N' >= 2^999, plus odd-denominator orbit controls (incl. 3 | q).
  2. Clause (a): dual-use quadratic Pade 1/m numerator > 0.22, cascade
     0.2074 -> 0.2185 -> 0.21917 -> 0.21921, discrete floor checks across
     all 3 cascade steps, and 140-dps enclosure of alpha*(2 - alpha)/3.
  3. Clause (b): degree-16 10-contact Hasse-derivative pigeonhole and
     specialization (> 0.30005), Hensel margin across e = 2..16,
     per-degree density saving > 0.000369, and 140-dps 1/(2*alpha).
  4. Clause (c): exact 3-adic odd-step halving (incl. v_3(q) = 1 and >= 2)
     and shifted-grid floor > 0.3025.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 140


def v3_int(val: int) -> int:
    """Return 3-adic valuation of a nonzero integer."""
    tmp = abs(val)
    cnt = 0
    while tmp > 0 and tmp % 3 == 0:
        cnt += 1
        tmp //= 3
    return cnt


def iv_rat(frac: Fraction) -> Any:
    """Convert exact Fraction to an interval without float intermediate."""
    return iv.mpf(frac.numerator) / iv.mpf(frac.denominator)


def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs is strictly greater than interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]


def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs is strictly less than interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]


def shortcut_step(x_val: Fraction) -> Fraction:
    """One shortcut Collatz step on an odd-denominator rational."""
    return (3 * x_val + 1) / 2 if x_val.numerator % 2 else x_val / 2


def main(argv: list[str] | None = None) -> int:
    """Run the L13718 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13718: seed linear floor, dual-use slope, degree-16 projective floor, and 3-adic halving.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13718 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    alpha_iv = iv.log(3) / iv.log(2)
    b_val = Fraction(1584963, 1000000)
    a0_val = Fraction(1584960, 1000000)
    d0_val = Fraction(584960, 1000000)

    # 1. Seed Lemma: linear finite-grid floor > 0.2074 for even m' >= 88
    log2_j_over_h_ub = 2 * b_val / 65536 + (b_val + 1) / (1 << 20) + Fraction(10, 10**9)
    seed_slope = (
        Fraction(1)
        - Fraction(317, 200) * Fraction(12501, 25000)
        - (Fraction(1, 4) + Fraction(2, 88)) / 13000
        - Fraction(5, 1 << 999)
    )
    controls_ok = True
    # Odd-denominator all-odd prefix controls (incl. 3 | q) and a = 2^N - 2
    for q_ctrl in (27, 125, 375):
        p_ctrl = 1 << 60
        x_ctrl = Fraction(p_ctrl - q_ctrl, q_ctrl)
        if x_ctrl.denominator != q_ctrl:
            controls_ok = False
        for _ in range(60):
            if x_ctrl.numerator % 2 != 1:
                controls_ok = False
            x_ctrl = shortcut_step(x_ctrl)
    # Boundary case a = 2^N - 2, q = 1 (single even step at 0, S = 1)
    x_pow = Fraction((1 << 40) - 2, 1)
    if x_pow.numerator % 2 != 0:
        controls_ok = False
    x_pow = shortcut_step(x_pow)
    for _ in range(39):
        if x_pow.numerator % 2 != 1:
            controls_ok = False
        x_pow = shortcut_step(x_pow)

    chk.check(
        'Seed Lemma: log_2 J/h < 1/13000, tail < delta, slope > 0.2074 (m >= 88), orbit controls',
        iv_lt(iv_rat(a0_val), alpha_iv)
        and iv_gt(iv_rat(b_val), alpha_iv)
        and log2_j_over_h_ub < Fraction(1, 13000)
        and Fraction(6251, 13000) < d0_val
        and seed_slope > Fraction(2074, 10000)
        and controls_ok,
    )

    # 2. Clause (a): unrestricted dual-use quadratic cascade
    k_bud = Fraction(55, 100)
    lam = Fraction(1) + Fraction(12, 100000) / k_bud
    c_val = (k_bud + Fraction(3, 1000)) * (Fraction(1) + b_val / d0_val)
    c1 = (b_val - 1) * (lam + 2) - b_val
    num_1_m = (
        (b_val - 1) * (lam + 1)
        - k_bud
        - Fraction(2, 1000)
        - c1 * (Fraction(1) + c_val / b_val)
    )

    def quad_step_inf(x_inc: Fraction) -> Fraction:
        return (Fraction(1) - (b_val - 1) * lam + (c1 / b_val) * x_inc) / 2

    cascade_pairs = (
        (Fraction(2074, 10000), Fraction(2185, 10000)),
        (Fraction(2185, 10000), Fraction(21917, 100000)),
        (Fraction(21917, 100000), Fraction(21921, 100000)),
    )
    inf_ok = all(quad_step_inf(x_in) > y_out for x_in, y_out in cascade_pairs)

    discrete_ok = True
    for x_in, y_out in cascade_pairs:
        for m_val in (100, 200, 500, 1000, 10000):
            ell = int((m_val * x_in - c_val) // b_val)
            t_val = int((lam * (m_val - ell - 1) - 2 * ell - 2) // 1) + 1
            d_val = t_val + ell
            if not (1 <= ell < t_val < d_val < m_val):
                discrete_ok = False
            # Pigeonhole surplus: (t + 2 ell + 2) K > (m - ell - 1)(K + 0.00012)
            if (t_val + 2 * ell + 2) * k_bud <= (m_val - ell - 1) * (
                k_bud + Fraction(12, 100000)
            ):
                discrete_ok = False
            rhs = (
                Fraction(1)
                + Fraction(t_val, m_val)
                - b_val * Fraction(d_val, m_val)
                - (k_bud + Fraction(2, 1000)) / m_val
            ) / 2
            if rhs <= y_out:
                discrete_ok = False

    fp_iv = alpha_iv * (2 - alpha_iv) / 3
    fp_lo = iv.mpf('0.21927295758335045129')
    fp_hi = iv.mpf('0.21927295758335045130')

    chk.check(
        'Clause (a): 1/m num > 0.22, 3-step cascade > 0.21921, discrete m >= 100, fp = 0.21927295758335045129...',
        c1 > 0
        and num_1_m > Fraction(22, 100)
        and inf_ok
        and discrete_ok
        and iv_gt(fp_iv, fp_lo)
        and iv_lt(fp_iv, fp_hi),
    )

    # 3. Clause (b): degree-16 10-contact Hasse-derivative Pade & Hensel density
    kappa = Fraction(472, 10000)
    d_cut = Fraction(328, 100)
    lhs_pig = 17 * d_cut * kappa
    rhs_pig = sum(
        (10 - i) * (kappa + (16 - i) * Fraction(5, 100000) + Fraction(1, 10000000))
        for i in range(10)
    )
    ms_log_ub = 2 * b_val / 65536 + b_val / (1 << 20) + 4 * b_val / (10**9)
    cost_g = kappa + 16 * (1 + b_val) * (Fraction(1, 65536) + Fraction(1, 10**9))
    spec_slope = (Fraction(10) - b_val * d_cut - Fraction(48, 100000)) / 16
    g_coeff = Fraction(4785, 100000)
    saving_per_deg = a0_val / 16 - (Fraction(2) + Fraction(1, 16)) * g_coeff

    lagrange_ok = 17 * 17 * (32**16) * (33**16) < (1 << 180)
    sylv_ok = all(
        2 * math.factorial(2 * e - 2) * (e**e) < (1 << 180) for e in range(2, 17)
    )
    h_min = 10**9
    hensel_ok = True
    for e_deg in range(2, 17):
        n_e_lb = Fraction(e_deg, 16) * (h_min - 1 - g_coeff * h_min / a0_val)
        v3_disc_ub = (
            Fraction(180) + (2 * e_deg - 2) * (g_coeff * h_min + 180)
        ) / a0_val
        if n_e_lb - v3_disc_ub <= 10**7:
            hensel_ok = False

    deg_lim_iv = 1 / (2 * alpha_iv)
    deg_lo = iv.mpf('0.31546487678572871854')
    deg_hi = iv.mpf('0.31546487678572871855')

    chk.check(
        'Clause (b): l1-norm bound, deg-16 pigeonhole, spec > 0.30005, Hensel e=2..16, saving > 0.000369, 1/(2a)',
        ms_log_ub < Fraction(5, 100000)
        and cost_g + Fraction(16, 10**9) < g_coeff
        and cost_g + Fraction(1, 1 << 20) + Fraction(43, 10**9) < Fraction(48, 1000)
        and lhs_pig > rhs_pig
        and spec_slope > Fraction(30005, 100000)
        and saving_per_deg > Fraction(369, 1000000)
        and lagrange_ok
        and sylv_ok
        and hensel_ok
        and iv_gt(deg_lim_iv, deg_lo)
        and iv_lt(deg_lim_iv, deg_hi),
    )

    # 4. Clause (c): exact 3-adic odd-step halving and shifted-grid floor
    halving_ok = True
    checked_pairs = 0
    for q_val in (3, 9, 15, 27, 45, 81, 135, 243, 375):
        for a_val in range(1, 200, 2):
            if math.gcd(a_val, q_val) != 1:
                continue
            checked_pairs += 1
            nxt = shortcut_step(Fraction(a_val, q_val))
            if nxt.numerator + nxt.denominator != (a_val + q_val) // 2:
                halving_ok = False
            if v3_int(nxt.denominator) != v3_int(q_val) - 1:
                halving_ok = False

    c3_slope = (
        Fraction(2074, 10000)
        + Fraction(7926, 10000) * Fraction(3, 25)
        - Fraction(1, 100 * (1 << 20))
        - Fraction(2, 1 << 1000)
    )
    chk.check(
        f'Clause (c): exact 3-adic halving ({checked_pairs} pairs incl. v_3=1) and shifted floor {float(c3_slope):.6f} > 0.3025',
        halving_ok and checked_pairs > 200 and c3_slope > Fraction(3025, 10000),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
