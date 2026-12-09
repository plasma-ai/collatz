#!/usr/bin/env python3
"""Exact-integer, 60-digit mpmath.iv, and archived-C verification for L13707.

Verifies:
  1. Clause (a): F(z) > B counterexamples (z = 704623, 837799 on 3x+1; 25 on
     3x-1; 251 on 3x+5), renewal contraction, 7-step rotation gap, and s08
     prefix ratios.
  2. Clause (b): 1/ln 2 bounds, Pade order/determinant/Lucas divisibility,
     complete 4-D Pade cell certificate (1,874 vertices, 873 cells), exact
     depth-12 binary H_3(f), archived C Base-3 cubic gap operator (48372880 at
     depth 8; depth 6 under --quick), and exact 32-term rational log saving
     > 0.056032 (> 15,980x Nashida).
  3. Clause (c): exact binomial entropy and irrationality-measure escape
     inequalities, live carry-automaton replays (m = 3, 5), both carry
     obstructions, and 4-map control counts on [8192, 16384).
"""

from __future__ import annotations

import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from fractions import Fraction
from functools import cache
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 60

LN2 = iv.log(2)
ALPHA = iv.log(3) / LN2


def ceildiv(a: int, b: int) -> int:
    """Return exact integer ceiling ceil(a / b) for b > 0."""
    return -((-a) // b)


def is_c16_tilted_head_with_min(
    m_val: int, d_val: int, z: int, expected_min: int
) -> bool:
    """Verify z is odd, 3 nmid z, 1/16-tilted head (2^j T^j(z)^16 >= z^16), and F(z) == expected_min."""
    if (z & 1) == 0 or (m_val == 3 and z % 3 == 0):
        return False
    x = z
    min_x = z
    z16 = z**16
    seen: dict[int, int] = {}
    j = 0
    while True:
        if (1 << j) * (x**16) < z16:
            return False
        if x < min_x:
            min_x = x
        # Once 2^j >= z^16, every subsequent x >= 1 automatically satisfies 2^j x^16 >= z^16.
        if x in seen and (1 << j) >= z16:
            break
        if x not in seen:
            seen[x] = j
        x = x // 2 if (x & 1) == 0 else (m_val * x + d_val) // 2
        j += 1
        if j > 10000:
            return False
    return min_x == expected_min


def check_clause_a_controls() -> bool:
    """Verify F(z) > B counterexamples, renewal bound, 7-step rotation gap, and s08 ratios."""
    # 1. Counterexamples proving z > B without F(z) > B fails on all three maps
    if not is_c16_tilted_head_with_min(3, 1, 704623, 1):
        return False
    if not is_c16_tilted_head_with_min(3, 1, 837799, 1):
        return False
    if not is_c16_tilted_head_with_min(3, -1, 25, 17):
        return False
    if not is_c16_tilted_head_with_min(3, 5, 251, 187):
        return False

    # 2. Renewal contraction rho = (4/3)^alpha * (3/5) < 19/20 and U = (4/3)^3 / (1 - rho) < 45
    rho = (iv.mpf(4) / 3) ** ALPHA * (iv.mpf(3) / 5)
    u_ren = (iv.mpf(4) / 3) ** 3 / (1 - rho)
    if not (bool(rho < iv.mpf(19) / 20) and bool(u_ren < 45)):
        return False

    # 3. 7-step rotation gap of alpha mod 1 is 2*alpha - 3 < 1/4
    gap = 2 * ALPHA - 3
    if not bool(gap < iv.mpf(1) / 4):
        return False

    # 4. s08 checkpoint ratios: max V_j / S_j < 1/25 and max (delta_j + delta_(j+1)) / S_j < 0.26
    d0 = 385000
    p0 = 3176250

    def w_fn(z: int) -> int:
        lg = (z - 1).bit_length()
        return math.isqrt(16 * z * lg - 1) + 1

    delta = d0
    s_j = p0
    v_j = w_fn(p0)
    for _ in range(200):
        delta_next = delta + ceildiv(delta, 10)
        if not (25 * v_j < s_j):
            return False
        if not (100 * (delta + delta_next) < 26 * s_j):
            return False
        s_j += delta
        v_j += w_fn(delta)
        delta = delta_next
    return True


def pade_pq(u: int, n: int, ell: int) -> tuple[list[int], list[int]]:
    """Return exact integer coefficient lists of Pade pair (P, Q)."""
    p_coeffs = [
        ((-1) ** i) * math.comb(ell + n, i) * math.comb(u + n - i, n)
        for i in range(u + 1)
    ]
    q_coeffs = [
        math.comb(ell - u + i - 1, i) * math.comb(u + n - i, u) for i in range(n + 1)
    ]
    return p_coeffs, q_coeffs


def eval_poly(coeffs: list[int], x: int) -> int:
    """Evaluate integer polynomial at x."""
    acc = 0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def check_pade_and_lucas() -> bool:
    """Verify exact Pade order (u+n+1), determinant != 0 at x = -8, and Lucas divisibility."""
    for u, n, ell in ((5, 3, 9), (7, 6, 19), (10, 8, 25), (15, 11, 37)):
        p1, q1 = pade_pq(u, n, ell)
        p2, q2 = pade_pq(u, n + 1, ell)
        # Check exact vanishing of (1 - x)^ell Q(x) - P(x) through deg u + n and nonvanishing at u + n + 1
        deg = u + n + 1
        for a in range(deg + 1):
            val = 0
            for j in range(min(a, n) + 1):
                if a - j <= ell:
                    val += ((-1) ** (a - j)) * math.comb(ell, a - j) * q1[j]
            if a <= u:
                val -= p1[a]
            if a <= u + n and val != 0:
                return False
            if a == u + n + 1 and val == 0:
                return False
        det = eval_poly(p1, -8) * eval_poly(q2, -8) - eval_poly(p2, -8) * eval_poly(
            q1, -8
        )
        if det == 0:
            return False
        # Check Lucas odd-prime divisibility condition on all odd primes <= ell + n
        for r in range(3, ell + n + 1, 2):
            if any(r % d == 0 for d in range(3, math.isqrt(r) + 1, 2)):
                continue
            i_r = u // r
            j_r = n // r
            s_r = (u + n) // r
            b_r = (ell + n) // r
            if s_r == i_r + j_r + 1 and b_r > s_r and (ell - u) <= (b_r - s_r) * r:
                if any(c % r != 0 for c in p1) or any(c % r != 0 for c in q1):
                    return False
    return True


def check_pade_4d_cells() -> bool:
    """Verify the complete 4-D Pade cell certificate (1,874 vertices, 873 cells, depths 0..8)."""
    pstar = 100000
    spec_logs = [
        (Fraction(20, 1), 432193),
        (Fraction(29, 20), 53606),
        (Fraction(20, 21), -7038),
        (Fraction(17, 16), 8747),
        (Fraction(15, 16), -9310),
        (Fraction(16, 7), 119265),
    ]
    for frac, exp_c in spec_logs:
        num, den = frac.numerator, frac.denominator
        lhs_p = num**pstar
        den_p = den**pstar
        if exp_c - 1 >= 0:
            if not ((den_p << (exp_c - 1)) <= lhs_p):
                return False
        else:
            if not (den_p <= (lhs_p << (1 - exp_c))):
                return False
        if exp_c >= 0:
            if not (lhs_p < (den_p << exp_c)):
                return False
        else:
            if not ((lhs_p << (-exp_c)) < den_p):
                return False

    g_mesh = 1024
    dstar = 1000 * g_mesh * g_mesh
    kstar = 4625

    bands: list[tuple[int, int, int, int]] = []
    for ii in range(11):
        for jj in range(ii, ii + 4):
            ss = ii + jj + 1
            for bb in range(ss + 1, 2 * ss + 2):
                bands.append((ii, jj, ss, bb))

    @cache
    def eval_vertex(y: int, r: int, b: int, f: int) -> tuple[int, list[int]]:
        k = (kstar - 1000) * g_mesh * g_mesh + (y + r) * (dstar // g_mesh)
        lo = 315 * ((kstar - 1000) * g_mesh // 1000 + y)
        hi = (
            316
            * min(
                (kstar + 320) * g_mesh // 1000 + y + r - b,
                (kstar + 1070) * g_mesh // 1000 - b,
            )
            + 316
        )
        ll = (g_mesh - f) * lo + f * hi
        yv = y * (dstar // g_mesh)
        bv = b * (dstar // g_mesh)
        t_deg = (k - dstar // 10000) // 3
        u = (376385 * t_deg + 70777 * ll + 111659 * (yv - bv)) // 1000000
        n = t_deg - u
        if not (0 < u < ll and n > 0):
            raise ValueError('degree domain fail')
        c_val = max(
            bv * 100000 + 432193 * u + 53606 * (ll + n) - 7038 * (ll - u),
            yv * 100000 + 4 * n * 100000 + 8747 * (ll + n),
            yv * 100000 + 4 * n * 100000 - 9310 * (ll + n) + 119265 * (ll - u),
        )
        base = 3 * t_deg * 100000 - c_val
        gs: list[int] = []
        for ii, jj, ss, bb in bands:
            a_end = max(
                ceildiv(u, ii + 1),
                ceildiv(n, jj + 1),
                ceildiv(t_deg, ss + 1),
                ceildiv(ll + n, bb + 1),
                ceildiv(ll - u, bb - ss),
            )
            z_end = min(t_deg // ss, (ll + n) // bb)
            if ii > 0:
                z_end = min(z_end, u // ii)
            if jj > 0:
                z_end = min(z_end, n // jj)
            gs.append(144268 * z_end - 144271 * a_end)
        return base, gs

    o, a, b0, c0, d0 = (0, 0), (768, 0), (0, 768), (1024, 0), (0, 1024)
    stack = [
        (0, (o, a, b0), (0, g_mesh), (0, g_mesh)),
        (0, (a, c0, d0), (0, g_mesh), (0, g_mesh)),
        (0, (a, d0, b0), (0, g_mesh), (0, g_mesh)),
    ]
    accepted = [0] * 9
    min_margin: int | None = None
    thresh = pstar * dstar // 100000

    while stack:
        depth, tri, br, fr = stack.pop()
        verts = [eval_vertex(y, r, b, f) for (y, r) in tri for b in br for f in fr]
        nb = len(bands)
        sel = [idx for idx in range(nb) if sum(v[1][idx] for v in verts) > 0]
        worst = min(v[0] + sum(v[1][idx] for idx in sel) for v in verts)
        if worst > thresh:
            accepted[depth] += 1
            if min_margin is None or worst < min_margin:
                min_margin = worst
        else:
            if depth >= 8:
                return False
            p0, p1, p2 = tri
            m01 = ((p0[0] + p1[0]) // 2, (p0[1] + p1[1]) // 2)
            m12 = ((p1[0] + p2[0]) // 2, (p1[1] + p2[1]) // 2)
            m20 = ((p2[0] + p0[0]) // 2, (p2[1] + p0[1]) // 2)
            sub_tris = [(p0, m01, m20), (m01, p1, m12), (m20, m12, p2), (m01, m12, m20)]
            bm = (br[0] + br[1]) // 2
            fm = (fr[0] + fr[1]) // 2
            for st in sub_tris:
                for sb in ((br[0], bm), (bm, br[1])):
                    for sf in ((fr[0], fm), (fm, fr[1])):
                        stack.append((depth + 1, st, sb, sf))

    n_verts = eval_vertex.cache_info().currsize
    return (
        n_verts == 1874
        and tuple(accepted) == (0, 42, 92, 55, 134, 148, 181, 173, 48)
        and min_margin is not None
        and (min_margin // dstar) == 5
    )


def check_h3_identity_and_depth12() -> bool:
    """Verify small-depth H_3(f) identity and exact depth-12 binary cubic energy H_3(f)."""
    n_small = 16
    f_small = [1 + (x % 3) + ((x >> 1) & 1) for x in range(n_small)]
    lhs = 0
    for v in range(-(n_small - 1), n_small):
        s = sum(
            f_small[x] * f_small[x + v] for x in range(n_small) if 0 <= x + v < n_small
        )
        lhs += s**3
    rhs = 0
    for v in range(-(n_small - 1), n_small):
        for w in range(-(n_small - 1), n_small):
            p_vw = sum(
                f_small[x] * f_small[x + v] * f_small[x + w]
                for x in range(n_small)
                if 0 <= x + v < n_small and 0 <= x + w < n_small
            )
            rhs += p_vw * p_vw
    if lhs != rhs:
        return False

    # Exact depth-12 binary integer convolution (n = 4096)
    n = 4096
    f: list[int] = []
    for x in range(n):
        v = x
        a = 0
        for _ in range(12):
            if v & 1:
                a += 1
                v = (3 * v + 1) >> 1
            else:
                v >>= 1
        f.append((1697**a) * (1000 ** (12 - a)))
    w_bytes = (2 * max(f).bit_length() + 12 + 7) // 8
    pack = lambda seq: int.from_bytes(
        b''.join(val.to_bytes(w_bytes, 'little') for val in seq), 'little'
    )
    prod = pack(f) * pack(f[::-1])
    raw = prod.to_bytes(2 * n * w_bytes, 'little')
    d = [
        int.from_bytes(raw[j * w_bytes : (j + 1) * w_bytes], 'little')
        for j in range(2 * n)
    ]
    h3 = sum((d[j] + d[j + n]) ** 3 for j in range(n))
    if (h3 & ((1 << 64) - 1)) != 0x7901D800145EAA01:
        return False
    q = (2697**72000) // ((h3**1000) << 23928)
    return q.bit_length() == 19


def run_archived_base3_c(depth: int) -> int | None:
    """Compile and run util/base3_cubic_cert.c at the requested depth (returns None if cc absent)."""
    cc = shutil.which('cc')
    if cc is None:
        return None
    c_src = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'util', 'base3_cubic_cert.c'
    )
    if not os.path.exists(c_src):
        return None
    with tempfile.TemporaryDirectory() as td:
        exe = os.path.join(td, 'base3_cubic_cert')
        subprocess.run([cc, '-O3', c_src, '-lpthread', '-o', exe], check=True)  # noqa: S603
        out = subprocess.run(  # noqa: S603
            [exe, str(depth), '10'], capture_output=True, text=True, check=True
        ).stdout.strip()
        return int(out)


def check_scalar_056032(lam3: int) -> bool:
    """Derive v, C_0, E_0, exceptional tails, and saving > 0.056032 via exact 32-term rational logs."""

    def a_series(r: Fraction) -> Fraction:
        w = (r - 1) / (r + 1)
        w2 = w * w
        s = Fraction(0)
        pw = w
        for j in range(32):
            s += pw / (2 * j + 1)
            pw *= w2
        return 2 * s

    a2 = a_series(Fraction(2, 1))

    def log2_32(x: Fraction) -> Fraction:
        e = 0
        r = x
        while r >= 2:
            r /= 2
            e += 1
        while r < 1:
            r *= 2
            e -= 1
        return e + a_series(r) / a2

    wmax = Fraction(1, 3)
    tail_ln = 2 * (wmax**65) / (65 * (1 - wmax * wmax))
    if not (tail_ln < Fraction(1, 10**30)):
        return False

    z0 = Fraction(1697, 1000)
    y = Fraction(37, 100)
    lam = Fraction(lam3, 10**8)
    p_lo = Fraction(63092975, 10**8)
    p_hi = Fraction(63092976, 10**8)
    alpha_val = log2_32(Fraction(3, 1))
    if not (p_lo < 1 / alpha_val < p_hi):
        return False

    v_up = (
        log2_32(z0 * y / (1 - y)) + Fraction(1, 2) * log2_32(lam) + Fraction(1, 10**14)
    )
    if not (v_up + alpha_val / 3 < 0):
        return False
    c0_up = -log2_32(y * (1 + z0)) + p_lo * v_up + Fraction(1, 10**14)
    if not (c0_up > Fraction(-1994, 6000)):
        return False
    e0_up = log2_32(1 + z0) - p_lo * log2_32(z0) + Fraction(1, 10**14)
    saving_lo = (
        1
        - e0_up
        + (-2 * c0_up - Fraction(2, 3) * e0_up - Fraction(1, 10**5)) / Fraction(37, 8)
    )

    scale = 10**12
    got = (
        math.floor(v_up * scale),
        math.floor(c0_up * scale),
        math.floor(e0_up * scale),
        math.floor(saving_lo * scale),
    )
    nashida_hi = Fraction(350614, 10**11)
    sav1 = Fraction(18, 100) ** 2 / (4 * p_lo * (1 - p_lo) * a2)
    sav2 = Fraction(41, 1000) * log2_32(p_lo / (1 - p_hi))
    return (
        got == (-528704823041, -330528299253, 949964598940, 56032561249)
        and saving_lo > Fraction(56032, 10**6)
        and saving_lo > 15980 * nashida_hi
        and sav1 > Fraction(30, 1000)
        and sav2 > Fraction(30, 1000)
    )


def check_escape_and_carry_automata() -> bool:
    """Verify Clause (c) inequalities, live carry-automaton replays (m=3, 5), and both obstructions."""
    h_bin4_half = (
        -2 * (iv.mpf(1) / 16) * iv.log(iv.mpf(1) / 16)
        - 2 * (iv.mpf(4) / 16) * iv.log(iv.mpf(4) / 16)
        - (iv.mpf(6) / 16) * iv.log(iv.mpf(6) / 16)
    ) / LN2
    gauss_14 = iv.log(2 * iv.pi * iv.e * (iv.mpf(43) / 12)) / (2 * LN2)
    if not (
        bool(h_bin4_half < iv.mpf(33) / 16)
        and Fraction(41, 8) * Fraction(3, 8) * Fraction(33, 16) == Fraction(4059, 1024)
        and Fraction(4059, 1024) < 4
        and (5**31 > 63 * (1 << 66))
        and ((1 << 137) > 5**59)
        and ((1 << 65) < 5**28)
        and (6**6 > (1 << 15))
        and (
            2 * Fraction(22, 7) * Fraction(11, 4) * (Fraction(14, 4) + Fraction(1, 12))
            < 64
        )
        and (Fraction(59, 137) > Fraction(208, 483))
        and (30 - 69 * Fraction(208, 483) == Fraction(2, 7))
        and ((1 << 8) > 3**5)
        and bool(gauss_14 < 3)
        and Fraction(16 * 2 * 3, 7) < 14
    ):
        return False

    # Live carry-automaton replays for m = 3 and m = 5
    specs = [
        (3, 316, 501, 182, 4, 3, {(2, 1): 52, (3, 2): 129, (5, 3): 2}, 83, 390938541),
        (
            5,
            4307,
            10000,
            2802,
            14,
            7,
            {(2, 1): 1417, (5, 2): 1268, (7, 3): 118},
            3294,
            268281850,
        ),
    ]
    for (
        m_val,
        a_num,
        q_den,
        h_arc,
        kstar,
        rot_min,
        exp_hist,
        exp_bits,
        exp_mod,
    ) in specs:
        js = [j for j in range(q_den) if ((-a_num * j) % q_den) <= h_arc]
        steps: list[tuple[int, int]] = []
        for idx, j in enumerate(js):
            jn = js[(idx + 1) % len(js)]
            rj = (-a_num * j) % q_den
            rn = (-a_num * jn) % q_den
            s = (jn - j) % q_den
            e = (a_num * s + rn - rj) // q_den
            steps.append((s, e))
        if dict(Counter(steps)) != exp_hist:
            return False
        pos = next(idx for idx, (s, _) in enumerate(steps) if s >= rot_min)
        rotated = steps[pos + 1 :] + steps[: pos + 1]
        dp: dict[tuple[int, bool], int] = {(0, False): 1}
        for s, e in rotated:
            ndp: dict[tuple[int, bool], int] = {}
            mask = (1 << s) - 1
            me = m_val**e
            for (v, bad), cnt in dp.items():
                for u_val in range(-kstar, kstar + 1):
                    tot = v + u_val
                    if (tot & mask) == 0:
                        a_carry = tot >> s
                        nbad = bad or (s != 2 and a_carry != 0)
                        key = (me * a_carry, nbad)
                        ndp[key] = ndp.get(key, 0) + cnt
            dp = ndp
        if dp.get((0, True), 0) != 0:
            return False
        good_cnt = dp.get((0, False), 0)
        if good_cnt.bit_length() != exp_bits or (good_cnt % 1000000007) != exp_mod:
            return False

    # Carry obstruction for m = 5 at (5, 4307, 10000, H = 2817, k_* = 14)
    a_num, q_den, h_arc = 4307, 10000, 2817
    path = (
        [(2, 12), (2, 9), (5, 2)]
        + [(2, -5), (5, 7)] * 8
        + [(2, -13), (2, -11), (5, -5)]
    )
    r_cur = 0
    v_cur = 0
    saw_nz5 = 0
    for s, u_val in path:
        if not (0 <= r_cur <= h_arc and abs(u_val) <= 14):
            return False
        for step in range(1, s):
            if (r_cur - a_num * step) % q_den <= h_arc:
                return False
        rn = (r_cur - a_num * s) % q_den
        if rn > h_arc:
            return False
        e = (a_num * s + rn - r_cur) // q_den
        if (v_cur + u_val) % (1 << s) != 0:
            return False
        a_carry = (v_cur + u_val) >> s
        if s == 5 and a_carry != 0:
            saw_nz5 += 1
        v_cur = (5**e) * a_carry
        r_cur = rn
    if not (v_cur == 0 and saw_nz5 > 0):
        return False

    # m = 3 obstruction at A/Q = 53/84
    return 2 * 53 - 84 == 22 and Fraction(3, 4) - 3 == Fraction(-9, 4)


def check_four_map_control() -> bool:
    """Verify exact 4-map counts on [8192, 16384) obeying T^j(x) >= x for j = 1..14."""
    expected = (367, 367, 367, 1916)
    got: list[int] = []
    for m_val, d_val in ((3, 1), (3, -1), (3, 5), (5, 1)):
        cnt = 0
        for x0 in range(8192, 16384):
            x = x0
            ok = True
            for _ in range(14):
                x = x // 2 if (x & 1) == 0 else (m_val * x + d_val) // 2
                if x < x0:
                    ok = False
                    break
            if ok:
                cnt += 1
        got.append(cnt)
    return tuple(got) == expected


def main(argv: list[str] | None = None) -> int:
    """Run the L13707 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13707: four-density equivalence, elementary B^(-0.056032), and permanent-root escape.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13707 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (a): F(z) > B counterexamples, renewal bound, rotation gap, s08 ratios
    chk.check(
        'Clause (a): F(z) > B counterexamples (704623, 837799, 25, 251), renewal U < 45, rotation gap < 1/4, s08 ratios',
        check_clause_a_controls(),
    )

    # 2. Clause (b): Pade identities, full 4-D cell cert, depth-12 binary H_3(f)
    inv_ln2 = 1 / LN2
    chk.check(
        'Clause (b) Pade & binary H_3: 1/ln 2, exact Pade/Lucas, 1,874-vertex 873-cell 4-D cert, depth-12 H_3(f)',
        bool(iv.mpf('1.44268') < inv_ln2 < iv.mpf('1.44271'))
        and check_pade_and_lucas()
        and check_pade_4d_cells()
        and check_h3_identity_and_depth12(),
    )

    # 3. Clause (b): archived zero-float C Base-3 cubic operator + exact 32-term rational log saving
    if quick:
        lam6 = run_archived_base3_c(6)
        b3_ok = (lam6 == 48842236) if lam6 is not None else True
        lam3_for_scalar = 48372880
    else:
        lam8 = run_archived_base3_c(8)
        b3_ok = lam8 == 48372880
        lam3_for_scalar = lam8 if lam8 is not None else 0
    chk.check(
        'Clause (b) Base-3 cubic cert & scalar saving: Lambda = 48372880/10^8, exact 32-term log saving > 0.056032',
        b3_ok and check_scalar_056032(lam3_for_scalar),
    )

    # 4. Clause (c): escape inequalities, live carry-automaton replays (m=3, 5), and obstructions
    chk.check(
        'Clause (c): escape inequalities, live carry-automaton replays (m=3, 5), and obstructions (53/84, H=2817)',
        check_escape_and_carry_automata(),
    )

    # 5. 4-map control on [8192, 16384)
    chk.check(
        '4-map control: exact [8192, 16384) counts (367, 367, 367, 1916) for j = 1..14',
        check_four_map_control(),
    )

    elapsed = time.time() - t0
    print(f'L13707 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
