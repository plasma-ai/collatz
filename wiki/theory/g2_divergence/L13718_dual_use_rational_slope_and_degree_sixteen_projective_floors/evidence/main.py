#!/usr/bin/env python3
"""Exact rational and 140-dps mpmath.iv verification for L13718.

Verifies:
  1. Clause (a): dual-use quadratic Pade 1/m numerator > 0.22, cascade
     0.2074 -> 0.2185 -> 0.21917 -> 0.21921, discrete floor checks,
     and 140-dps enclosure of alpha*(2 - alpha)/3.
  2. Clause (b): degree-16 10-contact Hasse-derivative pigeonhole and
     specialization (> 0.30005), Hensel margin across e = 2..16,
     per-degree density saving > 0.000369, and 140-dps 1/(2*alpha).
  3. Clause (c): exact 3-adic odd-step halving and shifted-grid floor
     > 0.3025.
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

def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs is strictly greater than interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]

def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs is strictly less than interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]

def main(argv: list[str] | None = None) -> int:
    """Run the L13718 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13718: dual-use rational slope, degree-16 projective floor, and 3-adic halving.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13718 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    alpha_iv = iv.log(3) / iv.log(2)

    # 1. Clause (a): unrestricted dual-use quadratic cascade
    k_bud = Fraction(55, 100)
    b_val = Fraction(1584963, 1000000)
    a0_val = Fraction(1584960, 1000000)
    d0_val = Fraction(584960, 1000000)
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

    x1 = quad_step_inf(Fraction(2074, 10000))
    x2 = quad_step_inf(Fraction(2185, 10000))
    x3 = quad_step_inf(Fraction(21917, 100000))

    discrete_ok = True
    for m_val in (100, 200, 500, 1000, 10000):
        x_cur = Fraction(21917, 100000)
        ell = int((m_val * x_cur - c_val) // b_val)
        t_val = int((lam * (m_val - ell - 1) - 2 * ell - 2) // 1) + 1
        rhs = (
            Fraction(1)
            + Fraction(t_val, m_val)
            - b_val * Fraction(t_val + ell, m_val)
            - (k_bud + Fraction(2, 1000)) / m_val
        ) / 2
        if rhs <= Fraction(21921, 100000):
            discrete_ok = False

    fp_iv = alpha_iv * (2 - alpha_iv) / 3
    fp_lo = iv.mpf('0.21927295758335045129')
    fp_hi = iv.mpf('0.21927295758335045130')

    chk.check(
        'Clause (a): 1/m num > 0.22, cascade > 0.21921, discrete m >= 100, fp = 0.21927295758335045129...',
        iv_lt(iv.mpf(str(float(a0_val))), alpha_iv)
        and iv_gt(iv.mpf(str(float(b_val))), alpha_iv)
        and c1 > 0
        and num_1_m > Fraction(22, 100)
        and x1 > Fraction(2185, 10000)
        and x2 > Fraction(21917, 100000)
        and x3 > Fraction(21921, 100000)
        and discrete_ok
        and iv_gt(fp_iv, fp_lo)
        and iv_lt(fp_iv, fp_hi),
    )

    # 2. Clause (b): degree-16 10-contact Hasse-derivative Pade & Hensel density
    kappa = Fraction(472, 10000)
    d_cut = Fraction(328, 100)
    lhs_pig = 17 * d_cut * kappa
    rhs_pig = sum(
        (10 - i) * (kappa + (16 - i) * Fraction(5, 100000) + Fraction(1, 10000000))
        for i in range(10)
    )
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
        'Clause (b): deg-16 pigeonhole, spec > 0.30005, Hensel e=2..16, saving > 0.000369, 1/(2a) = 0.31546487678572871854...',
        lhs_pig > rhs_pig
        and spec_slope > Fraction(30005, 100000)
        and saving_per_deg > Fraction(369, 1000000)
        and lagrange_ok
        and sylv_ok
        and hensel_ok
        and iv_gt(deg_lim_iv, deg_lo)
        and iv_lt(deg_lim_iv, deg_hi),
    )

    # 3. Clause (c): exact 3-adic odd-step halving and shifted-grid floor
    halving_ok = True
    checked_pairs = 0
    for q_val in (9, 27, 45, 81, 135, 243, 375):
        for a_val in range(1, 200, 2):
            if math.gcd(a_val, q_val) != 1:
                continue
            checked_pairs += 1
            nxt = Fraction(3 * a_val + q_val, 2 * q_val)
            if nxt.numerator + nxt.denominator != (a_val + q_val) // 2:
                halving_ok = False
            if v3_int(q_val) >= 2 and v3_int(nxt.denominator) != v3_int(q_val) - 1:
                halving_ok = False

    c3_slope = Fraction(2074, 10000) + Fraction(7926, 10000) * Fraction(3, 25)
    chk.check(
        f'Clause (c): exact 3-adic halving ({checked_pairs} pairs) and shifted floor {float(c3_slope):.6f} > 0.3025',
        halving_ok and checked_pairs > 100 and c3_slope > Fraction(3025, 10000),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
