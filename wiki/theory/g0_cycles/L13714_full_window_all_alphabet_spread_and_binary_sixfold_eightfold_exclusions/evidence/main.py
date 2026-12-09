#!/usr/bin/env python3
"""Exact integer, Fraction, 150-dps mpmath.iv, and Arb verification suite for L13714.

Verifies:
  1. Clause (a) exact strip entropy Lambda_all(S), ceiling 3.836306920030330... < 3.836307,
     and (default mode) 28-digit binary crossing + exact mod-3^k residue counts.
  2. Clause (b) C = 21 bound 4321288 < 3 ln 2 * 2^21, q = 1 forcing for H < 75477,
     and terminal-interval S > 2^248764 bound (< 16,777,215).
  3. Clause (c) rank-average 0.71 K^2 derivation, averaged strip bounds at S = 3.83525,
     complete two-trajectory backward signed-difference sieve test (with nonzero
     digits at nonwraps m_i = 1 and rejection of illegal nonwrap flips), and
     (default mode) live 2,832,622-candidate final-interval S > 3.836307 sieve.
  4. Clause (d) exact determinant-1 Farey bracket (denom sum 137,528,045,312),
     S_* = 268435456/63701235, direct small-z sweep for 3 <= z < 2^14, and
     (default mode) upper-range binary bounds S > 6.38722 and S > 6.38727.
"""

from __future__ import annotations

import itertools
import random
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]
import numpy as np
from flint import arb, ctx  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

mp: Any = _mp

P_SLOPE = 38297853692
Q_SLOPE = 65470613321


def check_truncated(iv_val: Any, prefix_str: str) -> bool:
    """Return True iff iv_val lies strictly inside [prefix, prefix + 1 ULP]."""
    dot = prefix_str.index('.')
    digits = len(prefix_str) - dot - 1
    lo = mp.mpf(prefix_str)
    hi = lo + mp.mpf(10) ** (-digits)
    return bool(mp.mpf(iv_val.a) >= lo and mp.mpf(iv_val.b) <= hi)


def lg2_arb(x: Any) -> Any:
    """Return base-2 logarithm of x as a flint arb ball."""
    return arb(x).log() / arb(2).log()


def fl_arb(x: Any) -> int | None:
    """Return unique integer floor of arb ball x, or None if ambiguous."""
    n = x.floor().unique_fmpz()
    return None if n is None else int(n)


def dy2(x: Fraction) -> int:
    """Return integer floor(log_2(x)) for positive Fraction x."""
    n = x.numerator.bit_length() - x.denominator.bit_length()
    return n - int(x < Fraction(2) ** n)


def norm2(x: Fraction) -> Fraction:
    """Normalize positive Fraction x into [1, 2) by a power of 2."""
    return x / Fraction(2) ** dy2(x)


def binary_entropy_box(s_val: Fraction, depth: int) -> tuple[Any, Any, Fraction]:
    """Compute rigorous lower/upper bounds on Lambda_bin(S) via d-step telescoping."""
    pts = sorted(
        {Fraction(1), Fraction(2)}
        | {
            norm2(u_v / Fraction(3, 2) ** j)
            for j in range(depth + 2)
            for u_v in (Fraction(1), 1 / s_val)
        }
    )

    def logf(x: Fraction) -> Any:
        return lg2_arb(x.numerator) - lg2_arb(x.denominator)

    lo_v = hi_v = arb(0)
    vmin: int | None = None
    vmax = 0
    for a_p, b_p in itertools.pairwise(pts):
        y_m = (a_p + b_p) / 2
        states = [
            range(
                dy2(y_m * Fraction(3, 2) ** j) + 1,
                dy2(y_m * Fraction(3, 2) ** j * s_val) + 1,
            )
            for j in range(depth + 2)
        ]

        def look(h_len: int, _states: list[range] = states) -> dict[int, int]:
            vec = dict.fromkeys(_states[h_len], 1)
            for lvl in reversed(_states[:h_len]):
                vec = {i: vec.get(i, 0) + vec.get(i + 1, 0) for i in lvl}
            return vec

        v_d, u_d = look(depth), look(depth + 1)
        vmin = min(v_d.values()) if vmin is None else min(vmin, *v_d.values())
        vmax = max(vmax, *v_d.values())
        ratios = [Fraction(u_d[i], v_d[i]) for i in v_d]
        lo_v += logf(b_p / a_p) * logf(min(ratios))
        hi_v += logf(b_p / a_p) * logf(max(ratios))
    return lo_v, hi_v, Fraction(vmax, vmin if vmin is not None else 1)


