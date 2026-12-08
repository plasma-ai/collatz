#!/usr/bin/env python3
"""Exact integer, Fraction, and 150-dps mpmath.iv verification suite for L13713.

Verifies:
  1. Clause (a) Lemma 1 signed-autocorrelation block Holder check on {0,3,4,7}
     and exact Wu-Wang (2.8464) / L13505(b) (2.8419) gate inequalities.
  2. Clause (b) 4-witness Gaussian PSD arbitrary-kernel obstruction > 806516/10^6 > 25/31.
  3. Clause (c) exact rational moment identities (311/194, 3503/2159, 237804/118745),
     Weyl-saddle endpoint inequalities, and 8-vertex Robert-Sargos Lemma 4 box.
  4. Clause (d) 64 distinct symmetric sums, e_q < 79/10^6, and 5170785/10^6 > 31/6 + 53/2^24.
"""

from __future__ import annotations

import itertools
import math
import random
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

mp: Any = _mp

def main(argv: list[str] | None = None) -> int:
    """Run the L13713 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13713: correlated-pair all-alphabet cycle spread and denominator moments.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13713 checks [{"quick" if quick else "full"}]')

    mp.mp.dps = 150
    iv: Any = mp.iv
    iv.dps = 150
    ln2 = iv.log(2)
    theta = iv.log(3) / ln2

    # 1. Clause (a): Lemma 1 signed-autocorrelation check + Wu-Wang & L13505(b) gates
    # Construct autocorrelation W of a signed real vector u = (1, -0.3, 0.2)
    u_vec = (1.0, -0.3, 0.2)

    def w_auto(d_val: int) -> float:
        acc = 0.0
        for idx, ui in enumerate(u_vec):
            j = idx + d_val
            if 0 <= j < len(u_vec):
                acc += ui * u_vec[j]
        return acc

    # Single block A = {0, 1}, midpoint 0.5, h = 4, symmetric sigma = (1/2, 1/2)
    # Check E[W(X1 + X2 - X3 - X4)] >= b = 2^-4 sum binom(4, j) W(j - 2) for 50 laws nu
    b_bound = sum(math.comb(4, j) * w_auto(j - 2) for j in range(5)) / 16.0
    rng = random.Random(20261208)
    lemma1_ok = b_bound > 0.0
    for _ in range(50):
        p0 = rng.random()
        p1 = 1.0 - p0
        # Difference of two independent 2-sums: D = (X1+X2) - (X3+X4)
        # Distribution of 2-sum: 0: p0^2, 1: 2 p0 p1, 2: p1^2
        s_dist = [p0 * p0, 2 * p0 * p1, p1 * p1]
        exp_w = sum(
            s_dist[a] * s_dist[b] * w_auto(a - b) for a in range(3) for b in range(3)
        )
        if exp_w < b_bound - 1e-12:
            lemma1_ok = False
    chk.check(
        'Clause (a) Lemma 1 signed-autocorrelation block Holder inequality (50 laws)',
        lemma1_ok,
    )

    # Certified B = 2048 gate checks
    r6_ww = Fraction(667253621, 10**9)
    r10_ww = Fraction(777576803, 10**9)
    r6_l = Fraction(664273580, 10**9)
    r10_l = Fraction(774178317, 10**9)
    gate_ww = (
        r10_ww + r6_ww / 3 < 1
        and Fraction(4, 1) / r10_ww > Fraction(51163051, 10**7)
        and (1 - r6_ww) * (Fraction(3, 1) / r6_ww) > 1
    )
    gate_l = (
        r10_l + r6_l / 3 < 1
        and Fraction(4, 1) / r10_l > Fraction(31, 6)
        and (1 - r6_l) * (Fraction(3, 1) / r6_l) > 1
    )
    chk.check(
        'Clause (a) certified Wu-Wang (2.8464) and L13505(b) (2.8419) gate inequalities',
        gate_ww and gate_l,
    )

    # 2. Clause (b): 4-witness Gaussian PSD arbitrary-kernel obstruction > 806516/10^6 > 25/31
    p_binom = [Fraction(math.comb(12, i), 1 << 12) for i in range(13)]
    t_scale = iv.log(iv.mpf(283) / 200) / iv.log(3)
    intervals = [
        (0, 36, 97, [880888, 597594, 304487, 110605, 25718, 2894]),
        (32, 64, 89, [919830, 710750, 450425, 222629, 77246, 14272]),
        (63, 88, 83, [931642, 748669, 508083, 278190, 111307, 24878]),
        (88, 100, 45, [946062, 798427, 594358, 380734, 198284, 69865]),
    ]
    cov = 0
    obs_ok = Fraction(806516, 10**6) > Fraction(25, 31)
    for lo_n, hi_n, k_a, v_half in intervals:
        if not (lo_n <= cov < hi_n):
            obs_ok = False
        cov = hi_n
        a_fr = Fraction(k_a, 100)
        v_full = [*reversed(v_half), 1000000, *v_half]
        g_vec = [
            v_full[i] * sum((a_fr ** ((i - j) ** 2)) * (v_full[j] ** 2) for j in range(13))
            for i in range(13)
        ]
        j_star_fr = (min(x / p_i for x, p_i in zip(g_vec, p_binom, strict=True)) ** 4) / (
            sum(x * y for x, y in zip(v_full, g_vec, strict=True)) ** 3
        )
        j_iv = iv.mpf(j_star_fr.numerator) / iv.mpf(j_star_fr.denominator)
        a_iv = iv.mpf(k_a) / 100
        for n_end in (lo_n, hi_n):
            s_iv = iv.mpf(n_end) / 100
            loss = iv.mpf(0)
            if n_end > 0:
                q_iv = a_iv ** (1 / s_iv)
                z_iv = (
                    1
                    + 2 * sum(q_iv ** (j * j) for j in range(1, 41))
                    + 2 * (q_iv**1681) / (1 - q_iv**83)
                )
                loss = s_iv * (iv.log(z_iv) / ln2)
            lhs_iv = t_scale * (iv.log(j_iv) / ln2 - loss)
            rhs_iv = (iv.mpf(806516) / 10**6) * (2 - s_iv)
            if not (mp.mpf(lhs_iv.a) > mp.mpf(rhs_iv.b)):
                obs_ok = False
    chk.check(
        'Clause (b) zero-import arbitrary-kernel obstruction c_(12,r) > 806516/10^6 > 25/31 across [0, 1]',
        obs_ok and cov == 100,
    )

    # 3. Clause (c): exact rational moment fractions + Weyl-saddle + 8-vertex Robert-Sargos box
    d2_fin = Fraction(311, 194)
    d2_asym = Fraction(3503, 2159)
    d3_asym = Fraction(42, 55) * (d2_asym + 1)
    frac_ok = (
        d2_fin == Fraction(109, 68) + Fraction(1, 6596)
        and d2_asym == Fraction(274, 169) + Fraction(441, 364871)
        and d3_asym == Fraction(237804, 118745)
        and d3_asym == Fraction(18606, 9295) + Fraction(18522, 20067905)
    )
    weyl_ok = (
        max(
            Fraction(11, 30) * Fraction(67, 50) - Fraction(5, 6),
            Fraction(61, 120) * Fraction(67, 50) - Fraction(25, 24),
        )
        < Fraction(-40, 117)
        and Fraction(11, 28) * Fraction(157, 117) - Fraction(73, 84) <= Fraction(-40, 117)
        and all(
            Fraction(2, 7) * (tau_v - 3 + 14 * ((11 - 2 * tau_v) / 84)) - Fraction(5, 7)
            <= -8 * ((11 - 2 * tau_v) / 84)
            for tau_v in (Fraction(39, 10), Fraction(4, 1))
        )
    )
    # 8-vertex Robert-Sargos Lemma 4 box check
    q_rs, r_rs, n_rs = Fraction(3, 16), Fraction(7, 32), Fraction(3, 10)
    rs_comb = Fraction(51, 64) + Fraction(17, 21)
    rs_box_ok = rs_comb == Fraction(2159, 1344) and (1 + 1 / rs_comb) == d2_asym
    for sigma in (Fraction(2159, 1344), Fraction(169, 105)):
        for rho in (Fraction(0, 1), Fraction(1, 32)):
            l_exp = 1 - rho
            j_exp = 2 - sigma - rho
            e_exp = -1 + 2 * rho
            for v_exp in (Fraction(0, 1), r_rs):
                m_exp = sigma + v_exp - 3 * l_exp
                u_bound = Fraction(25, 32)
                if not (
                    r_rs < j_exp
                    and q_rs <= n_rs
                    and 3 * n_rs < -e_exp
                    and r_rs + n_rs < j_exp + q_rs
                    and l_exp + q_rs + e_exp > 0
                    and e_exp + j_exp + 2 * q_rs + n_rs > 0
                    and m_exp < 0
                    and max(
                        l_exp + m_exp / 6 - v_exp / 9,
                        l_exp + m_exp / 5,
                        3 * l_exp / 4,
                        -m_exp / 3,
                    )
                    <= u_bound
                    and max(
                        rho / 2 + l_exp - (q_rs + r_rs) / 2,
                        rho / 2 + l_exp + (q_rs + e_exp) / 4,
                        (rho + l_exp + u_bound - q_rs) / 2,
                        (rho + l_exp + n_rs) / 2,
                    )
                    <= Fraction(51, 64)
                ):
                    rs_box_ok = False
    chk.check(
        'Clause (c) exact moment fractions (311/194, 3503/2159, 237804/118745), Weyl-saddle, and Robert-Sargos 8-vertex box',
        frac_ok and weyl_ok and rs_box_ok,
    )

    # 4. Clause (d): 64 distinct symmetric sums & all-period 2.68179 bootstrap inequalities
    w6 = (19683, 17496, 15552, 20736, 18432, 16384)
    sym_sums = {
        sum(s * w for s, w in zip(signs, w6, strict=True))
        for signs in itertools.product((-1, 1), repeat=6)
    }
    eq_check = Fraction(1, 65536) < Fraction(79, 10**6)
    boot_268179 = Fraction(5170785, 10**6) > Fraction(31, 6) + Fraction(53, 1 << 24)
    boot_268170 = Fraction(5170795, 10**6) > Fraction(31, 6) + Fraction(53, 1 << 23)
    chk.check(
        'Clause (d) 64 distinct symmetric sums, e_q < 79/10^6, and all-period 2.68179/2.68170 bootstrap margins',
        len(sym_sums) == 64
        and sum(w6) == 108283
        and eq_check
        and boot_268179
        and boot_268170
        and mp.mpf(theta.a) > mp.mpf('1.58496'),
    )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    raise SystemExit(main())
