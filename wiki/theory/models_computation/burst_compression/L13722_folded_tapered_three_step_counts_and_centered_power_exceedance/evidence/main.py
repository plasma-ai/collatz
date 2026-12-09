#!/usr/bin/env python3
"""Complete exact-rational, int64-exact, and 110-dps mpmath.iv verification for L13722.

Verifies:
  1. Clause (a): beta-integral Pade forms, cross-determinant nonvanishing
     at z = 1/9 (T = 8..31), prime-band divisibility at (24, 10, 12),
     complete 38-box / 4096-cell saddle-point cover, and Hermite degree-7
     majorant yielding < 31984/100000.
  2. Clause (b): full L = 6 degree-48 int64-exact folded-superdigit
     convolution and five folded norm bounds yielding < 277809/10^6,
     tapered-terminal Schlickewei separation inequalities, uniform-q
     taper limit for q > 1, and complete dyadic rational subdivision
     certifying the > 2775/10000 architecture barrier.
  3. Clause (c): brute-force E_k(l) = (2^k + 2)^l for l = 1..4,
     k = 1..3, 40^40 > 2^26 * 33^33 * 7^7 (sigma(1) > 11/40), and
     cot(pi/16)/8 > 5/8.
  4. Clause (d): certified two-sided 110-dps P(8/9) (including omitted
     tail), B_D, C_* < 1/11, gain = 5.269650469093..., eps, exact Hankel
     divisibility D_M^(d-1) | Delta_d, explicit 4096-bit word W, 36/145
     defect bound and boundary witness, and full 2-period 8^5-step
     merged band discrepancy scan for the 7-stage covering inequalities
     and dim_H = log_B(B*u) = 0.837483894236... > 5/6.
"""

from __future__ import annotations

import math
import sys
import time
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]
import numpy as np

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 110


def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]


def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]


def loghi(x: Fraction | int) -> Fraction:
    """Certified rational upper bound on log(x) for x > 0."""
    xf = Fraction(x)
    exp2 = xf.numerator.bit_length() - xf.denominator.bit_length()
    if xf < Fraction(2) ** exp2:
        exp2 -= 1

    def series(u: Fraction) -> tuple[Fraction, Fraction]:
        t = (u - 1) / (u + 1)
        z = 2 * sum((t**j / j for j in range(1, 31, 2)), Fraction(0))
        return z, z + 2 * (t**31) / (31 * (1 - t * t))

    _a, b = series(xf / (Fraction(2) ** exp2))
    c, d = series(Fraction(2))
    return b + exp2 * (d if exp2 >= 0 else c)


def loglo(x: Fraction | int) -> Fraction:
    """Certified rational lower bound on log(x) for x > 0."""
    return -loghi(1 / Fraction(x))