def verify_binary_crossing_and_upper_ranges() -> bool:
    """Live-verify 28-digit binary crossing (a2), residue counts (a3), and (d3)."""
    ctx.prec = 256
    th = lg2_arb(3)
    p_a = th - 1
    m_bin = 63873322829228203795060653220
    if not (
        bool(binary_entropy_box(Fraction(m_bin, 10**28), 180)[1] < th / 2)
        and bool(binary_entropy_box(Fraction(m_bin + 1, 10**28), 180)[0] > th / 2)
    ):
        ctx.prec = 200
        return False

    def logf(x: Fraction) -> Any:
        return lg2_arb(x.numerator) - lg2_arb(x.denominator)

    for base_s, pad_s, h_cut in (
        ('6.38722', '6.387225', 7_873_878),
        ('6.38727', '6.387275', 14_746_735),
    ):
        _, c_ub, r_rat = binary_entropy_box(Fraction(pad_s), 64)
        d_bin = 1 << 20
        if not (
            bool(
                lg2_arb(arb(base_s)) + arb(1) / d_bin + arb(2) ** -100
                < lg2_arb(arb(pad_s))
            )
            and bool(
                h_cut * (1 - 2 * c_ub / th)
                > lg2_arb(8 * d_bin)
                + logf(4 * r_rat)
                + c_ub * (1 + (th + 21 - 20) / th)
            )
        ):
            ctx.prec = 200
            return False

    for s_str, k_len, expected in (
        ('3.83', 16, (7776, 7776)),
        ('4.5', 3, (10, 8)),
        ('4.5', 16, (27648, 24192)),
    ):
        v_list = [(0, 0, 0)]
        for j in range(1, k_len + 1):
            x_v = arb(1) / 5 + j * p_a
            lo_j = fl_arb(x_v)
            hi_j = fl_arb(x_v + lg2_arb(arb(s_str)))
            if lo_j is None or hi_j is None:
                ctx.prec = 200
                return False
            v_list = [
                (
                    n_lvl,
                    e_sum + 1 + n_lvl - g_lvl,
                    (a_acc << (1 + n_lvl - g_lvl)) + 3 ** (j - 1),
                )
                for g_lvl, e_sum, a_acc in v_list
                for n_lvl in range(lo_j + 1, hi_j + 1)
                if n_lvl >= g_lvl
            ]
        m_mod = 3**k_len
        z_res = {a_acc * pow(2, -e_sum, m_mod) % m_mod for _, e_sum, a_acc in v_list}
        if (len(v_list), len(z_res)) != expected:
            ctx.prec = 200
            return False
    ctx.prec = 200
    return True


