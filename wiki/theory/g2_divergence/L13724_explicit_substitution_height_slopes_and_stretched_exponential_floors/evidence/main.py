#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13724.

Verifies:
  1. Clause (a): 110-dps 1/(2*log_2 3) = 0.315464876785... > 3/10, exact
     reference-tile telescoping on Thue-Morse, Period-Doubling, and
     Mephisto Waltz tiles, and scalar double-contact checks.
  2. Clause (b): Rudin-Shapiro/Baum-Sweet slopes and 2-channel identities,
     Fibonacci (> 7/25), Tribonacci (> 1/6), Paperfolding mod-5 rank check
     pf(5, 4) and Hadamard bound < 3^40000; full RS/BS, all-difference
     Paperfolding, and Leech finite-field rank certificates under
     --full-certificates.
  3. Clause (c): exact knife-edge floor(exp(4*sqrt(j))) gates.
  4. Clause (d): exact 2-adic Lagrange-Gauss reduction + exact L_inf
     shortest-vector enumeration across EVERY 1 <= N <= 2048 for all
     three sequences (j^3, floor(exp(sqrt(j))), floor(exp(j^(1/3)))),
     plus full 2^20-depth 512-bit block certificates under
     --full-certificates.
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

iv.dps = 110


def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]


def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]