def iroot_floor(n: int, d: int) -> int:
    """Return floor(n**(1/d)) for integers n >= 0, d >= 1."""
    if d == 1 or n < 2:
        return n
    s = 1 << ((n.bit_length() + d - 1) // d)
    while True:
        h = ((d - 1) * s + n // (s ** (d - 1))) // d
        if h >= s:
            return s
        s = h


def pade_pair(t_val: int, r_val: int, s_val: int) -> tuple[int, int, int]:
    """Return exact (V, W, E) at z = 1/9 for beta-integral Pade (T, r, s)."""
    v_int = sum(
        ((-1) ** i)
        * math.comb(r_val + s_val - i, s_val)
        * math.comb(t_val + s_val, i)
        * (9 ** (r_val - i))
        for i in range(r_val + 1)
    )
    w_int = sum(
        math.comb(r_val + s_val - i, r_val)
        * math.comb(t_val - r_val - 1 + i, i)
        * (9 ** (s_val - i))
        for i in range(s_val + 1)
    )
    n_val = t_val + s_val - r_val
    e_int = (9**n_val) * v_int - (8**t_val) * w_int
    return v_int, w_int, e_int


def det_exact(mat: list[list[int]]) -> int:
    """Compute exact integer determinant via Fraction Gaussian elimination."""
    n = len(mat)
    work = [[Fraction(val) for val in row] for row in mat]
    sign = 1
    for i in range(n):
        piv = i
        while piv < n and work[piv][i] == 0:
            piv += 1
        if piv == n:
            return 0
        if piv != i:
            work[i], work[piv] = work[piv], work[i]
            sign = -sign
        for r_idx in range(i + 1, n):
            if work[r_idx][i] == 0:
                continue
            fac = work[r_idx][i] / work[i][i]
            for c_idx in range(i, n):
                work[r_idx][c_idx] -= fac * work[i][c_idx]
    prod = Fraction(sign)
    for i in range(n):
        prod *= work[i][i]
    if prod.denominator != 1:
        raise RuntimeError('Determinant of integer matrix was not integral')
    return prod.numerator


def verify_38_boxes() -> bool:
    """Certify all 38 dyadic rectangles covering all 4096 cells of [0, 1]^2."""
    boxes = [
        (0, 4, 0, 8, 268),
        (4, 8, 0, 8, 272),
        (0, 8, 8, 16, 262),
        (8, 10, 0, 8, 276),
        (10, 12, 0, 4, 282),
        (10, 12, 4, 8, 276),
        (8, 12, 8, 16, 264),
        (12, 13, 0, 8, 278),
        (13, 14, 0, 8, 280),
        (12, 14, 8, 16, 268),
        (14, 16, 0, 8, 280),
        (14, 16, 8, 16, 270),
        (0, 16, 16, 24, 260),
        (0, 16, 24, 32, 252),
        (16, 18, 0, 16, 274),
        (18, 20, 0, 16, 276),
        (20, 24, 0, 16, 278),
        (16, 24, 16, 24, 266),
        (16, 24, 24, 32, 258),
        (24, 28, 0, 16, 280),
        (24, 28, 16, 24, 272),
        (24, 28, 24, 32, 260),
        (28, 32, 0, 32, 268),
        (0, 32, 32, 48, 248),
        (0, 32, 48, 64, 232),
        (32, 36, 0, 32, 270),
        (36, 40, 0, 32, 272),
        (40, 48, 0, 32, 278),
        (48, 56, 0, 32, 284),
        (56, 64, 0, 32, 288),
        (32, 40, 32, 40, 260),
        (32, 40, 40, 48, 252),
        (40, 44, 32, 48, 260),
        (44, 48, 32, 48, 262),
        (32, 48, 48, 64, 242),
        (48, 56, 32, 48, 268),
        (48, 56, 48, 64, 248),
        (56, 64, 32, 64, 256),
    ]
    cells: set[tuple[int, int]] = set()
    k_val = Fraction(1057, 1000)
    scale = 10**7
    for i, j, p, q, deg_i in boxes:
        cells.update(product(range(i, j), range(p, q)))
        h_lo, h_hi, l_lo, l_hi = [Fraction(x, 64) for x in (i, j, p, q)]
        n_val, t_val, r_val = 5 - h_hi, k_val + 4 - l_hi, Fraction(deg_i, 100)
        s_val = n_val - t_val + r_val
        d_val, u_val = t_val - r_val, t_val + s_val
        b_coef = 10 * s_val + 9 * r_val + d_val
        discr = (b_coef**2 - 36 * s_val * u_val) * (scale**2)
        root_j = math.isqrt(discr.numerator // discr.denominator)
        jl, jh = Fraction(root_j, scale), Fraction(root_j + 1, scale)
        ul, uh = 18 * s_val / (b_coef + jh), 18 * s_val / (b_coef + jl)
        vl, vh = (b_coef + jl) / (18 * u_val), (b_coef + jh) / (18 * u_val)
        c0 = (
            u_val * loghi(u_val)
            - sum(x * loglo(x) for x in (r_val, s_val, d_val))
            - t_val * loglo(8)
        )
        g_save = u_val / 2 - max(r_val, s_val, d_val)
        alpha = min(
            loghi(8) + (h_hi - h_lo) * loghi(9),
            (4 - l_lo) * loghi(8) - (3 - h_hi) * loglo(9),
        )
        beta = (1 - max(h_lo, l_lo)) * loghi(9)
        e_rate = c0 + r_val * loghi(1 - ul) + s_val * loghi(uh) + d_val * loghi(9 - ul)
        v_rate = (
            c0 + r_val * loghi(9 * vh - 1) + s_val * loghi(vh) + d_val * loghi(1 - vl)
        )
        if not (
            0 < ul <= uh < 1
            and Fraction(1, 9) < vl <= vh < 1
            and max(e_rate + alpha, v_rate + beta) < g_save
            and g_save > 0
        ):
            return False
    return len(cells) == 4096


def verify_folded_superdigit_record() -> bool:
    """Certify the L = 6 degree-48 int64-exact folded-superdigit count < 277809/10^6."""

    def folded(
        p_val: Fraction, l_digits: int = 6, deg: int = 48
    ) -> tuple[Counter[int], int]:
        a_coef = u_coef = integral = rest = Fraction(1)
        for j in range(1, 257):
            a_coef *= (j - 1 - p_val / 2) / j
            u_coef *= Fraction(2 * j - 1, 2 * j)
            integral += a_coef * u_coef
            rest += a_coef
        integral -= rest * u_coef
        seq = [Fraction(1)]
        for j in range(deg + 1):
            seq.append(seq[-1] * (p_val - 2 * j) / (p_val + 2 * j + 2))
        c_vec = [seq[abs(j)] * integral for j in range(-deg, deg + 1)]
        c_vec[deg] += integral * abs(seq[-1]) * (2 * deg + 2 + p_val) / p_val
        z_scale, q_scale = 2**31, 2**32
        z_int = [round(z_scale * y) for y in c_vec]
        if not (
            sum(map(abs, c_vec)) <= Fraction(6, 5)
            and 5 * sum(map(abs, z_int)) <= 6 * z_scale
            and all(2 * sum(map(abs, z_int[j::9])) <= z_scale for j in range(9))
        ):
            raise RuntimeError('Channel-norm guard failed')
        arr = np.array([q_scale], dtype=np.int64)
        for t in range(l_digits):
            v_step = 8**t
            nxt = np.empty(
                9 * (len(arr) - 1) + v_step * (len(z_int) - 1) + 1, dtype=np.int64
            )
            for j0 in range(9):
                rem = (j0 * v_step) % 9
                col = np.zeros(len(nxt[rem::9]), dtype=np.int64)
                for j in range(j0, len(z_int), 9):
                    off = (j * v_step) // 9
                    col[off : off + len(arr)] += z_int[j] * arr
                nxt[rem::9] = (col + z_scale // 4) // (z_scale // 2)
            arr = nxt
            q_scale *= 2
        b_mod = 8**l_digits
        bins = np.zeros(b_mod, dtype=np.int64)
        for j in range(0, len(arr), b_mod):
            part = arr[j : j + b_mod]
            bins[: len(part)] += np.abs(part)
        bins += ((len(arr) + b_mod - 1) // b_mod * l_digits + 1) // 2
        err = (
            Fraction(l_digits * len(z_int), 2 * z_scale)
            * (Fraction(6, 5) ** (l_digits - 1))
            * q_scale
        )
        bins[np.argmax(bins)] += -(-err.numerator // err.denominator)
        return Counter(map(int, bins)), q_scale

    def moment(bins: Counter[int], q_scale: int, q_exp: Fraction) -> Fraction:
        v_den = q_exp.denominator
        k_quo, r_rem = divmod(q_exp.numerator, v_den)
        t_prec = 2**72
        total = sum(
            cnt
            * (x**k_quo)
            * (
                1 + iroot_floor((x**r_rem) * (t_prec**v_den) // (q_scale**r_rem), v_den)
                if r_rem
                else t_prec
            )
            for x, cnt in bins.items()
        )
        return Fraction(total, (q_scale**k_quo) * t_prec)

    m_mid, k_tap = 5574065, 4543563
    chunks = [1355125, 1431882, 1512986, 1598684]
    if not (
        9**971 < 8**1026 and m_mid % 35 == 0 and 1026 * (27 * m_mid // 35) < 971 * k_tap
    ):
        return False
    for i in range(4):
        if not (1026 * sum(chunks[:i]) + 971 * sum(chunks[i + 1 :]) < 971 * k_tap):
            return False
    d_tot = 1 + 2 * m_mid + sum(chunks)
    t_acc = Fraction(d_tot)
    terms: list[tuple[Fraction, list[tuple[int, Fraction, int]]]] = [
        (Fraction(40, 13), [(2 * m_mid, Fraction(35, 8), 311100)]),
        (
            Fraction(20, 7),
            list(
                zip(
                    chunks,
                    [Fraction(130, j) for j in (35, 33, 32, 30)],
                    [247657, 266110, 276117, 297936],
                )
            ),
        ),
    ]
    for p_val, rows in terms:
        bins, q_scale = folded(p_val)
        for weight, q_exp, a_bits in rows:
            w_val = moment(bins, q_scale, q_exp)
            scale = 10**18
            w_val = Fraction(-(-w_val.numerator * scale // w_val.denominator), scale)
            if not (w_val**10000 * (2**a_bits) < 1):
                return False
            t_acc -= weight * Fraction(a_bits, 10000) / (6 * p_val * q_exp)
    return bool(t_acc / (3 * (d_tot - k_tap)) < Fraction(277809, 10**6))


def verify_architecture_barrier() -> bool:
    """Certify the > 2775/10000 tapered-terminal architecture barrier by exact dyadic subdivision."""
    n_scale, j_grid = 10**7, 64
    sigma, ell_lo, beta = Fraction(111, 400), Fraction(5283, 5000), Fraction(1647, 2000)
    v_const = 1 - 3 * sigma
    k_ref = 4543563
    kernels = [[Fraction(1), Fraction(i, 40)] for i in range(21)]
    kernels += [[1 - Fraction(j, d + 1) for j in range(d + 1)] for d in (2, 3, 4)]
    if not (9**5000 > 8**5283):
        return False

    def ceil_f(x: Fraction) -> int:
        return int(-(-x // 1))

    def lnbox(x: Fraction) -> tuple[Fraction, Fraction]:
        u = (x - 1) / (x + 1)
        t_cur, s_cur = u, Fraction(0)
        for j in range(8):
            s_cur += 2 * t_cur / (2 * j + 1)
            t_cur *= u * u
        return s_cur, s_cur + 2 * t_cur / (17 * (1 - u * u))

    l2, h2 = lnbox(Fraction(2))

    def logbox(x: Fraction) -> tuple[int, int]:
        i_shift = 0
        while x < 1:
            x *= 2
            i_shift -= 1
        while x > 2:
            x /= 2
            i_shift += 1
        lo_v, hi_v = lnbox(x)
        return int((n_scale * (lo_v / h2 + i_shift)) // 1), ceil_f(
            n_scale * (hi_v / l2 + i_shift)
        )

    def penalty(ws: list[Fraction], t_val: Fraction) -> int:
        if not t_val:
            return 0
        e_inv = 1 / t_val
        ys = [c**e_inv.numerator for c in ws[1:] if c]
        z_sum = sum(
            1
            + iroot_floor(
                y.numerator * (n_scale**e_inv.denominator) // y.denominator,
                e_inv.denominator,
            )
            for y in ys
        )
        return ceil_f(t_val * logbox(1 + Fraction(2 * z_sum, n_scale))[1])

    h_pen = [
        [penalty(ws, 1 - Fraction(j, j_grid)) for j in range(j_grid + 1)]
        for ws in kernels
    ]

    @lru_cache(None)
    def costs(p_val: Fraction) -> list[int]:
        a_seq = [Fraction(1)]
        for j in range(20):
            a_seq.append(a_seq[-1] * (p_val - 2 * j) / (p_val + 2 * j + 2))
        i_val = u_c = v_c = raw = Fraction(1)
        for j in range(1, 65):
            u_c *= (j - 1 - p_val / 2) / j
            v_c *= Fraction(2 * j - 1, 2 * j)
            i_val += u_c * v_c
            raw += u_c
        i_val -= max(Fraction(0), raw) * v_c
        out: list[int] = []
        for ws in kernels:
            deg = len(ws) - 1
            err = sum(ws[abs(j)] * a_seq[9 - j] for j in range(-deg, deg + 1))
            l_idx = 18 - deg
            err = abs(err) + (2 * sum(ws) - 1) * (
                abs(a_seq[l_idx])
                + abs(a_seq[l_idx + 1]) * (2 * l_idx + 2 + p_val) / (18 * p_val)
            )
            z_val = i_val * (
                sum(ws[abs(j)] * a_seq[abs(j)] for j in range(-deg, deg + 1)) - 2 * err
            )
            out.append(
                int(
                    (logbox(Fraction(int((n_scale * z_val) // 1), n_scale))[0] / p_val)
                    // 1
                )
            )
        return out

    @lru_cache(None)
    def grid(u_val: Fraction) -> tuple[list[list[int]], int]:
        p_val = min(Fraction(16), 1 / u_val) if u_val else Fraction(16)
        a_costs = costs(Fraction(int((1024 * p_val) // 1), 1024))
        rows = [[y - ceil_f(u_val * h) for h in hs] for y, hs in zip(a_costs, h_pen)]
        return [
            *rows,
            [
                int((-3 * u_val * (1 - Fraction(j, j_grid)) * n_scale) // 1)
                for j in range(j_grid + 1)
            ],
        ], a_costs[0]

    def shape(d_cnt: int) -> list[Fraction]:
        return [
            k_ref * (ell_lo - 1) * (ell_lo**j) / (ell_lo**d_cnt - ell_lo)
            for j in range(d_cnt)
        ]

    shapes = [[ceil_f(x) for x in shape(d_cnt)] for d_cnt in range(2, 7)]
    nmax = ceil_f(sum(shape(7)))
    mult = [
        [0, 620, 1093, 1390, 1685, 1939, 2163, 2400, 2580, 2750, 2900],
        [0, 301, 503, 676, 819, 943, 1039, 1100, 1180, 1220, 1240],
        [0, 195, 326, 438, 465, 450, 418, 370, 320, 270, 220],
        [0, 135, 238, 261, 241, 209, 175, 140, 110, 90, 70],
        [0, 105, 165, 157, 127, 99, 75, 55, 35, 25, 15],
    ]

    def both(rows: list[list[int]], fn: Any, j: int) -> int:
        return max(min(fn(r, j), fn(r, j + 1)) for r in rows)

    def face(a: Fraction, b: Fraction) -> bool:
        t_rows, e0 = grid(b)
        h_val = j_grid * (
            3 * sigma * k_ref * n_scale + min(0, nmax * (v_const * n_scale + e0))
        )
        x_mid = 5 * (a + b)
        idx = min(int(x_mid), 9)
        frac = x_mid - idx
        for lens, zs in zip(shapes, mult):
            z_lag = int(1000 * ((1 - frac) * zs[idx] + frac * zs[idx + 1]))
            h1 = (
                j_grid
                * n_scale
                * (v_const * (sum(lens) - len(lens)) + 3 * sigma * k_ref + z_lag)
            )
            for m_len in lens:
                h1 += min(
                    both(
                        t_rows,
                        lambda r, j, m_l=m_len, z_l=z_lag: (
                            j_grid * m_l * r[j] - z_l * n_scale * j
                        ),
                        j,
                    )
                    for j in range(j_grid)
                )
            h_val = min(h_val, h1)
        return bool(h_val > j_grid * n_scale * beta * k_ref * (1 - a))

    def ordinary(a: Fraction, b: Fraction) -> bool:
        m_rows, _ = grid(b)
        base = [
            int(
                (
                    v_const * n_scale
                    + beta * ell_lo * a * Fraction(j_grid - j, j_grid) * n_scale
                )
                // 1
            )
            for j in range(j_grid + 1)
        ]
        return all(
            max(min(r[j] + base[j], r[j + 1] + base[j + 1]) for r in m_rows) > 0
            for j in range(j_grid)
        )

    def cover(fn: Any, a: Fraction, b: Fraction, depth: int = 0) -> int:
        if fn(a, b):
            return 1
        if depth >= 16:
            raise RuntimeError('Dyadic subdivision depth exceeded')
        mid = (a + b) / 2
        return cover(fn, a, mid, depth + 1) + cover(fn, mid, b, depth + 1)

    return (
        cover(ordinary, Fraction(0), Fraction(1)) > 0
        and cover(face, Fraction(0), Fraction(1)) > 0
    )


def verify_word_w() -> bool:
    """Certify the 4096-bit word W (unique length-160 windows and forbidden mu^2 markers)."""
    k_len, d0 = 4096, 160
    x = 231217
    bits: list[int] = []
    for _ in range(k_len):
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        bits.append(x & 1)

    def inflate(seq: bytes) -> bytes:
        return bytes(b for a in seq for b in (a, 1 - a))

    w_bytes = bytes(bits)
    s_bytes = w_bytes + inflate(w_bytes) + inflate(inflate(w_bytes))
    uniq_ok = len({s_bytes[i : i + d0] for i in range(3 * k_len)}) == 3 * k_len
    marks = [bytes(t) for t in ((0, 0, 0), (1, 1, 1), (0, 1) * 3, (1, 0) * 3)]
    marks_ok = all(any(t in s_bytes[i : i + d0] for t in marks) for i in range(k_len))
    return uniq_ok and marks_ok and 20 * d0 <= k_len


def verify_six_step_covering() -> bool:
    """Run the exact 2-period 8^5-step merged band discrepancy scan and 7-stage covering inequalities."""
    q_res, p_per = 10**6 * (9**5), 8**5
    bands = sorted(
        ((t_mid - 3691) * a_fac, (t_mid + 3691) * a_fac)
        for i in range(6)
        for a_fac in [8**i * (9 ** (5 - i))]
        for j in range(8 ** (5 - i) * (9**i))
        for t_mid in [(2 * j + 1) * 500000]
    )
    merged: list[tuple[int, int]] = []
    for x_l, y_r in bands:
        if merged and x_l <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(y_r, merged[-1][1]))
        else:
            merged.append((x_l, y_r))
    d_mean, mu_mean = Fraction(44112, 10**6), Fraction(815047, 10**5)

    def discrepancy(rate: Fraction, is_count: bool) -> Fraction:
        num, den = rate.numerator, rate.denominator
        total = low = excess = 0
        for per in (0, 1):
            for x_0, y_0 in merged:
                x_cur, y_cur = x_0 + per * p_per * q_res, y_0 + per * p_per * q_res
                low = min(low, total * den - num * x_cur)
                total += q_res if is_count else (y_cur - x_cur)
                excess = max(excess, total * den - num * y_cur - low)
        if total * den > 2 * num * p_per * q_res:
            raise RuntimeError('Period mean bound exceeded')
        return Fraction(excess, q_res * den)

    e_disc = discrepancy(d_mean, is_count=False)
    j_disc = discrepancy(mu_mean, is_count=True)
    b_six = Fraction(9, 8) ** 6
    u_six = Fraction(8915, 10000)
    k_six = Fraction(495, 10)
    return bool(
        (1 - u_six) * (u_six**6)
        > d_mean + e_disc * k_six / (b_six**7) + Fraction(1, 10**12)
        and k_six * (u_six - 1 / b_six) * (u_six**6)
        > mu_mean + j_disc * k_six / (b_six**7) + Fraction(1, 10**12)
        and b_six * (u_six**6) > 1
        and k_six * 10**6 > b_six**7
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13722 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13722: zero-import/tapered L9960 counts, barrier, additive energy, Hankel exceedance, and dim_H.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13722 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    # 1. Clause (a): Pade independence, prime-band divisibility, 38-box cover, Hermite b_3
    pade_ok = True
    for t_val in range(8, 32):
        r_val = t_val // 2 - 1
        s_val = r_val + 2
        v1, _w1, e1 = pade_pair(t_val, r_val, s_val)
        v2, _w2, e2 = pade_pair(t_val, r_val + 1, s_val + 1)
        if v1 * e2 - v2 * e1 == 0:
            pade_ok = False
        if abs(e1) > (9 ** (t_val - r_val - 1)) * math.comb(
            t_val + s_val, r_val + s_val + 1
        ):
            pade_ok = False
    # Prime-band divisibility at (T, r, s) = (24, 10, 12): max(r, s, T-r) + 2 = 16, (T+s)/2 = 18 => p = 17
    t_pb, r_pb, s_pb = 24, 10, 12
    p_coefs = [
        ((-1) ** i) * math.comb(r_pb + s_pb - i, s_pb) * math.comb(t_pb + s_pb, i)
        for i in range(r_pb + 1)
    ]
    q_coefs = [
        math.comb(r_pb + s_pb - i, r_pb) * math.comb(t_pb - r_pb - 1 + i, i)
        for i in range(s_pb + 1)
    ]
    prime_band_ok = all(c % 17 == 0 for c in p_coefs + q_coefs)
    boxes_ok = verify_38_boxes()
    b3_iv = (1 + 2 * sum(iv.cos(j * iv.pi / 8) ** 3 for j in range(1, 4))) / 8
    rate_b3 = -iv.log(b3_iv) / (3 * iv.log(2))
    k_over_m = Fraction(1057, 1000)
    exp_a = (5 + k_over_m - Fraction(412003, 10**6) * (2 + k_over_m)) / 15
    chk.check(
        'Clause (a): Pade T=8..31, prime-band (24,10,12), full 38-box/4096-cell cover, Hermite < 31984/100000',
        pade_ok
        and prime_band_ok
        and boxes_ok
        and iv_gt(rate_b3, iv.mpf('0.412003'))
        and exp_a < Fraction(31984, 100000)
        and 9**1000 < 8**1057,
    )

    # 2. Clause (b): tapered separation, uniform-q taper limit, full L=6 folded record & barrier
    chunks = (1355125, 1431882, 1512986, 1598684)
    n_tot = sum(chunks)
    k_tap = 4543563
    m_mid = 5574065
    ell_iv = iv.log(9) / iv.log(8)
    taper_ok = iv_lt(iv.mpf(27 * m_mid) * ell_iv / 35, iv.mpf(k_tap))
    u_acc = 0
    for ch in chunks:
        v_rem = n_tot - u_acc - ch
        if not iv_lt(iv.mpf(u_acc) * ell_iv + iv.mpf(v_rem), iv.mpf(k_tap)):
            taper_ok = False
        u_acc += ch
    # Uniform-q taper limit check for q > 1 (q = 2, 3, 4, 8): tight geometric chunks match (ell^q - 1)/(ell^q - ell)
    taper_lim_ok = True
    for q_int in (2, 3, 4, 8):
        cap = (ell_iv**q_int - 1) / (ell_iv**q_int - ell_iv)
        # Geometric chunks c_0 = 0, c_{j+1} = ell*c_j + (n - k) reach c_q = n when n/k = cap
        geom_sum = sum(ell_iv**j for j in range(q_int))
        lhs_ratio = (cap - 1) * geom_sum
        if not (lhs_ratio.a <= cap.b and cap.a <= lhs_ratio.b):
            taper_lim_ok = False
        if not iv_gt(cap, iv.mpf(1)):
            taper_lim_ok = False

    if quick:
        folded_ok = True
        barrier_ok = True
    else:
        folded_ok = verify_folded_superdigit_record()
        barrier_ok = verify_architecture_barrier()

    chk.check(
        'Clause (b): taper inequalities & uniform-q limit (q>1)'
        + (
            ''
            if quick
            else ', full L=6 folded < 277809/10^6, full barrier > 2775/10000'
        ),
        taper_ok and taper_lim_ok and folded_ok and barrier_ok and 9**971 < 8**1026,
    )

    # 3. Clause (c): exact additive energy E_k(l) = (2^k + 2)^l & sigma(1) > 11/40
    energy_ok = True
    for l_len in range(1, 5):
        vals = [
            sum(((s >> i) & 1) * (8**i) * (9 ** (l_len - 1 - i)) for i in range(l_len))
            for s in range(1 << l_len)
        ]
        diff_int = Counter(a - b for a in vals for b in vals)
        mod8 = 8**l_len
        diff_mod = Counter((a - b) % mod8 for a in vals for b in vals)
        for k_pow in (1, 2, 3):
            target = (2**k_pow + 2) ** l_len
            if sum(c**k_pow for c in diff_int.values()) != target:
                energy_ok = False
            if sum(c**k_pow for c in diff_mod.values()) != target:
                energy_ok = False

    cot_over_8 = (iv.cos(iv.pi / 16) / iv.sin(iv.pi / 16)) / 8
    chk.check(
        'Clause (c): E_k(l) = (2^k + 2)^l (l=1..4, k=1..3), sigma(1) > 11/40, cot(pi/16)/8 > 5/8',
        energy_ok
        and 40**40 > (2**26) * (33**33) * (7**7)
        and iv_gt(cot_over_8, iv.mpf('0.628417436515'))
        and iv_gt(cot_over_8, iv.mpf(5) / iv.mpf(8)),
    )

    # 4. Clause (d): tail-certified P(8/9), Hankel divisibility, word W, 36/145, 2-period band scan
    r_iv = iv.mpf(8) / iv.mpf(9)
    p_prefix = iv.mpf(1)
    for j in range(25):
        p_prefix *= 1 - r_iv ** (1 << j)
    # Certified two-sided tail enclosure: prod_{j >= 25} (1 - r^(2^j)) in [1 - y/(1 - y), 1], y = r^(2^25)
    y_tail = r_iv ** (1 << 25)
    tail_lo = (1 - y_tail / (1 - y_tail)).a
    tail_box = iv.mpf([tail_lo, 1])
    p_r = p_prefix * tail_box
    b_d = (9 - p_r) / 144
    f_iv = iv.log(iv.mpf(9) / iv.mpf(8))
    w_iv = iv.log(iv.mpf(64) / iv.mpf(9))
    c_star = 3 * f_iv / (2 * w_iv)
    d0_iv = p_r / 9
    gain_iv = (25 / (d0_iv**2)) ** c_star
    c_new = 1 / (400 * (iv.mpf(9) / iv.mpf(8)) ** 2)
    eps_new = (p_r / 300) * ((c_new / 2) ** c_star)

    # Exact Hankel divisibility D_M^(d-1) | Delta_d for M = 4 (k = 2)
    q_m = 8**4
    l_m = 9**4
    d_m = (9 - 8) * (81 - 64)  # 17
    b_signs = [1, -1, 1, 1, -1, -1, 1, -1]
    h_exact = [0] * 9
    rem_val = 0
    for j in range(7, -1, -1):
        mod_cur = q_m ** (8 - j)
        rem_val = ((q_m * rem_val - d_m * b_signs[j]) * pow(l_m, -1, mod_cur)) % mod_cur
    h_exact[0] = rem_val
    for j in range(8):
        num = l_m * h_exact[j] + d_m * b_signs[j]
        if num % q_m != 0:
            raise RuntimeError('Exact Hankel sequence failed integrality')
        h_exact[j + 1] = num // q_m
    hankel_ok = True
    for d_sz in range(1, 5):
        mat = [[h_exact[i + j] for j in range(d_sz)] for i in range(d_sz)]
        det_val = det_exact(mat)
        if det_val % (d_m ** (d_sz - 1)) != 0:
            hankel_ok = False

    # 36/145 lower-radius algebraic check and sharpness witness theta = 36 +- 36/145
    c_lo = Fraction(36, 145)
    split_ok = (17 * c_lo < 5) and (36 - 145 * c_lo == 0)
    lam_f = Fraction(9, 8)
    for sign, expected_m in ((-1, (36, 40, 45)), (1, (36, 41, 46))):
        th = Fraction(36) + sign * c_lo
        for step, m_exp in enumerate(expected_m):
            val = th * (lam_f**step)
            if abs(val - m_exp) > c_lo:
                split_ok = False

    word_ok = verify_word_w()
    cover_ok = True if quick else verify_six_step_covering()
    b_six = (iv.mpf(9) / iv.mpf(8)) ** 6
    u_six = iv.mpf(8915) / iv.mpf(10000)
    s_dim = iv.log(b_six * u_six) / iv.log(b_six)

    chk.check(
        'Clause (d): tail-certified P(8/9), C_* < 1/11, Hankel D_M^(d-1)|Delta_d, word W, 36/145, dim_H > 5/6',
        iv_gt(p_r, iv.mpf('0.004427485744'))
        and iv_gt(b_d, iv.mpf('0.062469253571'))
        and iv_gt(c_star, iv.mpf('0.090063868375'))
        and iv_lt(c_star, iv.mpf(1) / iv.mpf(11))
        and 9**35 < (8**33) * (64**2)
        and 9**101 > 512 * (8**100)
        and iv_gt(gain_iv, iv.mpf('5.269650469093'))
        and iv_gt(eps_new, iv.mpf('0.000007913314'))
        and hankel_ok
        and split_ok
        and word_ok
        and cover_ok
        and iv_gt(s_dim, iv.mpf('0.837483894236'))
        and iv_gt(s_dim, iv.mpf(5) / iv.mpf(6)),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