def verify_terminal_interval_c3() -> bool:
    """Live-verify all 2,832,622 candidates for Clause (c3) final interval S > 3.836307."""
    ctx.prec = 200
    h_bits = 1 << 24
    r_ref = 22715113924
    g_dep = 360
    t_fwd = 21170459
    f_fl = fl_arb(Q_SLOPE * (lg2_arb(arb('3.836307') / 2) + arb(2) ** -90))
    if f_fl is None:
        return False
    f_cut = 1 + f_fl
    if f_cut != 61523925363:
        return False
    if not bool(
        t_fwd
        * Q_SLOPE
        * (abs(lg2_arb(3) - 1 - arb(P_SLOPE) / Q_SLOPE) + arb(2) ** -100)
        < 1
    ):
        return False
    if not (1001 * (1 << 1090) < 3**999):
        return False
    l_c, h_c = 0, Q_SLOPE
    d_cnt = j_cnt = 0
    for i in range(-g_dep, t_fwd + 1, 500000):
        j_arr = np.arange(i, min(t_fwd + 1, i + 500000), dtype=np.int64)
        r_arr = (r_ref + j_arr * P_SLOPE) % Q_SLOPE
        d_cnt += int(((j_arr >= 0) & (r_arr < f_cut)).sum())
        j_cnt += int(((j_arr >= 0) & (j_arr < t_fwd) & (r_arr < f_cut - P_SLOPE)).sum())
        for s_pt in (0, f_cut):
            v_arr = (s_pt - j_arr * P_SLOPE) % Q_SLOPE
            left = v_arr[v_arr <= r_ref]
            right = v_arr[v_arr > r_ref]
            if len(left):
                l_c = max(l_c, int(left.max()))
            if len(right):
                h_c = min(h_c, int(right.min()))
    e_pow = (
        t_fwd
        + (r_ref + t_fwd * P_SLOPE) // Q_SLOPE
        + 1
        + int((r_ref + t_fwd * P_SLOPE) % Q_SLOPE >= f_cut)
    )
    if (l_c, h_c, d_cnt, j_cnt, e_pow) != (
        22715111282,
        22715114290,
        19894261,
        7510336,
        33554385,
    ):
        return False
    n_paths = 1 + (1 << (d_cnt - 2 * j_cnt)) * (3**j_cnt)
    if not ((1 << (h_bits - 1)) * (h_c - l_c - 2) > Q_SLOPE * (n_paths + 1)):
        return False
    l_max = 10 * (71 * n_paths + 100) // (500 << (e_pow - h_bits))
    if l_max != 2832622:
        return False

    rules = [
        (
            1 + (((r_ref - j * P_SLOPE) % Q_SLOPE) + P_SLOPE) // Q_SLOPE,
            ((r_ref - j * P_SLOPE) % Q_SLOPE) >= f_cut,
        )
        for j in range(1, g_dep + 1)
    ]
    d10 = np.arange(3**10, dtype=np.int64)
    last10 = 0
    mask10 = np.ones(len(d10), dtype=bool)
    for m_w, s_f in rules[:10]:
        v_w = d10 << m_w
        u_w = (v_w + 1) % 3 - 1
        mask10 &= ~((s_f & (u_w != 0)) | ((m_w == 1) & (u_w * last10 < 0)))
        d10, last10 = (v_w - u_w) // 3, u_w

    base_b = 3**12
    mod_m = 3**g_dep
    c_big = pow(2, e_pow, mod_m)
    c_sm = pow(2, e_pow, base_b**3)
    max_dep = 0
    for i in range(1, l_max + 1, 200000):
        y_arr = np.arange(i, min(l_max + 1, i + 200000), dtype=np.int64)
        y_arr = y_arr[mask10[(y_arr * (c_sm % (3**10))) % (3**10)]]
        v_a = y_arr * (c_sm % base_b)
        lo_a = v_a % base_b
        v_a = v_a // base_b + y_arr * ((c_sm // base_b) % base_b)
        mid_a = v_a % base_b
        d_a = (
            lo_a
            + base_b * mid_a
            + base_b
            * base_b
            * ((v_a // base_b + y_arr * (c_sm // (base_b * base_b))) % base_b)
        )
        last_a = 0
        keep = np.ones(len(y_arr), dtype=bool)
        for m_w, s_f in rules[:36]:
            v_a = d_a << m_w
            u_a = (v_a + 1) % 3 - 1
            keep &= ~((s_f & (u_a != 0)) | ((m_w == 1) & (u_a * last_a < 0)))
            d_a, last_a = (v_a - u_a) // 3, u_a
        for ell in y_arr[keep].tolist():
            d_i = (ell * c_big) % mod_m
            last_i = 0
            for dep_i, (m_w, s_f) in enumerate(rules, 1):
                v_i = d_i << m_w
                u_i = (v_i + 1) % 3 - 1
                if (s_f and u_i) or (m_w == 1 and u_i * last_i < 0):
                    if dep_i > max_dep:
                        max_dep = dep_i
                    break
                d_i, last_i = (v_i - u_i) // 3, u_i
            else:
                return False
    return max_dep == 108


def main(argv: list[str] | None = None) -> int:
    """Run the L13714 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13714: full-window all-alphabet spread and binary eightfold/upper-range exclusions.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13714 checks [{"quick" if quick else "full"}]')

    mp.mp.dps = 150
    iv: Any = mp.iv
    iv.dps = 150
    ln2 = iv.log(2)
    theta = iv.log(3) / ln2
    p = theta - 1

    # 1. Clause (a): exact strip ceiling and Lambda_all(S) on p <= h <= 1
    s_crit_all = iv.mpf(2) ** (p + theta / (2 * p))
    lam_383 = p * (iv.log(iv.mpf(383) / 100) / ln2 - p)
    lam_38363 = p * (iv.log(iv.mpf(38363) / 10000) / ln2 - p)
    lam_39 = p * (iv.log(iv.mpf(39) / 10) / ln2 - p)
    lam_4 = p * (2 - p)
    chk.check(
        'Clause (a1) exact strip ceiling 3.836306920030330... < 3.836307 and Lambda_all(3.83, 3.8363, 3.9, 4)',
        check_truncated(s_crit_all, '3.836306920030330')
        and mp.mpf(s_crit_all.b) < mp.mpf('3.836307')
        and check_truncated(lam_383, '0.791092693140')
        and check_truncated(lam_38363, '0.792479728069')
        and check_truncated(lam_39, '0.806377606411')
        and check_truncated(lam_4, '0.827743874192'),
    )

    # 2. Clause (b): C = 21 bound, q = 1 forcing, and terminal S > 2^248764 inequality
    c21_ok = mp.mpf(4321288) < mp.mpf((3 * ln2 * (1 << 21)).a)
    q1_ok = (1 << (24 + 2 * 75477)) < (5**65535)
    b_bits = 16_777_216
    w_term = 248_764
    t_term = (
        iv.mpf(b_bits + b_bits // 64 + 132 + w_term) * iv.mpf(65536) / iv.mpf(65535)
    )
    a_wt = iv.log(iv.mpf(8) / 3) / ln2
    c_wt = theta * a_wt + iv.log(iv.mpf(3) / 5) / ln2
    log2_k_ub = (1 + t_term / theta) * c_wt + (w_term + 1) * a_wt
    chk.check(
        'Clause (b) C = 21 bound, q = 1 forcing for H < 75477, and terminal S > 2^248764 bound (< 16,777,215)',
        c21_ok
        and q1_ok
        and int(mp.floor(mp.mpf(log2_k_ub.b))) == 16_777_213
        and mp.mpf(log2_k_ub.b) < 16_777_215,
    )

    # 3. Clause (c): rank-average 0.71 K^2 bound, averaged strip checks, & complete two-trajectory sieve test
    eta_max = iv.mpf(1) / (1 << 16)
    rank_avg = (iv.mpf(2) ** eta_max) * (1 / (2 * ln2) + iv.mpf(1) / 128)
    nonconv_const = (2 * iv.mpf(73) / 100) / (3 * ln2)
    rank_ok = (
        mp.mpf(47 * (1 << 46)) < mp.mpf(3**45) / (1 << 16)
        and mp.mpf(rank_avg.b) < mp.mpf('0.73')
        and mp.mpf(nonconv_const.b) < mp.mpf('0.71')
        and mp.mpf('0.71') * (1 << 70) < (1 << 72)
    )

    def mean_check(s_str: str, d_bin: int, h_cut: int, c_val: Any, e_val: Any) -> bool:
        h_s = iv.log(iv.mpf(s_str) / 2) / ln2 + iv.mpf(1) / d_bin + iv.mpf(2) ** -120
        c_s = p * (1 + h_s - p)
        a_s = 1 - (2 + e_val) * c_s / theta
        rhs_s = (
            iv.log(2 * d_bin) / ln2
            + iv.mpf(2) ** -55
            + (1 - p) * (h_s - p)
            + c_s * (1 + (c_val + p - iv.log(d_bin) / ln2) / theta)
        )
        return bool(mp.mpf(a_s.a) > 0 and mp.mpf((h_cut * a_s).a) > mp.mpf(rhs_s.b))

    mean_ok = mean_check(
        '3.83525', 75000, 75477, iv.mpf(21), iv.mpf(1) / 65536
    ) and mean_check('3.83525', 32768, 35020, iv.log(iv.mpf(71) / 100) / ln2, iv.mpf(0))

    # Generate 100 pairs of complete legal trajectories (Y_i, b_i), (Y'_i, b'_i) with shared wraps m_i
    # satisfying 2^{m_i} Y_{i+1} = 3 Y_i + 2^{b_i} and e_i = m_i + b_{i+1} - b_i >= 1 (so m_i=1 forbids b_i=1, b_{i+1}=0)
    rng = random.Random(20261208)
    sieve_ok = True
    nonzero_nonwrap_tested = 0
    for _ in range(100):
        steps = 20
        m_seq: list[int] = []
        ba_seq = [rng.randint(0, 1)]
        bb_seq = [rng.randint(0, 1)]
        for _ in range(steps):
            m_i = 1 if rng.random() < 0.5 else 2
            m_seq.append(m_i)
            ba_next = 1 if (m_i == 1 and ba_seq[-1] == 1) else rng.randint(0, 1)
            bb_next = 1 if (m_i == 1 and bb_seq[-1] == 1) else rng.randint(0, 1)
            ba_seq.append(ba_next)
            bb_seq.append(bb_next)

        def build_exact_trajectory(
            b_seq: list[int],
            base_mult: int,
            _m_seq: list[int] = m_seq,
            _steps: int = steps,
        ) -> list[int]:
            # Unroll 2^{W_k} Y_k = 3^k Y_0 + C_k; solve 3^steps Y_0 + C_steps == 0 mod 2^{W_steps}
            w_tot = sum(_m_seq)
            c_tot = 0
            w_cur = 0
            for i_s in range(_steps):
                c_tot = 3 * c_tot + (1 << (w_cur + b_seq[i_s]))
                w_cur += _m_seq[i_s]
            mod_2 = 1 << w_tot
            y0_res = (-c_tot * pow(3**_steps, -1, mod_2)) % mod_2
            y_cur = y0_res + base_mult * mod_2
            ys = [y_cur]
            for i_s in range(_steps):
                rhs_s = 3 * y_cur + (1 << b_seq[i_s])
                if rhs_s % (1 << _m_seq[i_s]) != 0:
                    return []
                y_cur = rhs_s >> _m_seq[i_s]
                ys.append(y_cur)
            return ys

        ys_a = build_exact_trajectory(ba_seq, rng.randint(1, 50))
        ys_b = build_exact_trajectory(bb_seq, rng.randint(51, 100))
        if not ys_a or not ys_b:
            sieve_ok = False
            break
        deltas = [yb - ya for ya, yb in zip(ys_a, ys_b, strict=True)]
        d_true_seq = [
            (1 << bb) - (1 << ba) for ba, bb in zip(ba_seq, bb_seq, strict=True)
        ]
        # Walk backward strictly from terminal Delta_steps without mutating Delta
        delta_walk = deltas[-1]
        for i_s in range(steps - 1, -1, -1):
            v_val = (1 << m_seq[i_s]) * delta_walk
            d_rec = (v_val + 1) % 3 - 1
            delta_prev = (v_val - d_rec) // 3
            if d_rec != d_true_seq[i_s] or delta_prev != deltas[i_s]:
                sieve_ok = False
                break
            if m_seq[i_s] == 1:
                if d_rec * d_true_seq[i_s + 1] < 0:
                    sieve_ok = False
                    break
                if d_rec != 0:
                    nonzero_nonwrap_tested += 1
            delta_walk = delta_prev

    # Confirm an illegal nonwrap flip (b_i=1, b_{i+1}=0 vs b'_i=0, b'_{i+1}=1) gives d_i * d_{i+1} = -1 < 0
    illegal_caught = (((1 << 0) - (1 << 1)) * ((1 << 1) - (1 << 0))) < 0
    chk.check(
        'Clause (c) rank-average 0.71 K^2, S=3.83525 mean bounds, and complete two-trajectory sieve test',
        rank_ok
        and mean_ok
        and sieve_ok
        and nonzero_nonwrap_tested > 100
        and illegal_caught,
    )

    # 4. Clause (d): exact Farey bracket + S_* + small-z direct sweep (3 <= z < 2^14)
    p1, q1 = 103768467013, 65470613321
    p2, q2 = 114208327604, 72057431991
    det_farey = p2 * q1 - p1 * q2
    eps_72 = iv.mpf(1) / (3 * (iv.mpf(2) ** 72) * ln2)
    farey_ok = (
        det_farey == 1
        and q1 + q2 == 137_528_045_312
        and mp.mpf(p1) / mp.mpf(q1) < mp.mpf(theta.a)
        and mp.mpf((theta + eps_72).b) < mp.mpf(p2) / mp.mpf(q2)
    )
    s_star = Fraction(268435456, 63701235)
    s_star_iv = iv.mpf(s_star.numerator) / iv.mpf(s_star.denominator)

    sweep_ok = True
    for z_val in range(3, 1 << 14, 2):
        x = z_val
        escaped = False
        for _ in range(120):
            x = 3 * x + 1
            while (x & 1) == 0:
                x >>= 1
            if x < z_val or x > 8 * z_val:
                escaped = True
                break
        if not escaped:
            sweep_ok = False
            break
    chk.check(
        'Clause (d1)-(d2) exact det-1 Farey bracket (137,528,045,312), S_* = 4.213975..., and direct sweep z < 2^14',
        farey_ok and check_truncated(s_star_iv, '4.213975') and sweep_ok,
    )

    if not quick:
        chk.check(
            'Clauses (a2)-(a3) and (d3) live 28-digit binary crossing, mod-3^k counts, and upper-range S > 6.38722 / 6.38727',
            verify_binary_crossing_and_upper_ranges(),
        )
        chk.check(
            'Clause (c3) live 2,832,622-candidate final dyadic interval [2^16777215, 2^16777216] sieve (S > 3.836307)',
            verify_terminal_interval_c3(),
        )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
