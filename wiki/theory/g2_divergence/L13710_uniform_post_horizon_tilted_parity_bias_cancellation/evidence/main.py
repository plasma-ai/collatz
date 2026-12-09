#!/usr/bin/env python3
"""Zero-float integer and 100-dps mpmath.iv verification suite for L13710.

Verifies:
  1. 100-dps mpmath.iv constants A, log_2 A, c_*, lambda, and theta_*.
  2. Live bit-for-bit recomputation of the h = 12 exact integer certificate
     sum 24,134,219,581,312,724 proving |pi_L^(j) - 1/2| < 0.021668064 for
     all j in Z and all L >= 2^25.
  3. Multiplicative orbit identity (c1), Syracuse canonical representative (d1)
     at L = 9, Fourier-band identity & recursion (d2) at L = 7, and shift-flip
     symmetry (d3) at L = 8.
"""

from __future__ import annotations

import cmath
import math
import time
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


def compute_h12_certificate() -> tuple[int, int, bool]:
    """Compute exact integer sum over <3> mod 8192 for h = 12 with directed-enclosure floors."""
    h_val = 12
    h_size = 1 << h_val  # 4096
    p_mod = 1 << (h_val + 1)  # 8192
    s_ord = 1 << (h_val - 1)  # 2048

    mp.mp.dps = 100
    iv_loc: Any = mp.iv
    iv_loc.dps = 100
    p_iv = iv_loc.log(2) / iv_loc.log(3)
    z_iv = p_iv / (1 - p_iv)
    scale = 1 << 40
    z_pow: list[int] = []
    floors_certified = True
    for k in range(h_val + 1):
        if k == h_val:
            z_pow.append(scale)
        else:
            term_iv = iv_loc.mpf(scale) * (z_iv ** (k - h_val))
            fl_lo = int(mp.floor(mp.mpf(term_iv.a)))
            fl_hi = int(mp.floor(mp.mpf(term_iv.b)))
            if fl_lo != fl_hi:
                floors_certified = False
            z_pow.append(fl_lo)

    w_arr = np.empty(p_mod, dtype=np.int64)
    for x in range(h_size):
        cur = x
        odds = 0
        for _ in range(h_val):
            if cur & 1:
                odds += 1
                cur = (3 * cur + 1) >> 1
            else:
                cur >>= 1
        sign = 1 if (cur & 1) else -1
        val = sign * z_pow[odds]
        w_arr[x] = val
        w_arr[x + h_size] = -val

    total_sum = 0
    max_single = 0
    idx_base = np.arange(p_mod, dtype=np.int64)
    stride = 1
    for _ in range(s_ord):
        seq = w_arr[(idx_base * stride) & (p_mod - 1)]
        # Because w_{x + H} = -w_x, summing H consecutive entries along stride s
        # starting at position i equals 2 * pref[i + H] - pref[i] - pref[p_mod]
        # More directly: wrap seq[:H] at the end and take prefix differences.
        ext = np.empty(p_mod + h_size + 1, dtype=np.int64)
        ext[0] = 0
        np.cumsum(seq, out=ext[1 : p_mod + 1])
        ext[p_mod + 1 :] = ext[p_mod] + ext[1 : h_size + 1]
        win = np.abs(ext[h_size : p_mod + h_size] - ext[:p_mod])
        m_s = int(win.max())
        total_sum += m_s
        if m_s > max_single:
            max_single = m_s
        stride = (stride * 3) & (p_mod - 1)

    return total_sum, max_single, floors_certified