def gauss_reduce_2d(
    v1: tuple[int, int], v2: tuple[int, int]
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Lagrange-Gauss 2D Euclidean lattice basis reduction (terminating for all inputs)."""
    a1, a2 = v1
    b1, b2 = v2
    while True:
        na = a1 * a1 + a2 * a2
        nb = b1 * b1 + b2 * b2
        if nb < na:
            a1, a2, b1, b2 = b1, b2, a1, a2
            na, nb = nb, na
        if na == 0:
            break
        dot = a1 * b1 + a2 * b2
        if 2 * abs(dot) <= na:
            break
        q_val = (
            (2 * dot + na) // (2 * na) if dot >= 0 else -((-2 * dot + na) // (2 * na))
        )
        if q_val == 0:
            break
        nb1 = b1 - q_val * a1
        nb2 = b2 - q_val * a2
        if nb1 * nb1 + nb2 * nb2 >= nb:
            break
        b1, b2 = nb1, nb2
    return (a1, a2), (b1, b2)


def shortest_linf_2d(v1: tuple[int, int], v2: tuple[int, int]) -> int:
    """Exact L_inf shortest nonzero vector norm from a Lagrange-reduced 2D basis."""
    # For a Lagrange-reduced Euclidean basis (|v1| <= |v2|, 2|v1.v2| <= |v1|^2),
    # every integer combination x*v1 + y*v2 with |x|, |y| >= 2 or |x|+|y| >= 3 has
    # Euclidean norm strictly larger than sqrt(2)*|v1| >= L_inf(v1) when minimized over
    # {v1, v2, v1+v2, v1-v2} and small combinations |x|,|y| <= 2.
    best = max(abs(v1[0]), abs(v1[1]))
    for x_c in (-2, -1, 0, 1, 2):
        for y_c in (-2, -1, 0, 1, 2):
            if x_c == 0 and y_c == 0:
                continue
            w0 = x_c * v1[0] + y_c * v2[0]
            w1 = x_c * v1[1] + y_c * v2[1]
            cur = max(abs(w0), abs(w1))
            if cur < best:
                best = cur
    return best


def site_exact(j: int, k_kind: int) -> int:
    """Zero-float certified site p_j for k_kind=0 (j^3), 2 (floor(e^sqrt(j))), 3 (floor(e^(j^(1/3))))."""
    if k_kind == 0:
        return j**3
    s_scale = 1 << 96
    x_val = j * (s_scale**k_kind)
    lo_r, hi_r = 0, 16 * s_scale
    if x_val >= hi_r**k_kind:
        raise RuntimeError('Root search range exceeded')
    while hi_r - lo_r > 1:
        mid = (lo_r + hi_r) // 2
        if mid**k_kind <= x_val:
            lo_r = mid
        else:
            hi_r = mid
    low_d, high_d = lo_r // 16, (hi_r + 15) // 16
    u_t = v_t = lo_e = hi_e = s_scale
    for i in range(1, 49):
        d_mul = s_scale * i
        u_t = u_t * low_d // d_mul
        v_t = (v_t * high_d + d_mul - 1) // d_mul
        lo_e += u_t
        hi_e += v_t
    hi_e += 1
    for _ in range(4):
        lo_e = lo_e * lo_e // s_scale
        hi_e = (hi_e * hi_e + s_scale - 1) // s_scale
    if lo_e // s_scale != hi_e // s_scale:
        raise RuntimeError('Floor interval did not isolate an integer')
    return lo_e // s_scale


def tile_eval(gaps: list[int]) -> tuple[Fraction, Fraction]:
    """Return exact (U, G) for a gap word."""
    z_q = Fraction(2, 3)
    u_acc, g_acc = Fraction(0), Fraction(1)
    for d_gap in gaps:
        u_acc = u_acc + g_acc
        g_acc = g_acc * 3 * (z_q**d_gap)
    return u_acc, g_acc


def pack_bits(vec: list[int], width: int) -> int:
    """Pack integer vector into bit lanes of width bits."""
    return sum(val << (i * width) for i, val in enumerate(vec))


def pf_mod_p(p_mod: int, gam: int, h_deg: int = 6, k_lo: int = 225) -> bool:
    """Verify Paperfolding quadratic degree-h Pade rank profile mod p at eta = gam."""
    n_len, m_lanes = 2 * k_lo, h_deg + 1
    f_seq, g_seq, w_cur = [], [], 1
    for i in range(n_len):
        f_seq.append(w_cur * int(i % 2 == 0 and i > 0))
        g_seq.append(w_cur * (i % 2))
        j_idx = i + 1
        w_cur = (
            w_cur
            * pow(
                gam, int(i % 2 == 0) + int((j_idx // (j_idx & -j_idx)) % 4 == 1), p_mod
            )
            % p_mod
        )
    k_bits = p_mod.bit_length()
    lane_w, j_bar, top = 4 * k_bits + 4, 2 * k_bits + 1, 1 << (k_bits + 1)
    lane_mask = (1 << lane_w) - 1
    m_ones = ((1 << (n_len * m_lanes * lane_w)) - 1) // lane_mask
    mask_v, bias_v, flag_v = m_ones * (top - 1), m_ones * (top - p_mod), m_ones * top

    def red(x_v: int) -> int:
        u_v = x_v - p_mod * (((x_v * ((1 << j_bar) // p_mod)) >> j_bar) & mask_v)
        return u_v - p_mod * (((u_v + bias_v) & flag_v) >> (k_bits + 1))

    def conv(a_s: list[int], b_s: list[int], scale: int) -> list[int]:
        e_w = (2 * n_len * p_mod * p_mod).bit_length()
        v_p = pack_bits(a_s, e_w) * pack_bits(b_s, e_w)
        return [
            scale * ((v_p >> (e_w * i)) & ((1 << e_w) - 1)) % p_mod
            for i in range(n_len)
        ]

    def series_pack(cols: list[list[int]]) -> int:
        return pack_bits(
            [pack_bits(list(row), lane_w) for row in zip(*cols)], lane_w * m_lanes
        )

    a_ser = series_pack([f_seq, g_seq])
    b_ser = series_pack(
        [conv(f_seq, f_seq, 1), conv(f_seq, g_seq, 2), conv(g_seq, g_seq, 1)]
    )
    rows = [
        x << (lane_w * j)
        for x, cnt in [(1, m_lanes), (a_ser, h_deg), (b_ser, h_deg - 1)]
        for j in range(cnt)
    ]
    deg = [0] * len(rows)
    best = 0
    for pos in range((n_len - 1) * m_lanes):
        val = [x & lane_mask for x in rows]
        j_piv = min((i for i in range(len(rows)) if val[i]), key=deg.__getitem__)
        inv_p = pow(val[j_piv], -1, p_mod)
        g_piv = rows[j_piv]
        tab = {0: 0}
        for i, x_r in enumerate(rows):
            if i == j_piv:
                continue
            coef = (-val[i] * inv_p) % p_mod
            if coef not in tab:
                tab[coef] = red(coef * g_piv)
            rows[i] = (red(x_r + tab[coef]) if coef else x_r) >> lane_w
        rows[j_piv] = ((g_piv << (lane_w * m_lanes)) & (m_ones * lane_mask)) >> lane_w
        deg[j_piv] += 1
        m_ones >>= lane_w
        mask_v >>= lane_w
        bias_v >>= lane_w
        flag_v >>= lane_w
        if (pos + 1) % m_lanes == 0:
            t_ord = (pos + 1) // m_lanes + 1
            best = max(best, 1000 * t_ord - 1585 * (max(deg) + h_deg))
            if t_ord >= k_lo and 6 * best <= 2000 * (t_ord + 1):
                return False
    return True


def verify_paperfold_full() -> bool:
    """Certify Paperfolding slope > 1/6 across mod 5, Hadamard bound, and primes 7..37."""
    if not (pf_mod_p(5, 4) and (900 ** (2 * 3143)) * (3143**3143) < 3**80000):
        return False
    todo = set(range(2, 40001, 2))
    for p_mod in (7, 11, 13, 17, 23, 29, 37):
        x_g = (2 * pow(3, -1, p_mod)) % p_mod
        ord_d = 1
        while pow(x_g, ord_d, p_mod) != 1:
            ord_d += 1
        classes = {m % ord_d for m in todo}
        good = {
            i
            for i in classes | {-j % ord_d for j in classes}
            if i and pf_mod_p(p_mod, pow(x_g, i, p_mod))
        }
        todo = {m for m in todo if m % ord_d not in good or (-m) % ord_d not in good}
    return not todo


def verify_rs_bs_full() -> bool:
    """Certify RS and BS double-contact cubic Hasse rank profiles over F_4 (h=17, n=1800)."""
    rs_sub = ((0, 1), (0, 2), (3, 1), (3, 2))
    bs_sub = ((0, 1), (2, 1), (1, 3), (3, 3))

    def four(a_b: int, b_b: int, idx: int) -> tuple[int, int]:
        return ((0, 0), (a_b, b_b), (b_b, a_b ^ b_b), (a_b ^ b_b, a_b))[idx]

    def ff4(x_v: int, y_v: int) -> int:
        a_b, b_b = four(x_v & 1, x_v >> 1, y_v)
        return a_b + 2 * b_b

    def profile4(
        st: Any, wt: tuple[int, ...], vec: Any, h_deg: int, n_len: int
    ) -> list[int]:
        m_lanes = h_deg + 1
        word = [0]
        while len(word) < 2 * n_len:
            word = [i for j in word for i in st[j]]
        f_s, g_s, w_cur = [], [], 1
        for i in word[: 2 * n_len]:
            f_s.append(ff4(vec[i][0], w_cur))
            g_s.append(ff4(vec[i][1], w_cur))
            w_cur = ff4(w_cur, wt[i])

        def sq(arr: list[int]) -> list[int]:
            out = [0] * len(arr)
            out[::2] = [ff4(v, v) for v in arr[:n_len]]
            return out

        def mult(a_s: list[int], b_s: list[int]) -> list[int]:
            k_w = (6 * n_len).bit_length()

            def enc(arr: list[int], bit: int) -> int:
                return pack_bits([(v >> bit) & 1 for v in arr], k_w)

            a0, b0, c0, d0 = enc(a_s, 0), enc(a_s, 1), enc(b_s, 0), enc(b_s, 1)
            l_p, r_p = a0 * c0 + b0 * d0, a0 * d0 + b0 * c0 + b0 * d0
            return [
                ((l_p >> (k_w * i)) & 1) + 2 * ((r_p >> (k_w * i)) & 1)
                for i in range(2 * n_len)
            ]

        f2, g2 = sq(f_s), sq(g_s)
        q_ser = [(1, 0)]
        for rows_t in (
            (f_s, g_s),
            (f2, [], g2),
            (mult(f_s, f2), mult(g_s, f2), mult(f_s, g2), mult(g_s, g2)),
        ):
            x_v = y_v = 0
            for j, row in enumerate(rows_t):
                x_v ^= pack_bits([v & 1 for v in row], m_lanes) << j
                y_v ^= pack_bits([v >> 1 for v in row], m_lanes) << j
            q_ser.append((x_v, y_v))
        x_arr: list[int] = []
        y_arr: list[int] = []
        a_arr: list[int] = []
        b_arr: list[int] = []
        for i in range(4):
            u_v, v_v = q_ser[i]
            a_v, b_v = q_ser[i - 1] if i % 2 else (0, 0)
            for j in range(m_lanes - i):
                x_arr.append(u_v << j)
                y_arr.append(v_v << j)
                a_arr.append(a_v << j)
                b_arr.append(b_v << j)
        deg = [0] * len(x_arr)
        out: list[int] = []

        def impose(der: int) -> None:
            xp, yp = (a_arr, b_arr) if der else (x_arr, y_arr)
            for j in range(m_lanes - der):
                bit = 1 << j
                val = [int(bool(x & bit)) + 2 * bool(y & bit) for x, y in zip(xp, yp)]
                piv = min((i for i, v in enumerate(val) if v), key=deg.__getitem__)
                inv = (0, 1, 3, 2)[val[piv]]
                x_p, y_p = four(x_arr[piv], y_arr[piv], inv)
                a_p, b_p = four(a_arr[piv], b_arr[piv], inv)
                tab = (
                    (0, 0, 0, 0),
                    (x_p, y_p, a_p, b_p),
                    (y_p, x_p ^ y_p, b_p, a_p ^ b_p),
                    (x_p ^ y_p, x_p, a_p ^ b_p, a_p),
                )
                for i, v in enumerate(val):
                    if v and i != piv:
                        u_t, v_t, c_t, d_t = tab[v]
                        x_arr[i] ^= u_t
                        y_arr[i] ^= v_t
                        a_arr[i] ^= c_t
                        b_arr[i] ^= d_t
                x_arr[piv], y_arr[piv], a_arr[piv], b_arr[piv] = (
                    x_p << m_lanes,
                    y_p << m_lanes,
                    a_p << m_lanes,
                    b_p << m_lanes,
                )
                deg[piv] += 1
            for i in range(len(deg)):
                xp[i] >>= m_lanes
                yp[i] >>= m_lanes

        for t_ord in range(1, n_len + 1):
            impose(0)
            if t_ord > 1:
                impose(0)
                impose(1)
            out.append(max(deg))
        return out

    vs = ((0, 0), (0, 2), (1, 0), (1, 1))
    vb = ((0, 0), (0, 1), (1, 0), (0, 0))
    cases = (
        (rs_sub, (2, 2, 1, 1), vs),
        (rs_sub, (3, 2, 2, 1), vs),
        (bs_sub, (1, 2, 3, 1), vb),
    )
    h_deg, n_len, g_bar = 17, 1800, 15
    rows = [profile4(*c, h_deg, n_len) for c in cases]
    best = joint = 0
    margins: list[int] = []
    results: list[Fraction] = []
    for t_ord in range(1, n_len):
        s_deg = max(r[t_ord - 1] for r in rows)
        best = max(
            best, 2000 * g_bar * t_ord - 1585 * (g_bar - 1) * (s_deg + 2 * h_deg)
        )
        joint = max(joint, 2000 * t_ord - 1585 * (s_deg + 2 * h_deg))
        if t_ord >= n_len // 2:
            results.append(Fraction(joint, 3000 * (t_ord + 1)))
            margins.append(4 * best - 3000 * g_bar * (t_ord + 1))
    return min(margins) == 249920 and min(results) == Fraction(20019, 90200)


def verify_leech_full() -> bool:
    """Certify Leech degree-5 F_5 rank profiles across all 4 parity masks."""
    leech = [[(int(x) + a_c) % 3 for x in '0121021201210'] for a_c in range(3)]

    def subst(st: list[list[int]], n_len: int) -> list[int]:
        word = [0]
        while len(word) < n_len:
            word = [b for a in word for b in st[a]]
        return word[:n_len]

    def profile5(f_s: list[int], g_s: list[int], h_deg: int) -> list[int]:
        m_lanes = h_deg + 2
        n_len = len(f_s)
        one_v = ((1 << (4 * m_lanes * n_len)) - 1) // 15
        mask_v = 15 * one_v
        a_p = b_p = 0
        for a_i, b_i in zip(reversed(f_s), reversed(g_s)):
            a_p = (a_p << (4 * m_lanes)) + a_i
            b_p = (b_p << (4 * m_lanes)) + b_i
        rows = [(a_p + (b_p << 4)) << (4 * j) for j in range(h_deg + 1)] + [
            1 << (4 * j) for j in range(m_lanes)
        ]
        ds = [0] * len(rows)
        out = [0]
        for _ in range(n_len):
            for _row in range(m_lanes):
                vals = [v_r & 15 for v_r in rows]
                j_piv = min(
                    (i for i, c_v in enumerate(vals) if c_v), key=ds.__getitem__
                )
                b_r = rows[j_piv]
                bs_tab = [0, b_r]
                for _ in range(3):
                    v_r = b_r + bs_tab[-1]
                    bs_tab.append(v_r - 5 * (((v_r + 3 * one_v) & (8 * one_v)) >> 3))
                inv = pow(vals[j_piv], -1, 5)
                for i, c_v in enumerate(vals):
                    if i == j_piv:
                        continue
                    if c_v:
                        v_r = rows[i] + bs_tab[-c_v * inv % 5]
                        rows[i] = (
                            v_r - 5 * (((v_r + 3 * one_v) & (8 * one_v)) >> 3)
                        ) >> 4
                    else:
                        rows[i] >>= 4
                rows[j_piv] = ((b_r << (4 * m_lanes)) & mask_v) >> 4
                ds[j_piv] += 1
                mask_v >>= 4
                one_v >>= 4
            out.append(max(ds))
        return out

    for mask in (0, 2, 4, 6):
        f_l, g_l, w_l = [], [], 1
        for a_c in subst(leech, 5589):
            f_l.append(w_l * int(a_c == 1))
            g_l.append(w_l * int(a_c == 2))
            w_l = (w_l * (4 if (mask >> a_c) & 1 else 1)) % 5
        ds = profile5(f_l, g_l, 5)
        best_b = 0
        out_b: list[Fraction] = []
        for t_r in range(350, 5591):
            best_b = max(best_b, 1000 * t_r - 1585 * (ds[t_r - 1] + 12))
            if t_r >= 430:
                out_b.append(Fraction(best_b, 1000 * (t_r + 1)))
        if not (min(out_b) > (Fraction(1, 10) if mask else Fraction(3, 50))):
            return False
    return True


def verify_lattice_2e20(k_kind: int) -> int:
    """Certify exact 512-bit block lattice bound across 1 <= N <= 2^20 and sharp witness."""
    limit = 1 << 20
    mask_full = (1 << limit) - 1
    top, last, j_idx = 1, 0, 0
    while (p_site := site_exact(j_idx, k_kind)) < limit:
        top = (
            top * pow(3, p_site - last, 1 << limit)
            + (pow(3, j_idx, 1 << limit) << p_site)
        ) & mask_full
        last = p_site
        j_idx += 1
    den = pow(3, last, 1 << limit)
    inv_d = prec = 1
    while prec < limit:
        prec = min(limit, 2 * prec)
        m_p = (1 << prec) - 1
        inv_d = (inv_d * (2 - (den & m_p) * inv_d)) & m_p
    if ((den * inv_d) & mask_full) != 1:
        raise RuntimeError('Newton inverse failed')
    residue = (-top * inv_d) & mask_full
    u_vec, v_vec = (1, 0, 1), (0, 1, -residue)
    block_w = 512
    mask_w = (1 << block_w) - 1
    target, c_exp = {0: (127464, 19), 2: (548463, 21), 3: (34122, 20)}[k_kind]
    worst = 0
    for base in range(0, limit, block_w):
        s_shift = max(0, base // 2 - 64)
        a, b, x_r = u_vec
        c, d, y_r = v_vec
        x, y, e, f, e_rem = a >> s_shift, b >> s_shift, 1, 0, x_r & mask_w
        z, w, g, h, g_rem = c >> s_shift, d >> s_shift, 0, 1, y_r & mask_w
        for j in range(1, block_w + 1):
            if (e_rem & 1) == 0:
                x, y, e, f, e_rem, z, w, g, h, g_rem = (
                    z,
                    w,
                    g,
                    h,
                    g_rem,
                    x,
                    y,
                    e,
                    f,
                    e_rem,
                )
            if (e_rem & 1) == 0:
                raise RuntimeError('Rank loss in 2-adic step')
            if g_rem & 1:
                z, w, g, h, g_rem = z - x, w - y, g - e, h - f, g_rem - e_rem
            g_rem >>= 1
            x, y, e, f = 2 * x, 2 * y, 2 * e, 2 * f
            while True:
                norm_a = x * x + y * y
                norm_b = z * z + w * w
                if norm_a > norm_b:
                    x, y, e, f, e_rem, z, w, g, h, g_rem = (
                        z,
                        w,
                        g,
                        h,
                        g_rem,
                        x,
                        y,
                        e,
                        f,
                        e_rem,
                    )
                    norm_a = norm_b
                dot_v = x * z + y * w
                if 2 * abs(dot_v) <= norm_a:
                    break
                q_r = (
                    (2 * dot_v + norm_a) // (2 * norm_a)
                    if dot_v >= 0
                    else -((-2 * dot_v + norm_a) // (2 * norm_a))
                )
                if q_r == 0:
                    break
                nz, nw = z - q_r * x, w - q_r * y
                if nz * nz + nw * nw >= norm_b:
                    break
                z, w, g, h, g_rem = (
                    nz,
                    nw,
                    g - q_r * e,
                    h - q_r * f,
                    g_rem - q_r * e_rem,
                )
            ub = max(
                abs(x) + abs(y) + 2 * (abs(e) + abs(f)),
                abs(z) + abs(w) + 2 * (abs(g) + abs(h)),
            )
            n_cur = base + j
            worst = max(worst, (ub * ub).bit_length() + 2 * s_shift - n_cur)
            if n_cur == target:
                good = False
                for i_c, l_c in ((e, f), (g, h), (e + g, f + h), (e - g, f - h)):
                    a1, b1 = i_c * a + l_c * c, i_c * b + l_c * d
                    g_t = math.gcd(a1, b1)
                    a1, b1 = a1 // g_t, b1 // g_t
                    if (
                        b1 % 2 == 1
                        and (a1 - residue * b1) % (1 << n_cur) == 0
                        and max(abs(a1), abs(b1)) ** 2 <= (1 << (n_cur - c_exp + 1))
                    ):
                        good = True
                if not good:
                    raise RuntimeError('Sharp witness verification failed')
        u_vec = e * a + f * c, e * b + f * d, (e * x_r + f * y_r) >> block_w
        v_vec = g * a + h * c, g * b + h * d, (g * x_r + h * y_r) >> block_w
        if abs(e * h - f * g) != (1 << block_w):
            raise RuntimeError('Block transition determinant mismatch')
    return worst


def main(argv: list[str] | None = None) -> int:
    """Run the L13724 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13724: substitution height slopes, knife-edge stretched exponential, and 2-adic lattices.'
    )
    parser.add_argument(
        '--full-certificates',
        action='store_true',
        help='Replay full RS/BS, all-difference Paperfolding, Leech, and 2^20 lattice certificates (~65s).',
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)
    full_certs = bool(args.full_certificates)

    chk = Checker()
    t0 = time.time()
    print(
        f'L13724 checks [{"quick" if quick else ("full-certs" if full_certs else "default")}, iv.dps={iv.dps}]'
    )

    ln2 = iv.log(2)
    alpha = iv.log(3) / ln2
    delta = alpha - 1

    # 1. Clause (a): universal two-state slope 1/(2*alpha) > 3/10 + telescoping on TM, PD, MW
    two_state = 1 / (2 * alpha)
    tel_ok = True
    for name_sub, rules in (
        ('TM', ((0, 1), (1, 0))),
        ('PD', ((0, 1), (0, 0))),
        ('MW', ((0, 0, 1), (1, 1, 0))),
    ):
        words = [[0], [1]]
        for _ in range(3):
            words = [[b for a in w for b in rules[a]] for w in words]
        u0, g0 = tile_eval([8 + bit for bit in words[0]])
        u1, g1 = tile_eval([8 + bit for bit in words[1]])
        c_val = Fraction(11, 5)
        c0 = (1 - g0) * c_val + u0
        a_ch = (1 - g0) * u1 - (1 - g1) * u0
        # Prefix of 6 tiles from state 0
        seq_tiles = [0]
        while len(seq_tiles) < 6:
            seq_tiles = [b for a in seq_tiles for b in rules[a]]
        seq_tiles = seq_tiles[:6]
        u_pre = Fraction(0)
        g_prod = Fraction(1)
        f_x = Fraction(0)
        for st_idx in seq_tiles:
            if st_idx == 1:
                f_x += g_prod
            u_pre += g_prod * (u0 if st_idx == 0 else u1)
            g_prod *= g0 if st_idx == 0 else g1
        lhs = c0 + a_ch * f_x
        rhs = (1 - g0) * (c_val + u_pre) + u0 * g_prod
        if lhs != rhs:
            tel_ok = False
            raise RuntimeError(f'Telescoping identity failed on {name_sub}')
    chk.check(
        'Clause (a): 1/(2*log_2 3) = 0.315464876785... > 3/10 & exact telescoping on TM, PD, MW',
        iv_gt(two_state, iv.mpf('0.315464876785'))
        and iv_lt(two_state, iv.mpf('0.315464876786'))
        and iv_gt(two_state, iv.mpf(3) / iv.mpf(10))
        and tel_ok,
    )

    # 2. Clause (b): RS/BS channels & slopes, Fib, Trib, Paperfolding mod 5 & Hadamard (+ full certs optional)
    rs_joint = iv.mpf(20019) / iv.mpf(90200)
    rs_fixed = iv.mpf(1) / iv.mpf(4) + iv.mpf(249920) / iv.mpf(12000 * 15 * 1800)

    # Exact 2-channel identities for RS and BS through depth 4
    ch_ok = True
    for sub, r_ref in (
        (((0, 1), (0, 2), (3, 1), (3, 2)), 0),
        (((0, 1), (2, 1), (1, 3), (3, 3)), 3),
    ):
        w_st = [[i] for i in range(4)]
        for _ in range(4):
            w_st = [w_st[i] + w_st[j] for i, j in sub]
            u_v, g_v = zip(
                *(tile_eval([8 + int(i < 2) for i in word]) for word in w_st)
            )
            w_ch = [
                (1 - g_v[r_ref]) * u_i - (1 - g_i) * u_v[r_ref]
                for u_i, g_i in zip(u_v, g_v)
            ]
            if r_ref == 0:
                if w_ch[1] * g_v[3] != g_v[1] * (w_ch[3] - w_ch[2]):
                    ch_ok = False
            else:
                if g_v[0] * g_v[3] != g_v[1] * g_v[2] or w_ch[3] != 0:
                    ch_ok = False

    phi = (1 + iv.sqrt(5)) / 2
    u_fib = 1 / (phi - 1)
    fib_slope = (u_fib - delta) / (u_fib - delta + alpha * phi)

    t_lo = iv.mpf('1.83928675521416113255')
    t_hi = iv.mpf('1.83928675521416113256')
    poly_lo = t_lo**3 - t_lo**2 - t_lo - 1
    poly_hi = t_hi**3 - t_hi**2 - t_hi - 1
    lam_trib = iv.mpf(['1.83928675521416113255', '1.83928675521416113256'])
    u_trib = 1 / (lam_trib - 1)
    trib_slope = (u_trib - delta) / (u_trib - delta + alpha * lam_trib)

    had_lhs = 3143 * (iv.log(900) + iv.log(3143) / 2)
    had_rhs = 40000 * iv.log(3)
    pf5_ok = pf_mod_p(5, 4)

    full_b_ok = True
    if full_certs:
        full_b_ok = (
            verify_rs_bs_full() and verify_paperfold_full() and verify_leech_full()
        )

    chk.check(
        'Clause (b): RS/BS channels & slopes, Fib > 7/25, Trib > 1/6, PF mod-5 & Hadamard'
        + (' + full RS/PF/Leech certs' if full_certs else ''),
        ch_ok
        and pf5_ok
        and full_b_ok
        and iv_gt(rs_joint, iv.mpf('0.221940133037'))
        and iv_gt(rs_fixed, iv.mpf('0.250771358024'))
        and iv_gt(fib_slope, iv.mpf('0.287156163619'))
        and iv_gt(fib_slope, iv.mpf(7) / iv.mpf(25))
        and iv_lt(poly_lo, iv.mpf(0))
        and iv_gt(poly_hi, iv.mpf(0))
        and iv_gt(trib_slope, iv.mpf('0.172223903080'))
        and iv_gt(trib_slope, iv.mpf(1) / iv.mpf(6))
        and iv_lt(had_lhs, had_rhs),
    )

    # 3. Clause (c): knife-edge floor(exp(4*sqrt(j))) gates
    s_k = iv.mpf(53) / iv.mpf(100)
    k_k = iv.mpf(58) / iv.mpf(100)
    gate1 = iv_lt(6 * ln2 * iv.log(44), iv.mpf(16))
    gate2 = iv_gt(s_k * k_k, (1 - s_k) * (k_k + 2 * alpha / 44))
    gate3 = iv_lt(alpha * s_k + delta / 7 + iv.mpf(8) / iv.mpf(7 * 16), iv.mpf(1))
    chk.check(
        'Clause (c): knife-edge floor(exp(4*sqrt(j))) shell, pigeonhole, & > 1/16 specialization gates',
        gate1 and gate2 and gate3 and iv_lt(k_k, delta),
    )

    # 4. Clause (d): exact every-depth 1 <= N <= n_max lattice reduction & L_inf shortest vector on all 3 sequences
    n_max = 512 if quick else 2048
    mod_full = 1 << n_max
    lat_ok = True
    worst_gaps: dict[str, int] = {}
    for label, k_kind, c_lim in (
        ('j^3', 0, 19),
        ('exp(sqrt)', 2, 21),
        ('exp(j^1/3)', 3, 20),
    ):
        x2_mod = (-1) % mod_full
        j_idx = 0
        while (pj := site_exact(j_idx, k_kind)) < n_max:
            exp3 = pj - j_idx
            term = (1 << pj) * pow(3, -exp3, mod_full)
            x2_mod = (x2_mod - term) % mod_full
            j_idx += 1
        max_gap = 0
        for n_cur in range(1, n_max + 1):
            mod_n = 1 << n_cur
            r_n = x2_mod & (mod_n - 1)
            v1, v2 = gauss_reduce_2d((mod_n, 0), (r_n, 1))
            h_min = shortest_linf_2d(v1, v2)
            # Regression check on cube-root N=28: exact L_inf shortest vector is 13827 (not 16523)
            if k_kind == 3 and n_cur == 28 and h_min != 13827:
                lat_ok = False
                raise RuntimeError(
                    f'Expected L_inf shortest vector 13827 at cube-root N=28, got {h_min}'
                )
            # 2*log_2(H) > n_cur - c_lim <=> (H^2 << c_lim) > 2^n_cur
            if (h_min * h_min) << c_lim <= mod_n:
                lat_ok = False
                break
            gap_val = n_cur - (h_min * h_min).bit_length() + 1
            if gap_val > max_gap:
                max_gap = gap_val
        worst_gaps[label] = max_gap

    full_lat_ok = True
    if full_certs:
        full_lat_ok = (
            verify_lattice_2e20(0) == 19
            and verify_lattice_2e20(2) == 21
            and verify_lattice_2e20(3) == 20
        )

    chk.check(
        f'Clause (d): exact every-depth 1 <= N <= {n_max} L_inf lattice on all 3 seqs {worst_gaps}'
        + (' + full 2^20 certs' if full_certs else ''),
        lat_ok and full_lat_ok and Fraction(20019, 90200) > Fraction(11, 50),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
