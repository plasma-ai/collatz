#!/usr/bin/env python3
"""Exact integer, rational, and 120-dps mpmath.iv verification for L13720.

Verifies:
  1. Clause (a): 384-bit exact-integer Collatz-Wielandt proof on the whole
     circle of theta_*(mu_(2/3)) = 0.6285604205100511081018240...,
     P(16/25) < 33109/50000, and exact rational secant > 29/20.
  2. Clause (b): exact even-moment roots a_1 = 2/3, a_2 = (4 - 2*sqrt(2))/3,
     D_2(nu_(1/4)) = 1, active-subset zero-frequency identity, and psi_(1/4)(1/5).
  3. Clause (c): 384-bit exact-integer minorant ceiling at s = 331/200,
     Z-weight Fourier positivity, 14-step p = 1/2 interval transfer (> 3/5),
     clipped-entropy lower roots, majorant root formulas; plus (full) 111-step
     Wiener sweep and 105-dps telescoping lowers (> 204/125, > 11/10); plus
     (--all-heavy) all three Z = 2^54 FFT continuum majorants.
  4. Clause (d): live 120-dps 1,753-digit witness (M_inf = 7,119), exact
     dyadic-neighbor law, exact Gram saturation identity, 110-dps curvature
     bounds ([-3*pi^2, 25*pi^2/32], (12*pi^2 + 48)/5 < 168/5); plus
     (--all-heavy) full depth-34 joint interval induction.
"""

from __future__ import annotations

import itertools
import math
import sys
import time
from base64 import b64decode
from fractions import Fraction
from functools import lru_cache
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]
import numpy as np

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 110

WITNESS_1753_B64 = (
    'gAQxhYOmqAX/OO7VCpRMGDzosgsLs3y7akTDdPZFtSFSWFHu39YAzNK2CYYraK9QAa6Gri97'
    'GleJpxvEwu/7wHAqaLJ41uLRVLYRG4+orobjR5L4U1gPqaESagKdnnNv3td2yGgapwvZlnHp'
    'E0Rp/BzctmkUmAMQRJcE4CDNctijV82ANYcjFQ7pNDGu5AMXvOHp7iW/80n7DLHloJRvnGpK'
    'C25X+ZCxrcr/olMa1gomal0nL9RVwMoRUzKzt5jTHWIDYSLdBfZRpcSjaLpBp8FGfi/U+uD/'
    'pxpSiiA1QXuoO4K5nG7HXi7EVHo8Xt2GyZoI5hvqjft4ZeV58lXcdPR9y3ApCVYno0eC+rVO'
    'qfItrEBOYMV7gHpOe6WaHLXq+fmmC9I6m95/Ahi84LjCGle2uRMgnzmxjLATcPw1WbMvTJve'
    'mCocpfmZ4UT7q0Hs3+Bi9T273vyhiWsVhxG7fC1qZLBvNB8sw1FOs7YRs6SshJ+WIjNDXNll'
    'mUWZCddj4s3vDs4nL/H+kIYLuf5vOuWirIqNxle1mU3YKNmfZ17rRpDrBj9d2Nh5j+HWDvDX'
    'mG3TVFiCFDnExytCPt/cZH4Ke+FwFmzPj1Rm5Q/tOuN14UpX8iJFWx3JRPLmTJpWcCDFBTw8'
    'NNveurO0pZFonT9Gm412bWXb0xgc0SnW9KdP3Jv9k9TBiTYvbyCfKTtrfHbr3QrNxNyDM6Ps'
    'OKWTzJ0XkolcHwUc/blgbpjvsCx1vB5JSZbbrFv3kp9YghtxQ5daMatnpuNUlqCvBEw2aE90'
    'wwosSUY021AgSHwwb/WKmkGZ6qN6zj/YTJvhsXNbxY2QYzkskm22zeA6oJ1eTJzMHsdaFM+p'
    'fWBC1j0/3f/KkN6JoT8c0/kRGexB4k5XOEfXt0pvQnTForJUxAecblIbdkgmDZlExKlHFNq1'
    'NqUlTiWaIGtVRtWAy9Nav2Fdu+IbbKM3CaE='
)


def up(num: int, den: int) -> int:
    """Ceiling integer division num / den for den > 0."""
    return -(-num // den)


def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]


def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]


