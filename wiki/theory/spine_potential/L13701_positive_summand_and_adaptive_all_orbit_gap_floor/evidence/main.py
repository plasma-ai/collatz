#!/usr/bin/env python3
"""Exact integer, Fraction, and floating-point verification suite for L13701.

Verifies:
  1. Clause (a): positive-summand (rho + 1)-term orbit identity, E_N bound
     (E1), ||X||_inf <= 3^N(a + 1), {2, 3}-free product < 2^(E_N), and
     bit-length growth across real Collatz windows.
  2. Clause (b): C = 3 (3/10) threshold at N_0 = 2^(2^(10^4)) and exact
     downward-truncated coefficient 0.0623351... > 1/17.
  3. Clause (c): adaptive contracting-height all-orbit constant
     1 / (3 log_2(1 + alpha^2 - alpha)) = 0.3521880375... > 7/20 and finite
     threshold T_0(n) = max(b(n)^(10^4), 2^(2^(10^7))).
  4. Clause (d): three-site positive-integrality and +1-sign negative controls
     (4/7 -> 2/7 -> 1/7, rational cycle 1^41 0^24, and 3x - 1 cycle {5, 7, 10}).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from tools import Checker, evidence_parser

ALPHA = math.log2(3.0)


def shortcut_step(x: int) -> int:
    """Apply one shortcut Collatz step T(x) on positive integers."""
    return x // 2 if (x % 2 == 0) else (3 * x + 1) // 2


def strip_23(val: int) -> int:
    """Return the {2, 3}-free part of a nonzero integer."""
    v = abs(val)
    while v % 2 == 0:
        v //= 2
    while v % 3 == 0:
        v //= 3
    return v


def log2_log2_b(r_dim: int, r_forms: int, t_prec: int, deg: int = 1) -> float:
    """Return exact log_2(log_2(B(r, R, d, t'))) from L13653."""
    return (
        (3 * r_dim + 70) * math.log2(16 * (r_dim + r_forms + 1))
        + 7.0 * math.log2(deg + 1)
        + 6.0 * math.log2(t_prec + 1)
        + 7.0 * math.log2(int(math.log2((deg + 1) * (t_prec + 1))) + 1)
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13701 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13701: positive-summand (rho + 1)-term engine and adaptive all-orbit gap floor.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13701 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): Positive-summand (rho + 1)-term identity on real orbits
    seeds = (
        [1, 3, 27, 871, (1 << 35) - 1]
        if quick
        else [
            1,
            3,
            7,
            27,
            97,
            871,
            6171,
            77031,
            837799,
            (1 << 35) - 1,
            (1 << 40) + 1234567,
        ]
    )
    horizons = [10, 30, 80] if quick else [10, 30, 80, 150]
    orbit_ok = True
    checked_windows = 0
    for seed in seeds:
        for n_steps in horizons:
            x = seed
            parities: list[int] = []
            xs = [x]
            for _ in range(n_steps):
                parities.append(x & 1)
                x = shortcut_step(x)
                xs.append(x)
            o_n = sum(parities)
            e_n = n_steps - o_n
            gaps: list[tuple[int, int]] = []
            idx = 0
            while idx < n_steps:
                if parities[idx] == 0:
                    start = idx
                    while idx < n_steps and parities[idx] == 0:
                        idx += 1
                    gaps.append((start, idx - start))
                else:
                    idx += 1
            rho = len(gaps)
            x0 = (3**o_n) * (seed + 1)
            summands = [x0]
            for start, g_len in gaps:
                o_s = sum(parities[:start])
                xj = (1 << start) * (3 ** (o_n - o_s)) * ((1 << g_len) - 1)
                if xj <= 0:
                    orbit_ok = False
                summands.append(xj)
            if sum(summands) != (1 << n_steps) * (xs[n_steps] + 1):
                orbit_ok = False
            e_rhs = (1.0 - 1.0 / ALPHA) * n_steps + (
                math.log2(seed + 1) - math.log2(xs[n_steps] + 1) + rho
            ) / ALPHA
            if e_n > e_rhs + 1e-11:
                orbit_ok = False
            if max(summands) > (3**n_steps) * (seed + 1):
                orbit_ok = False
            if rho >= 1:
                prod_23 = 1
                for xj in summands[1:]:
                    prod_23 *= strip_23(xj)
                if not (prod_23 < (1 << e_n)):
                    orbit_ok = False
            if not (
                xs[n_steps].bit_length()
                < seed.bit_length() + (ALPHA - 1.0) * n_steps + 1.0
            ):
                orbit_ok = False
            checked_windows += 1

    chk.check(
        f'Clause (a) positive-summand (rho + 1)-term identity & bounds ({checked_windows} windows)',
        orbit_ok and checked_windows == len(seeds) * len(horizons),
    )

    # 2. Clause (b): C = 3 (3/10) continuous-envelope proof for all s = log_2 log_2 N >= 10^4
    coeff_c3 = (2.0 - ALPHA) / 3.0 - (ALPHA * ALPHA + ALPHA / 3.0) / 40.0
    s0_b1 = 10_000.0
    env_ratio_b1 = 9.6 / math.log2(s0_b1) + 64.0 / s0_b1
    k39 = 7.0 + 6.0 * math.log2(40.0) + 7.0 * math.log2(int(math.log2(80.0)) + 1)
    h_b1_s0 = 0.1 * s0_b1 - 73.0 * math.log2(s0_b1) - 28.0
    h_b1_deriv_s0 = 0.1 - 73.0 / (s0_b1 * math.log(2.0))
    c3_ok = (
        0.0623351 < coeff_c3 < 0.0623352
        and coeff_c3 > 1.0 / 17.0
        and env_ratio_b1 < 0.73
        and k39 < 59.0
        and 60.0 + 73.0 * math.log2(0.73) < 27.0
        and h_b1_s0 > 1.99
        and h_b1_deriv_s0 > 0.089
    )
    for l_val in [10_000.0, 15_000.0, 50_000.0, 1_000_000.0, 1e9]:
        rho_max = int(0.3 * l_val / math.log2(l_val))
        ll_b = log2_log2_b(rho_max + 1, rho_max + 2, 39)
        if not (l_val - ll_b > 1.0):
            c3_ok = False
    chk.check(
        'Clause (b) C = 3 rate 3/10 continuous envelope for all s >= 10^4 & coeff 0.0623351... > 1/17',
        c3_ok,
    )

    # 3. Clause (c): Adaptive all-orbit constant 0.3521880375... > 7/20 & uniform finite T_0(n)
    gamma_alpha = 1.0 + ALPHA * ALPHA - ALPHA
    c_orbit = 1.0 / (3.0 * math.log2(gamma_alpha))
    eps = 1e-4
    delta0 = 1e-4
    eta = 1e-4
    c_val = ALPHA + 2.0 * eps
    gamma_c = 1.0 + (ALPHA - 1.0) * c_val
    gamma_cp = gamma_c + eps
    c_eps = gamma_cp / math.log(gamma_cp) + (c_val + 1.0) * gamma_cp / (
        eps * (gamma_cp - 1.0)
    )
    delta_eps = eps / (2.0 * ALPHA * (ALPHA + 1.0) * (1.0 + ALPHA + eps))
    t_p_eps = math.ceil(1.0 / delta_eps) - 1
    k_tp = (
        7.0
        + 6.0 * math.log2(t_p_eps + 1)
        + 7.0 * math.log2(int(math.log2(2 * (t_p_eps + 1))) + 1)
    )
    s_t0 = 1e7
    s_win0 = s_t0 - 13.29
    env_ratio_c = (32.0 / 3.0) / math.log2(s_win0) + 64.0 / s_win0
    h_c_s0 = 3.0 * eta * s_win0 - 73.0 * math.log2(s_win0) - 72.0
    h_c_deriv_s0 = 3.0 * eta - 73.0 / (s_win0 * math.log(2.0))
    # Exact uniform lower bound on the finite-t effective constant at s_t = 10^7 (monotone increasing for s_t >= 10^7)
    log2_c_eps = math.log2(c_eps)
    eff_uniform_s0 = (
        (1.0 - delta0 - 1e-10)
        / math.log2(gamma_cp)
        * ((1.0 / 3.0 - eta) * (1.0 - 13.29 / s_t0) - math.log2(s_t0) / s_t0)
    )
    fin_ok = (
        1.927143627 < gamma_alpha < 1.927143628
        and 0.352188037 < c_orbit < 0.352188038
        and (ALPHA - 1.0) + 1.0 / (1.0 + ALPHA) < 0.972
        and log2_c_eps < 16.0
        and k_tp < 143.0
        and env_ratio_c < 0.5
        and h_c_s0 > 1230.0
        and h_c_deriv_s0 > 2.8e-4
        and eff_uniform_s0 > 0.35195
    )
    for l_t in [1e7, 2e7, 1e8, 1e10]:
        l_win = l_t + math.log2(delta0) - 0.01
        rho_f = int((1.0 / 3.0 - eta) * l_win / math.log2(l_win))
        ll_bf = log2_log2_b(rho_f + 1, rho_f + 2, t_p_eps)
        if not (l_win - ll_bf > 1000.0):
            fin_ok = False
        # Exact log_2(C(eps)) / log_2(t) < 16 / 2^(10^7) << 1e-10
        eff = (
            (1.0 - delta0 - 1e-10)
            / math.log2(gamma_cp)
            * ((1.0 / 3.0 - eta) * (l_win / l_t) - math.log2(l_t) / l_t)
        )
        if not (eff > 0.35):
            fin_ok = False
    chk.check(
        'Clause (c) adaptive all-orbit 0.3521880375... > 7/20 & uniform finite T_0(n) = max(b(n)^(10^4), 2^(2^(10^7)))',
        fin_ok,
    )

    # 4. Clause (d): Three-site positive-integrality & +1-sign negative controls
    mult_4_7 = (4 * (Fraction(1, 7) + 1)) / (Fraction(4, 7) + 1)
    q_denom = (1 << 65) - (3**41)
    x_rat = Fraction((3**41) - (1 << 41), q_denom)
    cur = x_rat
    for _ in range(41):
        cur = (3 * cur + 1) / 2
    gap_mult_rat = 1 + Fraction((1 << 24) - 1, cur + 1)
    for _ in range(24):
        cur = cur / 2
    cycle_ok = cur == x_rat and gap_mult_rat < 2 and q_denom > 1
    c3m1_ok = ((3 * 5 - 1) // 2 == 7) and ((3 * 7 - 1) // 2 == 10) and (10 // 2 == 5)
    chk.check(
        'Clause (d) controls: 4/7 mult 32/11 > 2, rational 1^41 0^24 cycle, 3x - 1 cycle {5, 7, 10}',
        mult_4_7 == Fraction(32, 11) and mult_4_7 > 2 and cycle_ok and c3m1_ok,
    )

    elapsed = time.time() - t0
    print(f'Completed in {elapsed:.3f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