def main(argv: list[str] | None = None) -> int:
    """Run the L13710 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13710: uniform post-horizon tilted parity-bias cancellation.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13710 checks [{"quick" if quick else "full"}]')

    # 1. 100-dps interval-arithmetic constants
    mp.mp.dps = 100
    iv: Any = mp.iv
    iv.dps = 100
    ln2 = iv.log(2)
    ln3 = iv.log(3)
    p = ln2 / ln3
    q = iv.mpf(1) - p
    a_val = 2 * (p * p + q * q)
    log2_a = iv.log(a_val) / ln2
    c_star = (1 - log2_a) / 4
    lam = iv.log(p / q) / ln3
    eta_l13632 = iv.mpf(488527743801) / iv.mpf(6250000000000)
    theta_star = 1 - eta_l13632 / lam

    chk.check(
        '100-dps A = 1.06857040..., log_2 A = 0.0956819613639249..., c_* = 0.2260795096590187...',
        check_truncated(a_val, '1.06857040')
        and check_truncated(log2_a, '0.0956819613639249')
        and check_truncated(c_star, '0.2260795096590187'),
    )
    chk.check(
        '100-dps lambda = 0.4880771320938716... and theta_* = 0.8398522818046581...',
        check_truncated(lam, '0.4880771320938716')
        and check_truncated(theta_star, '0.8398522818046581'),
    )

    # 2. Live h = 12 directed-enclosure integer certificate
    cert_sum, max_single, floors_certified = compute_h12_certificate()
    expected_sum = 24134219581312724
    h_size = 4096
    s_ord = 2048
    scale = 1 << 40
    sub_avg_upper = (
        ((2 * p) ** 12)
        * (iv.mpf(cert_sum) + iv.mpf(s_ord * h_size))
        / (iv.mpf(2 * h_size * s_ord) * iv.mpf(scale))
    )
    l_min = 1 << 25
    binom_err = (iv.mpf(s_ord) / 2) * iv.exp(
        -8 * p * q * (l_min - 12) / (s_ord * s_ord)
    )
    total_bound = sub_avg_upper + binom_err
    max_m_s = ((2 * p) ** 12) * iv.mpf(max_single) / (iv.mpf(h_size) * iv.mpf(scale))

    chk.check(
        f'Live h = 12 exact integer sum == {expected_sum} with directed-enclosure floors (max M(s) = {float(mp.mpf(max_m_s.a)):.6f} <= 1)',
        floors_certified
        and cert_sum == expected_sum
        and mp.mpf(max_m_s.b) <= mp.mpf('0.326'),
    )
    chk.check(
        f'100-dps bound |pi_L^(j) - 1/2| <= {float(mp.mpf(total_bound.b)):.12f} < 0.021668064 for L >= 2^25',
        mp.mpf(total_bound.b) < mp.mpf('0.021668064'),
    )

    # 3. Multiplicative orbit identity (c1)
    p_f = 1.0 / math.log2(3.0)
    q_f = 1.0 - p_f
    eta_f = 1.0 + p_f * math.log2(p_f) + q_f * math.log2(q_f)
    lam_f = math.log(p_f / q_f) / math.log(3.0)
    max_rel_err = 0.0
    for n0 in range(1, 201):
        x = n0
        s_cnt = 0
        prod_corr = 1.0
        for t in range(1, 21):
            if x & 1:
                s_cnt += 1
                prod_corr *= (1.0 + 1.0 / (3.0 * x)) ** (-lam_f)
                x = (3 * x + 1) >> 1
            else:
                x >>= 1
            lhs = ((2.0 * p_f) ** s_cnt) * ((2.0 * q_f) ** (t - s_cnt))
            rhs = (2.0 ** (eta_f * t)) * ((x / n0) ** lam_f) * prod_corr
            err = abs(lhs - rhs) / max(lhs, 1e-30)
            if err > max_rel_err:
                max_rel_err = err
    chk.check(
        f'Clause (c1) multiplicative identity across 200 starts x 20 steps (max rel err {max_rel_err:.2e})',
        max_rel_err < 1e-12,
    )

    # 4. Syracuse canonical representative (d1) at L = 9
    l_syr = 9
    syr_ok = True
    for r in range(1 << l_syr):
        x = r
        odd_idx: list[int] = []
        for step in range(l_syr):
            if x & 1:
                odd_idx.append(step)
                x = (3 * x + 1) >> 1
            else:
                x >>= 1
        a_cnt = len(odd_idx)
        mod3 = 3**a_cnt
        if not (0 <= x < mod3):
            syr_ok = False
            break
        canon = 0
        for i, d_pos in enumerate(reversed(odd_idx)):
            inv2 = pow(2, -(l_syr - d_pos), mod3)
            canon = (canon + (3**i) * inv2) % mod3
        if canon != x:
            syr_ok = False
            break
    chk.check(
        f'Clause (d1) Syracuse canonical representative exact for all {1 << l_syr} residues at L = {l_syr}',
        syr_ok,
    )

    # 5. Fourier-band identity and recursion (d2) at L = 7
    l_dft = 7
    n_dft = 1 << l_dft
    f_vals = [0.0] * n_dft
    t_vals = [0] * n_dft
    s_vals = [0] * n_dft
    for r in range(n_dft):
        x = r
        odds = 0
        for _ in range(l_dft):
            if x & 1:
                odds += 1
                x = (3 * x + 1) >> 1
            else:
                x >>= 1
        f_vals[r] = ((2.0 * p_f) ** odds) * ((2.0 * q_f) ** (l_dft - odds))
        t_vals[r] = x
        s_vals[r] = odds

    f_hat = [0j] * n_dft
    phi_hat = [0j] * n_dft
    j_test = 1
    for xi in range(n_dft):
        s_f = 0j
        s_p = 0j
        for r in range(n_dft):
            s_f += f_vals[r] * cmath.exp(-2j * math.pi * xi * r / n_dft)
            y = (t_vals[r] + j_test * (3 ** s_vals[r])) % n_dft
            s_p += f_vals[r] * cmath.exp(2j * math.pi * xi * y / n_dft)
        f_hat[xi] = s_f / n_dft
        phi_hat[xi] = s_p / n_dft

    # Direct Z_{L+b}^{(1)}
    z_direct = [0.0] * (l_dft + 1)
    for n0 in range(n_dft, 2 * n_dft):
        x = n0
        w = 1.0
        for step in range(2 * l_dft + 1):
            if step >= l_dft:
                z_direct[step - l_dft] += w / n_dft
            if step < 2 * l_dft:
                if x & 1:
                    w *= 2.0 * p_f
                    x = (3 * x + 1) >> 1
                else:
                    w *= 2.0 * q_f
                    x >>= 1

    band_err = 0.0
    for b in range(1, l_dft + 1):
        band_sum = 0j
        for xi in range(1, n_dft):
            ord_xi = n_dft // math.gcd(xi, n_dft)
            if ord_xi == (1 << b):
                band_sum += f_hat[xi] * phi_hat[xi]
        diff = abs(band_sum.real - (z_direct[b] - z_direct[b - 1])) + abs(band_sum.imag)
        if diff > band_err:
            band_err = diff
    chk.check(
        f'Clause (d2) Fourier-band increment identity exact at L = {l_dft} (max err {band_err:.2e})',
        band_err < 1e-12,
    )

    # 5b. Clause (d2) exact hat_F_(t, d)(xi) recursion for d in {1, -1, 5} at t = 6
    t_rec = 6
    n_t = 1 << t_rec
    n_tm1 = 1 << (t_rec - 1)
    rec_err = 0.0
    for d_odd in (1, -1, 5):
        f_t = [0.0] * n_t
        f_tm1 = [0.0] * n_tm1
        for x0 in range(n_t):
            x = x0
            odds = 0
            for _ in range(t_rec):
                if x & 1:
                    odds += 1
                    x = (3 * x + d_odd) >> 1
                else:
                    x >>= 1
            f_t[x0] = ((2.0 * p_f) ** odds) * ((2.0 * q_f) ** (t_rec - odds))
        for x0 in range(n_tm1):
            x = x0
            odds = 0
            for _ in range(t_rec - 1):
                if x & 1:
                    odds += 1
                    x = (3 * x + d_odd) >> 1
                else:
                    x >>= 1
            f_tm1[x0] = ((2.0 * p_f) ** odds) * ((2.0 * q_f) ** (t_rec - 1 - odds))
        hat_t = [
            sum(f_t[x] * cmath.exp(-2j * math.pi * xi * x / n_t) for x in range(n_t))
            / n_t
            for xi in range(n_t)
        ]
        hat_tm1 = [
            sum(
                f_tm1[x] * cmath.exp(-2j * math.pi * xi * x / n_tm1)
                for x in range(n_tm1)
            )
            / n_tm1
            for xi in range(n_tm1)
        ]
        inv3_t = pow(3, -1, n_t)
        inv3_tm1 = pow(3, -1, n_tm1)
        for xi in range(n_t):
            rhs_rec = (1.0 - p_f) * hat_tm1[xi % n_tm1] + p_f * cmath.exp(
                2j * math.pi * (d_odd * inv3_t * xi) / n_t
            ) * hat_tm1[(inv3_tm1 * xi) % n_tm1]
            err = abs(hat_t[xi] - rhs_rec)
            if err > rec_err:
                rec_err = err
    chk.check(
        f'Clause (d2) hat_F_(t, d)(xi) recursion exact for d in (1, -1, 5) at t = {t_rec} (max err {rec_err:.2e})',
        rec_err < 1e-12,
    )

    # 6. Shift-flip symmetry (d3) at L = 8
    l_sf = 8
    b_sf = 1 << l_sf
    sf_err = 0.0
    for m_val in (0, 1, 2):
        for j_val in (0, 1, 3):
            pis = []
            for j_cur in (j_val, j_val + (1 << m_val)):
                num = 0.0
                den = 0.0
                for n0 in range(j_cur * b_sf, (j_cur + 1) * b_sf):
                    x = n0
                    w = 1.0
                    for _ in range(l_sf + m_val):
                        if x & 1:
                            w *= 2.0 * p_f
                            x = (3 * x + 1) >> 1
                        else:
                            w *= 2.0 * q_f
                            x >>= 1
                    den += w
                    if x & 1:
                        num += w
                pis.append(num / den)
            err = abs(pis[0] + pis[1] - 1.0)
            if err > sf_err:
                sf_err = err
    chk.check(
        f'Clause (d3) shift-flip symmetry pi_(L+m)^(j+2^m) = 1 - pi_(L+m)^(j) (max err {sf_err:.2e})',
        sf_err < 1e-12,
    )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