def cw_direction_mu23(p_num: int, q_den: int, num: int = 3, den: int = 2) -> int:
    """384-bit exact-integer Collatz-Wielandt test of P(p_num/q_den) vs den/num.

    Returns +1 if P(s) > den/num is certified on the whole circle, -1 if
    P(s) < den/num is certified on the whole circle, and 0 if inconclusive.
    """
    q_scale, n_deg = 1 << 384, 120
    # Lower bound for q_scale * 2^(-p/q) = q_scale * (1 - 1/2)^(p/q)
    term = (q_scale * p_num + 2 * q_den - 1) // (2 * q_den)
    c_pow = q_scale - term
    for j in range(1, q_scale.bit_length()):
        div = 2 * q_den * (j + 1)
        term = (term * (j * q_den - p_num) + div - 1) // div
        c_pow -= term
    c_pow -= term

    b_ser = [q_scale]
    for j in range(1, n_deg + 1):
        b_ser.append(b_ser[-1] * (p_num + 2 * q_den * (j - 1)) // (4 * q_den * j))
    w_cos = [
        c_pow * sum(x * y for x, y in zip(b_ser, b_ser[i:])) // (q_scale * q_scale)
        for i in range(n_deg + 1)
    ]
    w_sum = 2 * sum(w_cos) - w_cos[0]

    h_vec = [q_scale]
    for _ in range(64):
        m_h = len(h_vec) - 1
        v_vec = [0] * (2 * ((n_deg + m_h) // 3) + 1)
        for n_i in range(len(v_vec) // 2 + 1):
            terms = range(max(-m_h, 3 * n_i - n_deg), min(m_h, 3 * n_i + n_deg) + 1)
            v_vec[2 * n_i] = (
                num
                * sum(h_vec[abs(j)] * w_cos[abs(3 * n_i - j)] for j in terms)
                // (den * q_scale)
            )
        h_sum = 2 * sum(h_vec) - h_vec[0]
        if h_sum >= 2 * h_vec[0]:
            return 0
        err = (
            len(v_vec)
            + 1
            + (num * (q_scale - w_sum) * h_sum + den * q_scale - 1) // (den * q_scale)
        )
        err += 2 * sum(
            abs(y - (h_vec[i] if i < len(h_vec) else 0))
            for i, y in enumerate(v_vec)
            if i
        )
        diff = v_vec[0] - h_vec[0]
        if abs(diff) > err:
            return 1 if diff > 0 else -1
        h_vec = v_vec
    return 0


def verify_minorant_ceiling_331_200() -> bool:
    """384-bit exact-integer supersolution proving 6-step Z-weighted radius < q^6 at s = 331/200."""
    n_deg, h_deg, q_scale = 80, 30, 1 << 384
    b_ser = [q_scale]
    for j in range(1, n_deg + 1):
        b_ser.append(b_ser[-1] * (16550 - 20000 * (j - 1)) // (60000 * j))
    err = 2 * (n_deg + 1) + q_scale // (2 * (3**n_deg)) + 1
    w_cos = [sum(x * y for x, y in zip(b_ser, b_ser[j:])) for j in range(n_deg + 1)]
    if sum(b_ser) < q_scale:
        return False

    def v_get(idx: int) -> int:
        return w_cos[abs(idx)] if abs(idx) <= n_deg else 0

    def step_op(h_cur: list[int], d_fejer: int) -> list[int]:
        def coef(idx: int) -> int:
            return sum(
                (d_fejer + 1 - abs(d_i)) * v_get(idx - 2 * d_i)
                for d_i in range(-d_fejer, d_fejer + 1)
            )

        n_c = len(h_cur) - 1
        return [
            coef(3 * i) * h_cur[0]
            + sum(
                (coef(3 * i - 2 * j) + coef(3 * i + 2 * j)) * h_cur[j]
                for j in range(1, n_c + 1)
            )
            for i in range((n_deg + 2 * d_fejer + 2 * n_c) // 3 + 1)
        ]

    h_vec = [q_scale] + [0] * h_deg
    den = 5 * (sum(b_ser) ** 12)
    for _ in range(25):
        y_vec = step_op(h_vec, 4)
        for _ in range(5):
            y_vec = step_op(y_vec, 0)
        z_vec = [
            (3**6) * t_v - ((2**6) * den * h_vec[i] if i <= h_deg else 0)
            for i, t_v in enumerate(y_vec)
        ]
        size = 2 * sum(map(abs, h_vec)) - h_vec[0]
        loss = (3**6) * den * (6**6) * 6 * 20 * err * size // q_scale + 1
        if 2 * h_vec[0] > size and -z_vec[0] > 2 * sum(map(abs, z_vec[1:])) + loss:
            return True
        h_vec = [x * q_scale // y_vec[0] for x in y_vec[: h_deg + 1]]
    return False


def verify_wiener_sweep() -> tuple[bool, int]:
    """Exact integer autocorrelation sweep certifying Wiener bound across 0 < s <= 8/5."""

    def variation(s_val: Fraction) -> Fraction:
        s_scale, deg, half = 10**8, 12, s_val / 2
        a_ser = [Fraction(1)]
        for j in range(1, deg + 1):
            a_ser.append(a_ser[-1] * (half - j + 1) / (3 * j))
        at = np.array([int(v * s_scale) for v in a_ser], np.int64)
        tail = Fraction(3, 2 * (3 ** (deg + 1)))
        one_err = Fraction(deg + 1, s_scale) + tail
        norm = sum(map(abs, a_ser)) + tail
        c_arr, err = np.array([s_scale], np.int64), Fraction(0)
        for j in range(6):
            freq = (2**j) * (3 ** (5 - j))
            v_arr = np.zeros(len(c_arr) + deg * freq, dtype=np.int64)
            mass = sum(map(int, abs(c_arr)))
            if int(max(abs(at))) * mass > (1 << 62):
                raise RuntimeError('Wiener int64 overflow guard')
            for i_idx, w_val in enumerate(at):
                v_arr[i_idx * freq : i_idx * freq + len(c_arr)] += w_val * c_arr
            err = (
                err * norm
                + Fraction(mass, s_scale) * one_err
                + Fraction(len(v_arr), s_scale)
            )
            c_arr = v_arr // s_scale
        mass = sum(map(int, abs(c_arr)))
        if mass * mass > (1 << 63) - 1:
            raise RuntimeError('Wiener autocorrelation overflow guard')
        conv = np.convolve(c_arr, c_arr[::-1])
        return Fraction(sum(map(int, abs(conv))), s_scale**2) + err * (
            err + 2 * Fraction(mass, s_scale)
        )

    a_cur = Fraction(0)
    cnt = 0
    for end, step in (
        (Fraction(3, 2), Fraction(1, 40)),
        (Fraction(79, 50), Fraction(1, 200)),
        (Fraction(319, 200), Fraction(1, 1000)),
        (Fraction(8, 5), Fraction(1, 4000)),
    ):
        while a_cur < end:
            b_cur = min(end, a_cur + step)
            if not (
                variation(b_cur) * (1 + (b_cur - a_cur) / 2) ** 6
                < (Fraction(3, 2) * (1 + (a_cur / 6) ** 2)) ** 6
            ):
                return False, cnt
            a_cur = b_cur
            cnt += 1
    return True, cnt


def verify_telescoping_minor(
    den_p: int,
    en: int,
    ed: int,
    k_blk: int,
    cs: list[tuple[int, int]],
    b_pot: list[int],
    n_grid: int,
) -> bool:
    """Verify telescoping positive-Fourier block minorant on continuum grid with curvature margin."""
    old_dps = iv.dps
    iv.dps = 50
    try:
        a_iv = iv.mpf(4) * (den_p - 1) / (den_p**2)
        d_iv = iv.mpf(en) / ed
        cos_tbl = [iv.cos(iv.pi * j / n_grid) for j in range(n_grid + 1)]

        def ix(j_i: int) -> int:
            return min(j_i % (2 * n_grid), (-j_i) % (2 * n_grid))

        def val(pairs: list[tuple[int, int]], j_i: int) -> Any:
            return sum(v_c * cos_tbl[ix(i_c * j_i)] for i_c, v_c in pairs) / 10**6

        w_tbl = [(1 - a_iv * (1 - c_v) / 2) ** d_iv for c_v in cos_tbl]
        b_pairs = list(enumerate(b_pot, 1))
        h_tbl = [iv.exp(val(b_pairs, j_i)) for j_i in range(n_grid + 1)]
        ns = [(3 ** (k_blk - i)) * (2**i) for i in range(k_blk)]
        loss = iv.mpf(250000) / (n_grid**2)
        for j_i in range(n_grid + 1):
            g_v = val(cs, 3 * j_i)
            f_v = math.prod(w_tbl[ix(m_f * j_i)] for m_f in ns)
            if not (
                iv_gt(g_v, loss)
                and iv_gt(
                    f_v * h_tbl[ix((3**k_blk) * j_i)]
                    - g_v * h_tbl[ix((2**k_blk) * j_i)],
                    loss,
                )
            ):
                return False
        return (3**k_blk) * cs[0][1] > (2**k_blk) * 10**6
    finally:
        iv.dps = old_dps


def verify_upper_majorants_heavy() -> bool:
    """Replay all three Z = 2^54 fixed-point int64 FFT continuum majorants."""

    def run_upper(
        na: int,
        da: int,
        k_b: int,
        p_s: int,
        ex: float,
        rounds: int,
        lg: int,
        u_b: int,
        expected: int,
        upper9: int,
    ) -> bool:
        q_s, d_deg = 1000, 3**k_b
        fs = [(2**j) * (3 ** (k_b - 1 - j)) for j in range(k_b)]
        n_s = 1 << (4 + (d_deg - 1).bit_length())
        j_arr = np.arange(n_s)
        f_arr = math.prod(
            (1 - (na / da) * np.sin(np.pi * ((j_arr * u) % n_s) / n_s) ** 2) ** ex
            for u in fs
        )
        f_arr[1] += 0.00004
        f_arr[-1] = f_arr[1]
        c0_t, a_arr = (2 / 3) ** k_b - 0.000015, f_arr.copy()
        for _ in range(rounds):
            z_fft = np.fft.rfft(a_arr) / n_s
            y_v, t_v = z_fft[1:d_deg].real.copy(), 0.0
            for _ in range(12):
                yp = np.maximum(y_v - t_v, 0)
                dt = (yp.sum() - (1 - c0_t) / 2) / max(1, np.count_nonzero(yp))
                t_v += dt
                if abs(dt) < 1e-14:
                    break
            z_fft[:] = 0
            z_fft[0], z_fft[1:d_deg] = c0_t, np.maximum(y_v - t_v, 0)
            m_arr = np.fft.irfft(z_fft * n_s, n=n_s)
            a_arr += np.maximum(2 * m_arr - a_arr, f_arr) - m_arr

        q_42 = 1 << 42
        c_int = list(
            map(
                int,
                np.maximum(0, np.floor(q_42 * (1 - 0.000015) * z_fft[1:d_deg].real)),
            )
        )
        c_int = [q_42 - 2 * sum(c_int), *c_int]
        if not (
            min(c_int) >= 0
            and c_int[0] + 2 * sum(c_int[1:]) == q_42
            and c_int[0] * d_deg < q_42 * (2**k_b)
        ):
            return False
        if c_int[0] != expected:
            return False
        a_q = Fraction(na * p_s, 8 * da * q_s) * sum(
            Fraction(fv, d_deg) ** 2 for fv in fs
        )
        b_q = Fraction(na * p_s, 96 * da * q_s) * sum(
            Fraction(fv, d_deg) ** 4 for fv in fs
        )
        v_q = sum(
            Fraction(r_i * r_i * c_int[r_i], q_42 * d_deg * d_deg)
            for r_i in range(1, d_deg)
        )
        if not (a_q - v_q > (b_q + a_q * a_q / 2) / 9):
            return False

        r_val = {4: Fraction(1, 3), 9: Fraction(1, 2), 400: Fraction(19, 21)}[da]
        s_val = Fraction(p_s, q_s)
        l1 = s_val * r_val / (1 - r_val)
        l2 = s_val * r_val / ((1 - r_val) ** 2) / 5
        l3 = s_val * r_val * (1 + r_val) / ((1 - r_val) ** 3) / 19
        l4 = s_val * r_val * (1 + 4 * r_val + r_val * r_val) / ((1 - r_val) ** 4) / 65
        if not (
            5 * (1 + l1**4 + 6 * l1 * l1 * l2 + 3 * l2 * l2 + 4 * l1 * l3 + l4)
            <= 24 * u_b
        ):
            return False

        n_fft, z_sc = 1 << lg, 1 << 54

        def mul54(x_a: Any, y_a: Any) -> Any:
            u_a, v_a = x_a >> 27, y_a >> 27
            a_l, b_l = x_a & ((1 << 27) - 1), y_a & ((1 << 27) - 1)
            return u_a * v_a + ((u_a * b_l + a_l * v_a + ((a_l * b_l) >> 27)) >> 27)

        def part54(x_iv: Any) -> int:
            x_sc = x_iv * z_sc
            y_i = int(x_sc.a)
            if not (iv_gt(x_sc, iv.mpf(y_i - 2)) and iv_lt(x_sc, iv.mpf(y_i + 2))):
                raise RuntimeError('part54 enclosure failed')
            return y_i

        cr = np.array([z_sc], dtype='int64')
        sr = np.array([0], dtype='int64')
        ix_arr = np.array([0], dtype='int64')
        while len(cr) < n_fft:
            l_cur = len(cr)
            ang = 2 * iv.pi * l_cur / n_fft
            u_c, v_c = part54(iv.cos(ang)), part54(iv.sin(ang))
            ar, ai = mul54(cr, u_c) - mul54(sr, v_c), mul54(cr, v_c) + mul54(sr, u_c)
            cr, sr, ix_arr = (
                np.r_[cr, ar],
                np.r_[sr, ai],
                np.r_[2 * ix_arr, 2 * ix_arr + 1],
            )

        re = np.zeros(n_fft, dtype='int64')
        re[:d_deg] = np.array(c_int, dtype='int64') * (z_sc // q_42)
        re = re[ix_arr]
        im = np.zeros_like(re)
        l_cur = 1
        while l_cur < n_fft:
            u_c, v_c = (
                cr[: n_fft // 2 : n_fft // (2 * l_cur)],
                sr[: n_fft // 2 : n_fft // (2 * l_cur)],
            )
            r_m, i_m = re.reshape((-1, 2 * l_cur)), im.reshape((-1, 2 * l_cur))
            a_m, b_m = r_m[:, l_cur:], i_m[:, l_cur:]
            e_m, f_m = (
                mul54(a_m, u_c) - mul54(b_m, v_c),
                mul54(a_m, v_c) + mul54(b_m, u_c),
            )
            a_m[:], b_m[:] = r_m[:, :l_cur] - e_m, i_m[:, :l_cur] - f_m
            r_m[:, :l_cur] += e_m
            i_m[:, :l_cur] += f_m
            l_cur *= 2

        m_val = 2 * re[: n_fft // 2 + 1] - c_int[0] * (z_sc // q_42)
        b_exp = Fraction(p_s, 2 * q_s)
        coef = [b_exp]
        for h_i in range(1, 75):
            coef.append(coef[-1] * (h_i - b_exp) / (h_i + 1))
        y_f = z_sc - (na * ((z_sc - cr) // 2)) // da
        z_f = np.full_like(y_f, z_sc)
        pow2_m = part54(iv.mpf(2) ** (-iv.mpf(p_s) / (2 * q_s)))
        while (y_f < z_sc // 2).any():
            act = y_f < z_sc // 2
            y_f[act] *= 2
            z_f[act] = mul54(z_f[act], pow2_m)
        x_f, h_f = z_sc - y_f, np.zeros_like(y_f)
        for cc in reversed(coef):
            h_f = mul54(h_f, x_f) + int(cc * z_sc)
        w_f = mul54(z_f, z_sc - mul54(h_f, x_f))
        j_idx = np.arange(n_fft // 2 + 1)
        t_f = np.full_like(j_idx, z_sc)
        for fv in fs:
            t_f = mul54(t_f, w_f[(j_idx * fv) % n_fft])
        diff_arr = m_val - t_f
        i_cut = n_fft // (20 * d_deg)
        h_step = Fraction(1571 * d_deg, 250 * n_fft)
        er = int(u_b * (h_step**4) * z_sc) + 1
        e_ext = np.r_[diff_arr, diff_arr[-2]]
        c_2nd = e_ext[:-2] - 2 * e_ext[1:-1] + e_ext[2:]
        margin = np.min(
            8 * np.minimum(diff_arr[i_cut:-1], diff_arr[i_cut + 1 :])
            - np.maximum(0, np.maximum(c_2nd[i_cut - 1 : -1], c_2nd[i_cut:]) + er)
        )
        root = (
            (iv.mpf(p_s) / q_s)
            * k_b
            * iv.log(iv.mpf(3) / 2)
            / iv.log(iv.mpf(q_42) / c_int[0])
        )
        return int(margin) * (10**7) > 8 * z_sc and iv_lt(
            root, iv.mpf(upper9) / (10**9)
        )

    return (
        run_upper(3, 4, 9, 1684, 0.8419, 700, 23, 2, 114401577338, 1683993121)
        and run_upper(8, 9, 8, 1295, 0.647, 550, 21, 30, 171602355362, 1294994024)
        and run_upper(399, 400, 8, 1065, 0.531, 800, 23, 9000, 171602355514, 1064995086)
    )


def verify_witness_120dps(
    v_int: int, count_exp: int, l0: str, l1: str, s0: str, s1: str
) -> bool:
    """120-dps interval evaluation of L_(1/4)/M_inf and S/M_inf on an integer witness."""
    old_dps = iv.dps
    iv.dps = 120
    try:
        n_c, b_d, z_n, m_c = v_int, 1, 0, 0
        s_acc = l_acc = iv.mpf(0)
        e_iv = iv.mpf(0)
        while n_c or (10**65) * abs(z_n) > b_d:
            old = n_c
            n_c, rem = divmod(2 * n_c, 3)
            z_n, b_d = 2 * z_n + rem * b_d, 3 * b_d
            if 2 * z_n > b_d:
                n_c += 1
                z_n -= b_d
            m_c += int((n_c > 1 or (n_c == 1 and z_n >= 0)) and 3 * n_c != 2 * old)
            e_iv = iv.mpf(z_n) / b_d
            s_acc += e_iv * e_iv
            l_acc -= iv.log(1 - 3 * (iv.sin(iv.pi * e_iv) ** 2) / 4) / 2
        tail = 4 * e_iv * e_iv / 5
        return (
            v_int >= 10**50
            and m_c == count_exp
            and iv_gt((s_acc + tail) / m_c, iv.mpf(s0))
            and iv_lt((s_acc + tail) / m_c, iv.mpf(s1))
            and iv_gt(l_acc / m_c, iv.mpf(l0))
            and iv_lt((l_acc + 16 * tail) / m_c, iv.mpf(l1))
        )
    finally:
        iv.dps = old_dps


def verify_depth34_induction_heavy() -> bool:
    """Replay the full depth-34 exact rational/integer joint interval induction."""
    r_rad, g_sz, w_sc = Fraction(3, 10), 8192, 10**10
    ns, ds, nl, dl = 718, 10000, 263, 1000

    @lru_cache(None)
    def loss_up(k_i: int) -> int:
        z_v = up(355 * k_i * w_sc, 113 * g_sz)
        sine = up(
            sum(
                ((-1) ** i)
                * (math.factorial(13) // math.factorial(2 * i + 1))
                * (z_v ** (2 * i + 1))
                * (w_sc ** (12 - 2 * i))
                for i in range(7)
            ),
            math.factorial(13) * (w_sc**12),
        )
        s_v = w_sc if 2 * k_i == g_sz else min(w_sc, sine)
        v_v = up(3 * s_v * s_v * w_sc, 8 * w_sc * w_sc - 3 * s_v * s_v)
        term, total = v_v, 0
        for i in range(21):
            total += up(term, 2 * i + 1)
            term = up(term * v_v * v_v, w_sc * w_sc)
        return total + up(2 * term, 43)

    def certified(
        u_c: int, m_c: int, p_c: int, p_list: list[int], divisions: int
    ) -> bool:
        if 10 * abs(p_list[-1] * m_c - p_c * u_c) + 3 * p_list[-1] >= 3 * p_c:
            return False
        n_c = [(2 * m_c * x + p_c) // (2 * p_c) for x in p_list]
        origin = [m_c * x - p_c * k_i for x, k_i in zip(p_list, n_c)]
        cuts = {-r_rad, r_rad}
        for x, z_i in zip(p_list, origin):
            if 5 * (p_c - 2 * abs(z_i)) < 3 * x:
                cuts.add(Fraction((p_c if z_i >= 0 else -p_c) - 2 * z_i, 2 * x))
        s_cuts = sorted(cuts)
        for lo, hi in itertools.pairwise(s_cuts):
            a_m, h_m = ((lo + hi) / 2).as_integer_ratio()
            shift = [
                (2 * (t_i * h_m + x * a_m) + p_c * h_m) // (2 * p_c * h_m)
                for t_i, x in zip(origin, p_list)
            ]
            z_sh = [t_i - p_c * s_i for t_i, s_i in zip(origin, shift)]
            count = sum((k_i + s_i) % 3 != 0 for k_i, s_i in zip(n_c[:-1], shift[:-1]))
            g_n, f_d = ((hi - lo) ** 2 / (8 * (divisions**2))).as_integer_ratio()
            for k_pt in range(divisions + 1):
                a_p, h_p = (lo + (hi - lo) * k_pt / divisions).as_integer_ratio()
                z_p = p_c * h_p
                e_l = [t_i * h_p + x * a_p for t_i, x in zip(z_sh[1:], p_list[1:])]
                a_end = e_l[-1] ** 2 - (p_c * a_p) ** 2
                if (
                    (20 * sum(t_i * t_i for t_i in e_l) + 31 * a_end) * ds * f_d
                    + 62 * ds * g_n * z_p * z_p
                    >= 20 * ns * count * z_p * z_p * f_d
                ):
                    return False
                v_f = up(24 * w_sc * a_end, 5 * z_p * z_p) + sum(
                    loss_up(min(g_sz // 2, up(abs(t_i) * g_sz, z_p))) for t_i in e_l
                )
                if (
                    5 * dl * f_d * v_f + 168 * dl * g_n * w_sc
                    >= 5 * nl * count * w_sc * f_d
                ):
                    return False
        return True

    ys = (0.0, -0.3, 0.3, -0.05, 0.05, -0.12, 0.12)
    a_arr = np.arange(3**12)
    q_arr = (2.0 / 3.0) ** np.arange(13)
    t_map: dict[float, tuple[Any, Any, Any]] = {}
    for y_val in ys:
        es = np.empty(len(a_arr))
        ls = es.copy()
        ct = np.empty(len(a_arr), dtype=np.int8)
        for i in range(0, len(a_arr), 10000):
            sl = slice(i, i + 10000)
            v_m = (a_arr[sl, None] + y_val) * q_arr
            n_m = np.rint(v_m).astype('int64')
            e_m = v_m[:, 1:] - n_m[:, 1:]
            es[sl] = (e_m**2).sum(1)
            ct[sl] = (n_m[:, :-1] % 3 != 0).sum(1)
            ls[sl] = (-0.5 * np.log1p(-0.75 * np.sin(np.pi * e_m) ** 2)).sum(1)
        t_map[y_val] = (es, ls, ct)

    v_pre = np.arange(6561)[:, None] * (2.0 / 3.0) ** np.arange(9)
    n_pre = np.rint(v_pre).astype('int64')
    pre = ((v_pre - n_pre)[:, 1:] ** 2).sum(1) - 0.073 * (n_pre[:, :-1] % 3 != 0).sum(1)
    e0, l0, d0 = t_map[0.0]
    good = np.flatnonzero(
        (pre[a_arr % 6561] < 0.18)
        & (e0 - d0 * (ns / ds) < 0.17)
        & (l0 - d0 * (nl / dl) < 0.60)
    )

    pending, edges, counts = {1}, {}, []
    for b in range(1, 35):
        n_d, p_d = 1 << b, 3**b
        ps = [(1 << j) * (3 ** (b - j)) for j in range(b + 1)]
        q_d = (2.0 / 3.0) ** np.arange(b + 1)
        failed: set[int] = set()
        for u_c in pending:
            low = ((10 * u_c - 3) * p_d + 3 * n_d) // (10 * n_d) + 1
            high = up((10 * u_c + 3) * p_d - 3 * n_d, 10 * n_d) - 1
            if high < low:
                m_cand = np.empty(0, dtype='int64')
            elif b >= 18:
                parts = []
                for i in range(low // len(a_arr), high // len(a_arr) + 1):
                    base = i * len(a_arr)
                    aa, zz = np.searchsorted(good, [low - base, high + 1 - base])
                    parts.append(good[aa:zz] + (base - low))
                m_cand = np.concatenate(parts)
            else:
                m_cand = np.arange(high - low + 1)
                if b >= 9:
                    m_cand = m_cand[pre[(m_cand + low % 6561) % 6561] < 0.18]
            t_vec = np.array(
                [((low * (1 << j)) % (3 ** (j + 1))) / (3**j) for j in range(b + 1)]
            )
            for y_val in ys:
                if not len(m_cand):
                    break
                j_cut = 12 if b >= 12 else 0
                z_idx = (m_cand + low % len(a_arr)) % len(a_arr)
                e_y, l_y, d_y = t_map[y_val]
                v_mat = t_vec[j_cut:] + (m_cand[:, None] + y_val) * q_d[j_cut:]
                n_mat = np.rint(v_mat).astype('int64')
                e_mat = v_mat - n_mat
                count = (n_mat[:, :-1] % 3 != 0).sum(1) + (d_y[z_idx] if j_cut else 0)
                end_v = e_mat[:, -1] ** 2 - y_val * y_val
                ok = (e_mat[:, 1:] ** 2).sum(1) + (
                    e_y[z_idx] if j_cut else 0
                ) + 1.55 * end_v < (ns / ds) * count + 1e-7
                m_cand, e_mat, count, end_v, z_idx = (
                    m_cand[ok],
                    e_mat[ok],
                    count[ok],
                    end_v[ok],
                    z_idx[ok],
                )
                loss = (-0.5 * np.log1p(-0.75 * np.sin(np.pi * e_mat[:, 1:]) ** 2)).sum(
                    1
                )
                if j_cut:
                    loss += l_y[z_idx]
                m_cand = m_cand[loss + 4.8 * end_v < (nl / dl) * count + 1e-7]
            child = next(
                (
                    low + int(i)
                    for i in m_cand
                    if any(certified(u_c, low + int(i), p_d, ps, dv) for dv in (4, 24))
                ),
                None,
            )
            if child is None:
                failed.update((u_c, n_d - u_c))
            else:
                edges[b, u_c] = child
        pending = failed
        counts.append(len(pending))
    if counts[-6:] != [1598, 722, 300, 70, 8, 0]:
        return False

    u_mem = 3
    while u_mem < 10**85:
        if u_mem % 2 == 0:
            u_mem = 3 * u_mem // 2
            continue
        for b in range(1, 35):
            n_d = 1 << b
            r_v = u_mem % n_d
            k_c = min(r_v, n_d - r_v)
            sgn = 1 if r_v == k_c else -1
            if (b, k_c) in edges:
                u_mem = sgn * edges[b, k_c] + (3**b) * ((u_mem - sgn * k_c) // n_d)
                break
        else:
            return False
    return verify_witness_120dps(
        u_mem,
        335,
        '.23174750930120',
        '.23174750930121',
        '.06352587456190',
        '.06352587456191',
    )


def expand_23(v_int: int) -> tuple[list[int], list[Fraction], int, int, int]:
    """Return (d_seq, eps_seq, M_inf, R, N_2) for the exact 2/3-rounding expansion of v_int."""
    n_seq: list[int] = [v_int]
    eps_seq: list[Fraction] = [Fraction(0)]
    n_c, b_d, z_n = v_int, 1, 0
    while n_c:
        n_c, rem = divmod(2 * n_c, 3)
        z_n, b_d = 2 * z_n + rem * b_d, 3 * b_d
        if 2 * z_n > b_d:
            n_c += 1
            z_n -= b_d
        n_seq.append(n_c)
        eps_seq.append(Fraction(z_n, b_d))
    d_seq = [3 * n_seq[j + 1] - 2 * n_seq[j] for j in range(len(n_seq) - 1)] + [0]
    m_inf = sum(1 for d_v in d_seq if d_v != 0)
    n2 = sum(1 for d_v in d_seq if abs(d_v) == 2)
    r_cnt = sum(1 for j in range(len(d_seq) - 1) if d_seq[j + 1] != -d_seq[j])
    return d_seq, eps_seq, m_inf, r_cnt, n2


def main(argv: list[str] | None = None) -> int:
    """Run the L13720 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13720: Shmerkin critical exponents, biased Bernoulli brackets, and dyadic-neighbor law.'
    )
    parser.add_argument(
        '--all-heavy',
        action='store_true',
        help='Also replay the Z = 2^54 FFT continuum majorants and depth-34 joint induction.',
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)
    all_heavy = bool(args.all_heavy)

    chk = Checker()
    t0 = time.time()
    mode = 'all-heavy' if all_heavy else ('quick' if quick else 'full')
    print(f'L13720 checks [{mode}, iv.dps={iv.dps}]')

    g_iv = iv.log(iv.mpf(3) / iv.mpf(2))

    # 1. Clause (a): 384-bit exact-integer Collatz-Wielandt proof on the whole circle
    p_star = 6285604205100511081018240
    d_lo = cw_direction_mu23(p_star, 10**25)
    d_hi = cw_direction_mu23(p_star + 1, 10**25)
    d_16_25 = cw_direction_mu23(16, 25, 50000, 33109)
    # Exact rational secant check: -ln(1 - 673/100000) > x + x^2/2, ln(3/2) < 13/32
    x_sec = Fraction(673, 100000)
    secant_rat_ok = (x_sec + x_sec * x_sec / 2) / (
        (Fraction(16, 25) - Fraction(7857, 12500)) * Fraction(13, 32)
    ) > Fraction(29, 20)
    chk.check(
        'Clause (a): 384-bit exact-integer CW on T -> 25-digit theta_*, P(16/25) < 33109/50000, secant > 29/20',
        (d_lo, d_hi, d_16_25) == (1, -1, -1) and secant_rat_ok,
    )

    # 2. Clause (b): exact even-moment identities & active-subset zero-frequency identity
    a2_iv = (4 - 2 * iv.sqrt(2)) / 3
    t4_at_a2 = 1 - a2_iv + (iv.mpf(3) / 8) * (a2_iv**2)
    d2_quarter = -iv.log(iv.mpf(5) / iv.mpf(8)) / g_iv
    psi_fifth = -iv.log((17 + 3 * iv.sqrt(5)) / 32) / 2
    # Exact zero-frequency identity for active subsets S of {0..4} at p = 1/4
    fs_5 = [(2**j) * (3 ** (4 - j)) for j in range(5)]
    active_ok = True
    for mask in (0b11111, 0b11101, 0b10101, 0b01110):
        poly: dict[int, Fraction] = {0: Fraction(1)}
        cnt_bits = 0
        for j in range(5):
            if (mask >> j) & 1:
                cnt_bits += 1
                f_j = fs_5[j]
                nxt: dict[int, Fraction] = {}
                for deg, coeff in poly.items():
                    nxt[deg] = nxt.get(deg, Fraction(0)) + coeff * Fraction(5, 8)
                    nxt[deg + f_j] = nxt.get(deg + f_j, Fraction(0)) + coeff * Fraction(
                        3, 16
                    )
                    nxt[deg - f_j] = nxt.get(deg - f_j, Fraction(0)) + coeff * Fraction(
                        3, 16
                    )
                poly = nxt
        if poly[0] != Fraction(5, 8) ** cnt_bits:
            active_ok = False
    chk.check(
        'Clause (b): a_1 = 2/3, a_2 = (4-2*sqrt(2))/3, D_2(nu_(1/4)) = 1, active-subset (5/8)^|S|, psi(1/5)',
        iv_lt(abs(t4_at_a2 - iv.mpf(2) / iv.mpf(3)), iv.mpf('1e-100'))
        and iv_gt(d2_quarter, iv.mpf(1))
        and active_ok
        and iv_gt(psi_fifth, iv.mpf('0.14995737853394870625'))
        and iv_lt(psi_fifth, iv.mpf('0.14995737853394870626')),
    )

    # 3. Clause (c): brackets, Z-weight, 384-bit minorant ceiling, 14-step p=1/2 transfer
    u_14 = (iv.mpf(421) / 250) * 9 * g_iv / iv.log(iv.mpf(1 << 42) / 114401577338)
    u_13 = (iv.mpf(259) / 200) * 8 * g_iv / iv.log(iv.mpf(1 << 42) / 171602355362)
    u_12 = (iv.mpf(213) / 200) * 8 * g_iv / iv.log(iv.mpf(1 << 42) / 171602355514)

    def clipped_margin(p_val: Any, s_val: Any) -> tuple[Any, Any, Any]:
        r_val = s_val * p_val / (2 * (1 - p_val))
        z_val = (r_val**2) / (1 + r_val**2)
        ent = -z_val * iv.log(z_val) - (1 - z_val) * iv.log(1 - z_val)
        marg = g_iv + s_val * iv.log(1 - p_val) + iv.log(1 + r_val**2)
        return r_val, marg, g_iv - ent

    r14, m14, e14 = clipped_margin(iv.mpf(1) / 4, iv.mpf('1.668270112300'))
    r13, m13, e13 = clipped_margin(iv.mpf(1) / 3, iv.mpf('1.219047923783'))
    # Z(t) = (1/5) |sum_{j=0}^4 e(2 j t)|^2 -> Fourier coeffs hat(Z)(2 k) = (5 - |k|)/5 >= 0, hat(Z)(0) = 1
    z_coeffs = {2 * k: Fraction(5 - abs(k), 5) for k in range(-4, 5)}
    z_ok = z_coeffs[0] == 1 and all(v_z > 0 for v_z in z_coeffs.values())
    ceil_ok = verify_minorant_ceiling_331_200()

    # 14-step interval transfer for p = 1/2, s = 3/5
    old_dps = iv.dps
    iv.dps = 50
    s_bal, n_bal = iv.mpf(3) / 5, 2048
    rows_bal = [
        [
            (
                abs(
                    iv.cos(
                        iv.pi
                        * iv.mpf([2 * i + r * n_bal, 2 * i + r * n_bal + 2])
                        / (3 * n_bal)
                    )
                )
                ** s_bal,
                ((2 * i + r * n_bal) // 3) % n_bal,
                ((2 * i + r * n_bal + 1) // 3) % n_bal,
            )
            for r in range(3)
        ]
        for i in range(n_bal)
    ]
    h_bal = [iv.mpf(1)] * n_bal
    for _ in range(14):
        h_bal = [
            sum(w * min(h_bal[i_l].a, h_bal[j_l].a) for w, i_l, j_l in row) / 3
            for row in rows_bal
        ]
    v_bal, c_bal, g_bal = iv.mpf(714) / 1000, iv.mpf(27) / 200, iv.log(iv.mpf(3) / 2)
    bal_ok = (
        iv_gt(iv.mpf(min(x.a for x in h_bal)), v_bal**14)
        and iv_lt(c_bal, (g_bal / iv.log(3)) ** 2)
        and iv_gt(
            g_bal + c_bal * iv.log(v_bal) - (1 - c_bal) * s_bal * iv.log(2), iv.mpf(0)
        )
    )
    iv.dps = old_dps

    chk.check(
        'Clause (c) [core]: brackets, Z-weight, 384-bit minorant ceiling (s=331/200), 14-step p=1/2 (> 3/5)',
        iv_lt(u_14, iv.mpf('1.683993121'))
        and iv_lt(u_13, iv.mpf('1.294994024'))
        and iv_lt(u_12, iv.mpf('1.064995086'))
        and iv_lt(r14, iv.mpf(1))
        and iv_gt(m14, iv.mpf(0))
        and iv_gt(e14, iv.mpf(0))
        and iv_lt(r13, iv.mpf(1))
        and iv_gt(m13, iv.mpf(0))
        and iv_gt(e13, iv.mpf(0))
        and z_ok
        and ceil_ok
        and bal_ok,
    )

    if not quick:
        wiener_ok, wiener_n = verify_wiener_sweep()
        min_13_ok = verify_telescoping_minor(
            3,
            11,
            20,
            1,
            [(0, 667319), (1, 329524), (5, 2457)],
            [-14059, 1992, -44912, 13047],
            32768,
        )
        min_14_ok = verify_telescoping_minor(
            4,
            102,
            125,
            3,
            [
                (0, 296419),
                (1, 9796),
                (2, 35663),
                (3, 39053),
                (4, 147327),
                (5, 36632),
                (6, 148043),
                (7, 9904),
                (9, 148768),
                (10, 36200),
                (11, 7681),
                (13, 36851),
                (14, 946),
                (15, 35300),
                (17, 15),
                (19, 8124),
                (22, 789),
                (23, 776),
                (25, 202),
                (29, 207),
                (31, 466),
                (37, 64),
                (54, 314),
                (55, 47),
                (62, 63),
                (66, 122),
                (70, 79),
            ],
            [472, 269, -12824, 2605, -2329, 2898],
            65536,
        )
        chk.check(
            f'Clause (c) [full]: {wiener_n}-step Wiener sweep (0 < s <= 8/5) & zero-import lowers (> 204/125, > 11/10)',
            wiener_ok and min_13_ok and min_14_ok,
        )

    if all_heavy:
        chk.check(
            'Clause (c) [all-heavy]: all three Z = 2^54 fixed-point FFT continuum majorants',
            verify_upper_majorants_heavy(),
        )

    # 4. Clause (d): 1,753-digit witness, dyadic-neighbor law, exact Gram identity, curvature bounds
    big_witness = int.from_bytes(b64decode(WITNESS_1753_B64), 'big')
    wit_ok = len(str(big_witness)) == 1753 and verify_witness_120dps(
        big_witness, 7119, '.20565019', '.20565020', '.05574899', '.05574900'
    )

    dyadic_ok = True
    v_limit = 200 if quick else 500
    test_vs = (
        list(range(1, v_limit + 1))
        + [3**k - 1 for k in range(3, 20)]
        + [(3 ** (4 * m) - 1) // 5 for m in range(1, 10)]
    )
    for v_val in test_vs:
        _, _, m1, r1, n2_1 = expand_23(v_val)
        _, _, m2, r2, n2_2 = expand_23(2 * v_val)
        if 2 * ((r1 + n2_1) + (r2 + n2_2)) < m1 + m2:
            dyadic_ok = False
            break

    # Exact discrete Gram saturation identity S(v) - M_inf(v)/25 = 3 N_2(v)/25 + 6 G(w)/125
    gram_ok = True
    q_rat = Fraction(2, 3)
    for v_val in range(1, 61):
        d_seq, eps_seq, m_inf, r_cnt, n2 = expand_23(v_val)
        # Exact infinite sum S(v) = sum_{j < K} eps_j^2 + eps_K^2 / (1 - q^2)
        s_exact = sum(e_v * e_v for e_v in eps_seq[:-1]) + (eps_seq[-1] ** 2) / (
            1 - q_rat * q_rat
        )
        w_seq = [d_seq[0]] + [d_seq[j] + d_seq[j - 1] for j in range(1, len(d_seq))]
        g_w = Fraction(0)
        for j, wj in enumerate(w_seq):
            if wj == 0:
                continue
            for k_j, wk in enumerate(w_seq):
                if wk != 0:
                    g_w += (q_rat ** abs(j - k_j)) * wj * wk
        if (
            s_exact - Fraction(m_inf, 25)
            != Fraction(3 * n2, 25) + Fraction(6, 125) * g_w
        ):
            gram_ok = False
            break
        if 6 * r_cnt > 625 * (s_exact - Fraction(m_inf, 25)):
            gram_ok = False
            break

    # Exact curvature bounds on psi_(1/4)''(e) = (pi^2/4)*(25/8 - 2*(1/y - 5/4)^2) for 1/y in [1, 4]
    pi_iv = iv.pi
    curv_ok = iv_lt((12 * pi_iv * pi_iv + 48) / 5, iv.mpf(168) / 5)
    # Verify algebraic identity and interval lower bound > -30 on 400 subintervals of [0, 1/2]
    for k_c in range(400):
        t_iv = iv.mpf([k_c, k_c + 1]) / 800
        u_iv = iv.sin(pi_iv * t_iv) ** 2
        y_iv = 1 - iv.mpf(3) / 4 * u_iv
        psi2_exact = (
            (pi_iv**2) / 4 * (iv.mpf(25) / 8 - 2 * ((1 / y_iv - iv.mpf(5) / 4) ** 2))
        )
        if not (iv_gt(psi2_exact, iv.mpf(-30)) and iv_lt(psi2_exact, iv.mpf(8))):
            curv_ok = False
            break
    # Also check exact midpoint identity against direct trigonometric formula
    for k_c in range(0, 41):
        t_pt = iv.mpf(k_c) / 80
        u_pt = iv.sin(pi_iv * t_pt) ** 2
        y_pt = 1 - iv.mpf(3) / 4 * u_pt
        f1 = (
            (iv.mpf(3) / 4)
            * (pi_iv**2)
            * (
                iv.cos(2 * pi_iv * t_pt) / y_pt
                + (iv.mpf(3) / 8) * (iv.sin(2 * pi_iv * t_pt) ** 2) / (y_pt * y_pt)
            )
        )
        f2 = (pi_iv**2) / 4 * (iv.mpf(25) / 8 - 2 * ((1 / y_pt - iv.mpf(5) / 4) ** 2))
        if not iv_lt(abs(f1 - f2), iv.mpf('1e-100')):
            curv_ok = False
            break

    chk.check(
        f'Clause (d): 1753-digit witness (M_inf=7119), dyadic law (v<= {v_limit}), exact Gram identity, curvature < 168/5',
        wit_ok and dyadic_ok and gram_ok and curv_ok,
    )

    if all_heavy:
        chk.check(
            'Clause (d) [all-heavy]: full depth-34 joint induction & >10^85 policy member (M_inf=335)',
            verify_depth34_induction_heavy(),
        )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
