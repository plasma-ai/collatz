#!/usr/bin/env python3
"""Exact integer, Fraction, and 100-dps mpmath.iv verification suite for L13711.

Verifies:
  1. Live from-scratch 177,147-class 11-arc ternary inverse DP reproducing
     (177147, 3809872, 967328, 29), mean block score 13961/177147 > 0, and
     supermartingale MGF < 1.
  2. 100-dps mpmath.iv constants across Clauses (a)-(d).
  3. Exact 2-arc bit-length padding across d in {1, -1, 5} and exact affine
     lift identity for gapless progression joining.
"""

from __future__ import annotations

import math
import random
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]
import numpy as np

from tools import Checker, evidence_parser

mp: Any = _mp


def check_truncated(iv_val: Any, prefix_str: str) -> bool:
    """Return True iff iv_val lies strictly inside [prefix, prefix + 1 ULP]."""
    dot = prefix_str.index('.')
    digits = len(prefix_str) - dot - 1
    lo = mp.mpf(prefix_str)
    hi = lo + mp.mpf(10) ** (-digits)
    return bool(mp.mpf(iv_val.a) >= lo and mp.mpf(iv_val.b) <= hi)


def run_11arc_ternary_dp() -> tuple[np.ndarray, np.ndarray]:
    """Run exact 11-arc ternary reverse DP over all 3^11 classes mod 3^12."""
    inf = 10**9
    e_dp = np.array([inf, inf, 0], dtype=np.int64)
    g_dp = np.array([inf, inf, 0], dtype=np.int64)
    for depth in range(1, 12):
        mod_n = 3 ** (depth + 1)
        prev_mod = mod_n // 3
        v_all = np.arange(mod_n, dtype=np.int64)
        best_sc = np.full(mod_n, inf, dtype=np.int64)
        best_e = np.full(mod_n, inf, dtype=np.int64)
        best_g = np.full(mod_n, inf, dtype=np.int64)
        not_div3 = (v_all % 3) != 0
        for e_val in range(1, 9):
            num = (v_all << e_val) - 1
            valid = not_div3 & ((num % 3) == 0)
            t_idx = (num // 3) % prev_mod
            et = e_dp[t_idx]
            valid &= et < inf
            cand_e = e_val + et
            cand_g = (1 if e_val > 1 else 0) + g_dp[t_idx]
            cand_sc = cand_e + cand_g
            better = valid & (cand_sc < best_sc)
            best_sc = np.where(better, cand_sc, best_sc)
            best_e = np.where(better, cand_e, best_e)
            best_g = np.where(better, cand_g, best_g)
        e_dp, g_dp = best_e, best_g
    return e_dp[2::3], g_dp[2::3]


def shortcut_t(x: int, d_val: int) -> int:
    """Shortcut map T_d."""
    return x // 2 if (x & 1) == 0 else (3 * x + d_val) // 2


def main(argv: list[str] | None = None) -> int:
    """Run the L13711 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13711: corner (2, kappa) resolution and first-interval (LF) wall.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13711 checks [{"quick" if quick else "full"}]')

    # 1. Exact 11-arc ternary DP certificate
    row_e, row_g = run_11arc_ternary_dp()
    n_cls = int(row_e.size)
    sum_e = int(row_e.sum())
    sum_g = int(row_g.sum())
    max_e = int(row_e.max())
    blk_scores = 11 - 2 * row_g
    mean_score = Fraction(int(blk_scores.sum()), n_cls)
    theta = float(Fraction(4, 22 * 22) * mean_score)
    mgf = float(np.mean(np.exp(-theta * blk_scores)))

    chk.check(
        f'Live 11-arc ternary DP exact: (n, sum_E, sum_G, max_E) == {(n_cls, sum_e, sum_g, max_e)}',
        (n_cls, sum_e, sum_g, max_e) == (177147, 3809872, 967328, 29),
    )
    chk.check(
        f'Exact mean block score == 13961/177147 > 0 and supermartingale MGF = {mgf:.8f} < 1',
        mean_score == Fraction(13961, 177147) and mgf < 0.99995,
    )

    # 2. 100-dps interval-arithmetic constants
    mp.mp.dps = 100
    iv: Any = mp.iv
    iv.dps = 100
    ln2 = iv.log(2)
    beta = iv.log(3) / ln2
    kappa = iv.mpf(1) / (2 - beta)
    mu_val = iv.mpf(sum_e) / iv.mpf(11 * n_cls)
    g_val = iv.mpf(sum_g) / iv.mpf(11 * n_cls)
    c_val = mu_val - beta
    one_minus_kc = 1 - kappa * c_val
    slope_right = c_val / one_minus_kc
    l_end = (kappa + 1 / beta) / (1 + c_val / beta)
    inv_log_22_7 = ln2 / iv.log(iv.mpf(22) / 7)
    l_star = kappa / (1 - 1 / beta)
    bh_ratio = (1 + iv.sqrt(3)) / (2 * iv.sqrt(2))
    s_c = (kappa / 8) / (32 - kappa)
    sm_step = (iv.mpf(2) ** ((beta + iv.mpf(1) / 32) / 2)) / (2 * iv.sqrt(2) - 1)
    jump_margin = 13 - (beta + iv.mpf(1) / 32) - 6
    exit_prob = (iv.mpf(1) / 4096) * (1 - iv.mpf(2) ** (-iv.mpf(5) / 2))

    chk.check(
        '100-dps Clause (a) constants (beta, kappa, mu, g, c, 1 - kappa*c, slope, L_end)',
        check_truncated(beta, '1.584962500721')
        and check_truncated(kappa, '2.409420839653')
        and check_truncated(mu_val, '1.95516717754')
        and check_truncated(g_val, '0.49641771574')
        and check_truncated(c_val, '0.37020467682')
        and check_truncated(one_minus_kc, '0.10802113673')
        and check_truncated(slope_right, '3.4271503524')
        and check_truncated(l_end, '2.4646698935'),
    )
    chk.check(
        '100-dps Clauses (b)-(d) constants (1/log_2(22/7) > 3/5, L^*, bh_ratio < 1, s_c, sm_step < 0.958, exit > 1/8192)',
        check_truncated(inv_log_22_7, '0.6052987746')
        and mp.mpf(inv_log_22_7.a) > mp.mpf(3) / 5
        and check_truncated(l_star, '6.5283529706')
        and check_truncated(bh_ratio, '0.9659258262')
        and check_truncated(s_c, '0.0101781585')
        and check_truncated(sm_step, '0.9576053541')
        and check_truncated(jump_margin, '5.38378749')
        and check_truncated(exit_prob, '0.00020098')
        and mp.mpf(exit_prob.a) > mp.mpf(1) / 8192,
    )

    # 3. 2-arc bit-length padding across d in {1, -1, 5}
    rng = random.Random(20261208)
    pad_ok = True
    for d_val in (1, -1, 5):
        for _ in range(50):
            bits = rng.randint(30, 70)
            z = rng.randrange(1 << (bits - 1), 1 << bits) | 1
            while z % 3 == 0:
                z += 2
            bz = z.bit_length()
            h = bz + rng.randint(20, 50)
            k = (z // 9).bit_length() - 1
            s = h - 1 - k
            found = False
            for f in range(5, 11):
                if ((z << f) - d_val) % 3 != 0:
                    continue
                z1 = ((z << f) - d_val) // 3
                if (z1 & 1) == 0:
                    continue
                if ((z1 << (s - f)) - d_val) % 3 == 0:
                    x = ((z1 << (s - f)) - d_val) // 3
                    if (x & 1) == 1 and x.bit_length() == h:
                        found = True
                        break
            if not found:
                pad_ok = False
    chk.check(
        'Clause (a) exact 2-arc bit-length padding verified on 150 odd ternary units (d in {1, -1, 5})',
        pad_ok,
    )

    # 4. Exact affine lift for gapless progression joining
    lift_ok = True
    for d_val in (1, -1, 5):
        for u_val in (0, 1, 2):
            stride = 3**u_val
            for b_val in (3, 5):
                c_start = 5
                for i_val in range(1 << b_val):
                    x0 = c_start + stride * i_val
                    y0 = x0
                    odds = 0
                    for _ in range(b_val):
                        if y0 & 1:
                            odds += 1
                        y0 = shortcut_t(y0, d_val)
                    for j_val in (1, 2, 3):
                        x1 = c_start + stride * (i_val + j_val * (1 << b_val))
                        y1 = x1
                        for _ in range(b_val):
                            y1 = shortcut_t(y1, d_val)
                        if y1 != y0 + j_val * (3 ** (odds + u_val)):
                            lift_ok = False
    chk.check(
        'Clause (b1) exact affine lift T_d^b(c + 3^u(i + j 2^b)) == T_d^b(c + 3^u i) + j 3^(a+u)',
        lift_ok,
    )

    # Sanity check: exact integer identity at A = 2 and D(2^t) + g(2^t) == t
    t_test = iv.mpf(1) / 3
    z_test = iv.mpf(2) ** t_test
    d_test = iv.log((1 + z_test) / 2) / ln2
    g_test = iv.log(2 * z_test / (1 + z_test)) / ln2
    chk.check(
        'Exact integer identity q - i - 2(G_(q-1) - G_i) == 1 + R_(q-1) - R_i and D(2^t) + g(2^t) == t',
        all(
            (q - i - 2 * (gq - gi)) == (1 + (q - 1 - 2 * gq) - (i - 2 * gi))
            for q in range(2, 10)
            for i in range(q)
            for gq in range(q)
            for gi in range(gq + 1)
        )
        and bool(abs((d_test + g_test) - t_test) < iv.mpf('1e-80'))
        and math.isfinite(mgf),
    )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
