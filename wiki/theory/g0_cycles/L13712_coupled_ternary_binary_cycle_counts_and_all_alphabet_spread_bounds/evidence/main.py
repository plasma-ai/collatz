#!/usr/bin/env python3
"""Exact integer, Fraction, and 150-dps mpmath.iv verification suite for L13712.

Verifies:
  1. Clauses (a), (c), (d) exact rational and 150-dps exponent conversions
     (R = 78.9 subcubic, R = 8.87 subquadratic, unrestricted binary < H^1.90,
     D_bin, L13505(b) companions, raw CRT charges P/J & failure branch, and
     3^(k/36) spread < 12/25).
  2. Clause (b) five-tile Kac identity and spread-256 wall crossing < 0.446498.
  3. Clauses (a)-(b) paired two-path dyadic and ternary recurrences on exact
     periodic orbits.
  4. Clause (f) all four zero-import structural obstructions (including exact
     two-tilt excess in (131e-10, 132e-10) and 4/mu = 0.781814204160733...).
  5. Exact integer Collatz-Wielandt spectral certificates:
     - always: all four depth-4 Clause (d1) failure-branch rows;
     - default (non---quick): both depth-6 Clause (d1) high-tilt rows and all
       eight depth-6 Clause (e) rows (caps 3, 4, 5, infinite alphabet) plus
       pressure and bad-piece freezing inequalities;
     - --all-heavy: full replay of Clauses (a) (D=14..17), (b) (Q=3^9), and
       depth-8 rows in Clauses (c) and (d1).
"""

from __future__ import annotations

import itertools
import math
import time
from bisect import bisect_right
from fractions import Fraction
from functools import lru_cache
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]
import numpy as np
from gmpy2 import iroot  # type: ignore[import-untyped]
from scipy.sparse import coo_matrix  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

mp: Any = _mp


def check_truncated(iv_val: Any, prefix_str: str) -> bool:
    """Return True iff iv_val lies strictly inside [prefix, prefix + 1 ULP]."""
    dot = prefix_str.index('.')
    digits = len(prefix_str) - dot - 1
    lo = mp.mpf(prefix_str)
    hi = lo + mp.mpf(10) ** (-digits)
    return bool(mp.mpf(iv_val.a) >= lo and mp.mpf(iv_val.b) <= hi)


def verify_finite_cap_cw(
    cap_e: int,
    tilt: Fraction,
    h_ord: Fraction,
    depth_iters: list[tuple[int, int]],
    vscale: int,
    p_upper: int,
    denom_p: int,
    rounded: bool,
) -> bool:
    """Exact integer Collatz-Wielandt check for finite-alphabet ternary caps."""
    h_num, h_den = h_ord.numerator, h_ord.denominator
    den = 30000 if rounded else tilt.denominator ** (cap_e - 1)
    if rounded:
        ws = [math.ceil(den * (tilt**j)) for j in range(cap_e)]
    else:
        ws = [
            (tilt.numerator**j) * (tilt.denominator ** (cap_e - 1 - j))
            for j in range(cap_e)
        ]

    v_cur: np.ndarray | None = None
    tables: list[list[np.ndarray]] = []
    q_mod = 1
    p_mod = 2
    for depth, iters in depth_iters:
        q_mod = 3**depth
        p_mod = 2 * q_mod
        if v_cur is None:
            v_cur = np.ones((p_mod, q_mod), dtype=np.float64)
        else:
            v_cur = np.tile(v_cur, (3, 3))
        idx = np.arange(p_mod)[:, None]
        x_grid = np.arange(q_mod)
        powers = np.array([pow(2, j, 3 * q_mod) for j in range(p_mod)])[:, None]
        tables = []
        for c_lift in range(3):
            rows = []
            for e_val in range(1, cap_e + 1):
                z_val = (powers - 1 + (1 << e_val) * (x_grid + c_lift * q_mod)) % (
                    3 * q_mod
                )
                rows.append(
                    np.where(z_val % 3 == 0, idx * q_mod + z_val // 3, p_mod * q_mod)
                )
            tables.append(rows)

        def apply_op(
            v_arr: np.ndarray,
            weights: list[Any],
            _tables: list[list[np.ndarray]] = tables,
        ) -> list[np.ndarray]:
            flat = np.append(v_arr.ravel(), 0)
            out = []
            for rows in _tables:
                t_a = sum(
                    w * np.roll(flat[row], -j, axis=0)
                    for j, (w, row) in enumerate(zip(weights, rows), 1)
                )
                out.append(
                    sum(w * np.roll(t_a, j, axis=0) for j, w in enumerate(weights, 1))
                )
            return out

        wf = [w / den for w in ws]
        hf = float(h_ord)
        for _ in range(iters):
            ms = apply_op(v_cur, wf)
            v_cur = sum(m_x**hf for m_x in ms) ** (1.0 / hf)
            v_cur = np.maximum(v_cur, 1e-12)
            v_cur /= np.max(v_cur)

    if v_cur is None or vscale * (sum(ws) ** 2) >= (1 << 62):
        return False

    def apply_int(v_arr: np.ndarray) -> list[np.ndarray]:
        flat = np.append(v_arr.ravel(), 0)
        out = []
        for rows in tables:
            t_a = sum(
                w * np.roll(flat[row], -j, axis=0)
                for j, (w, row) in enumerate(zip(ws, rows), 1)
            )
            out.append(sum(w * np.roll(t_a, j, axis=0) for j, w in enumerate(ws, 1)))
        return out

    v_int = np.maximum(1, np.rint(vscale * v_cur)).astype(np.int64)
    ms_int = apply_int(v_int)
    s_scale = 10**8
    for j in range(0, p_mod, 20):
        sl = slice(j, j + 20)
        d_arr = v_int[sl].astype(object) * p_upper * (den**2)
        if h_den == 1:
            lhs = sum((m_x[sl].astype(object) * denom_p) ** h_num for m_x in ms_int)
            if not bool(np.all(lhs <= d_arr**h_num)):
                return False
        else:
            used = np.zeros(v_int[sl].shape, dtype=np.int64)
            for m_x in ms_int:
                ratio = (m_x[sl].astype(float) / v_int[sl]) * (
                    denom_p / (p_upper * den**2)
                )
                y_val = np.ceil(s_scale * (ratio ** float(h_ord))).astype(np.int64) + 1
                used += y_val
                if not bool(
                    np.all(
                        (y_val.astype(object) ** h_den) * (d_arr**h_num)
                        >= (s_scale**h_den)
                        * ((m_x[sl].astype(object) * denom_p) ** h_num)
                    )
                ):
                    return False
            if not bool(np.all(used <= s_scale)):
                return False
    return True


def verify_inf_geom_cw(tilt: Fraction, u_cert: int) -> bool:
    """Exact depth-6 h=2 infinite-geometric ternary spectral check."""
    scale = 10**8
    v_cur: np.ndarray | None = None
    p_mod = 2
    step_fn: Any = None
    for depth, iters in ((5, 40), (6, 22)):
        q_mod = 3**depth
        p_mod = 2 * q_mod
        r_idx = np.arange(p_mod)[:, None]
        w_idx = np.arange(q_mod)
        powers = np.array([pow(2, i, 3 * q_mod) for i in range(p_mod)])[:, None]
        indices = []
        perm = []
        for c_lift in range(3):
            a0 = powers + w_idx + c_lift * q_mod
            e_arr = (a0 % 3 != 2).astype(np.int8) + 1
            indices.append((e_arr, (((1 << e_arr) * a0 - 1) // 3) % q_mod, a0 % 3 != 0))
        for j in range(5):
            h0 = pow(4, 1 << j, 3 * q_mod)
            perm.append(
                (
                    (r_idx + (2 << j)) % p_mod,
                    ((h0 * w_idx + (h0 - 1) // 3) % q_mod)[None, :],
                )
            )

        def step(
            v_arr: np.ndarray,
            exact: bool,
            _p: int = p_mod,
            _r: np.ndarray = r_idx,
            _idx: list[Any] = indices,
            _perm: list[Any] = perm,
        ) -> list[np.ndarray]:
            def mul(arr: np.ndarray, fac: Fraction) -> np.ndarray:
                if exact:
                    return (arr * math.ceil(scale * fac) + scale - 1) // scale
                return arr * float(fac)

            def geom(arr: np.ndarray, fac: Fraction, inner: bool) -> np.ndarray:
                b_arr = arr
                for j in range(5):
                    other = b_arr[_perm[j]] if inner else np.roll(b_arr, 1 << j, axis=0)
                    b_arr = b_arr + mul(other, fac ** (1 << j))
                if exact:
                    b_arr = b_arr + math.ceil(int(arr.max()) * (fac**32) / (1 - fac))
                return b_arr

            h_mat = geom(v_arr, tilt * tilt, True)
            ms = []
            for e_arr, w_arr, ok_arr in _idx:
                a_arr = h_mat[(_r + e_arr) % _p, w_arr]
                a_arr = np.where(
                    ok_arr,
                    np.where(
                        e_arr == 1, mul(a_arr, 1 - tilt), mul(a_arr, (1 - tilt) * tilt)
                    ),
                    0,
                )
                ms.append(mul(np.roll(geom(a_arr, tilt, False), 1, axis=0), 1 - tilt))
            return ms

        step_fn = step
        v_cur = np.ones((p_mod, q_mod)) if v_cur is None else np.tile(v_cur, (3, 3))
        for _ in range(iters):
            a_m, b_m, c_m = step(v_cur, False)
            v_n = np.sqrt(a_m * a_m + b_m * b_m + c_m * c_m)
            v_cur = np.maximum(v_n, 1e-10)
            v_cur /= v_cur.max()

    if v_cur is None or step_fn is None:
        return False
    v_int = np.maximum(1, np.rint(scale * v_cur).astype(np.int64))
    ms_int = step_fn(v_int, True)
    for j in range(0, p_mod, 40):
        sl = slice(j, j + 40)
        lhs = sum((m_x[sl].astype(object) * scale) ** 2 for m_x in ms_int)
        rhs = (v_int[sl].astype(object) * u_cert) ** 2
        if not bool(np.all(lhs <= rhs)):
            return False
    return True


def run_binary_spectral_fast(
    tilt: Fraction,
    h_ord: Fraction,
    depth_iters: list[tuple[int, int]],
    vscale: int,
    mode: str,
    param: int,
) -> int:
    """Parity-split candidate + exact integer Collatz-Wielandt verifier for binary {1,2}."""
    a_w, b_w = tilt.numerator, tilt.denominator
    h_num, h_den = h_ord.numerator, h_ord.denominator
    hf = float(h_ord)
    inv_hf = 1.0 / hf
    v_cur: np.ndarray | None = None
    adm = {
        (0, 0): [(1, 1), (2, 2)],
        (0, 1): [(2, 1)],
        (0, 2): [(1, 2)],
        (1, 0): [(1, 2), (2, 1)],
        (1, 1): [(1, 1)],
        (1, 2): [(2, 2)],
    }

    for depth, iters in depth_iters:
        q_mod = 3**depth
        p_mod = 2 * q_mod
        if v_cur is None:
            v_cur = np.ones((p_mod, q_mod), dtype=np.float32)
        else:
            v_cur = np.tile(v_cur, (3, 3))
        if iters == 0:
            continue
        pow2 = np.array([pow(2, i, 3 * q_mod) for i in range(p_mod)], dtype=np.int32)
        x_all = np.arange(q_mod, dtype=np.int32)
        w_slices = [x_all[0::3], x_all[1::3], x_all[2::3]]
        a_even = np.arange(0, p_mod, 2, dtype=np.int32)
        a_odd = np.arange(1, p_mod, 2, dtype=np.int32)
        q3 = q_mod // 3
        p2 = q_mod
        wf = {
            (1, 1): np.float32(1.0),
            (2, 2): np.float32((a_w / b_w) ** 2),
            (1, 2): np.float32(a_w / b_w),
            (2, 1): np.float32(a_w / b_w),
        }
        shift_c = {
            f_e: [(((1 << f_e) * c_l) % 3) * q3 for c_l in range(3)] for f_e in (1, 2)
        }

        def build_y0(
            a_arr: np.ndarray,
            w_arr: np.ndarray,
            da: int,
            f_e: int,
            _p: int = p_mod,
            _q: int = q_mod,
            _p2: np.ndarray = pow2,
        ) -> tuple[np.ndarray, np.ndarray]:
            ap = (a_arr + da) % _p
            z_val = (_p2[ap][:, None] - 1 + (1 << f_e) * w_arr[None, :]) % (3 * _q)
            return ap[:, None], (z_val // 3)

        blk = 512
        for _ in range(iters):
            v_new = np.empty_like(v_cur)
            for a_par, a_full in ((0, a_even), (1, a_odd)):
                for s0 in range(0, p2, blk):
                    a_sub = a_full[s0 : s0 + blk]
                    for w_mod in (0, 1, 2):
                        w_sub = w_slices[w_mod]
                        pairs = adm[(a_par, w_mod)]
                        if len(pairs) == 1:
                            e1, f1 = pairs[0]
                            ap, y0 = build_y0(a_sub, w_sub, f1 - e1, f1)
                            s_f = shift_c[f1]
                            acc = np.zeros(y0.shape, dtype=np.float32)
                            for c_l in range(3):
                                y_c = y0 + s_f[c_l]
                                y_c = np.where(y_c >= q_mod, y_c - q_mod, y_c)
                                acc += np.exp2(hf * np.log2(v_cur[ap, y_c]))
                            res = wf[(e1, f1)] * np.exp2(inv_hf * np.log2(acc))
                        else:
                            (e1, f1), (e2, f2) = pairs
                            ap1, y0_1 = build_y0(a_sub, w_sub, f1 - e1, f1)
                            ap2, y0_2 = build_y0(a_sub, w_sub, f2 - e2, f2)
                            s_f1, s_f2 = shift_c[f1], shift_c[f2]
                            w1, w2 = wf[(e1, f1)], wf[(e2, f2)]
                            acc = np.zeros(y0_1.shape, dtype=np.float32)
                            for c_l in range(3):
                                y1 = y0_1 + s_f1[c_l]
                                y1 = np.where(y1 >= q_mod, y1 - q_mod, y1)
                                y2 = y0_2 + s_f2[c_l]
                                y2 = np.where(y2 >= q_mod, y2 - q_mod, y2)
                                sm = w1 * v_cur[ap1, y1] + w2 * v_cur[ap2, y2]
                                acc += np.exp2(hf * np.log2(sm))
                            res = np.exp2(inv_hf * np.log2(acc))
                        v_new[a_sub[:, None], w_sub[None, :]] = res
            v_cur = np.maximum(v_new, np.float32(1e-12))
            v_cur /= np.max(v_cur)

    if v_cur is None:
        return 10**18
    depth = depth_iters[-1][0]
    q_mod = 3**depth
    p_mod = 2 * q_mod
    q3 = q_mod // 3
    p2 = q_mod
    v_int = np.maximum(1, np.rint(vscale * v_cur.astype(np.float64))).astype(np.int64)
    pow2 = np.array([pow(2, i, 3 * q_mod) for i in range(p_mod)], dtype=np.int32)
    x_all = np.arange(q_mod, dtype=np.int32)
    w_slices = [x_all[0::3], x_all[1::3], x_all[2::3]]
    a_even = np.arange(0, p_mod, 2, dtype=np.int32)
    a_odd = np.arange(1, p_mod, 2, dtype=np.int32)
    wi = {(1, 1): b_w * b_w, (2, 2): a_w * a_w, (1, 2): a_w * b_w, (2, 1): a_w * b_w}
    shift_c = {
        f_e: [(((1 << f_e) * c_l) % 3) * q3 for c_l in range(3)] for f_e in (1, 2)
    }

    m_grid = 65536
    s_tab = 10**7 if mode == 'bin' else 10**8
    t_list: list[int] = [0]

    def ensure_t(mx_j: int) -> np.ndarray:
        if mx_j >= len(t_list):
            m_pow = m_grid**h_num
            s_pow = s_tab**h_den
            for j in range(len(t_list), mx_j + 1024):
                if mode == 'bin':
                    root, _ = iroot((s_pow * (j**h_num)) // m_pow, h_den)
                    t_list.append(int(root) + 1)
                else:
                    target = -(-(s_pow * (j**h_num)) // m_pow)
                    root, exact = iroot(target, h_den)
                    t_list.append(int(root) + int(not exact))
        return np.array(t_list, dtype=np.int64)

    t_arr = ensure_t(m_grid + 8192)
    max_sum = 0
    blk = 256
    for a_par, a_full in ((0, a_even), (1, a_odd)):
        for s0 in range(0, p2, blk):
            a_sub = a_full[s0 : s0 + blk]
            for w_mod in (0, 1, 2):
                w_sub = w_slices[w_mod]
                v_sub = v_int[a_sub[:, None], w_sub[None, :]]
                pairs = adm[(a_par, w_mod)]
                acc_t = np.zeros(v_sub.shape, dtype=np.int64)
                for c_l in range(3):
                    w_c = np.zeros(v_sub.shape, dtype=np.int64)
                    for e1, f1 in pairs:
                        ap = (a_sub + (f1 - e1)) % p_mod
                        z_val = (pow2[ap][:, None] - 1 + (1 << f1) * w_sub[None, :]) % (
                            3 * q_mod
                        )
                        y_c = (z_val // 3) + shift_c[f1][c_l]
                        y_c = np.where(y_c >= q_mod, y_c - q_mod, y_c)
                        w_c += wi[(e1, f1)] * v_int[ap[:, None], y_c]
                    if mode == 'bin':
                        num = (10000 * w_c + param - 1) // param
                        den = (b_w * b_w) * v_sub
                    else:
                        num = 10000 * w_c
                        den = (param * b_w * b_w) * v_sub
                    q_cur, r_cur = np.divmod(num, den)
                    for _ in range(4):
                        r16 = r_cur * 16
                        q_add, r_cur = np.divmod(r16, den)
                        q_cur = q_cur * 16 + q_add
                    j_c = q_cur + (r_cur > 0)
                    mx_j = int(j_c.max())
                    if mx_j >= len(t_arr):
                        t_arr = ensure_t(mx_j)
                    acc_t += t_arr[j_c]
                cur_max = int(acc_t.max())
                if cur_max > max_sum:
                    max_sum = cur_max
    return max_sum


def replay_heavy_spread_clause_a(iv: Any, ln2: Any, ln3: Any) -> bool:
    """Replay all four D=14..17 paired shortcut transfer rows in Clause (a)."""

    def fl3(x: Fraction) -> int:
        n = 0
        while x < 1:
            n -= 1
            x *= 3
        while x >= 3:
            n += 1
            x /= 3
        return n

    def fold3(x: Fraction) -> Fraction:
        return x / Fraction(3) ** fl3(x)

    def spread(
        r_val: Fraction, d_bits: int, h_ord: Fraction, h_depth: int
    ) -> tuple[int, int, int]:
        q_mod, s_scale = 1 << d_bits, 10**7

        def cuts(depth: int) -> list[Fraction]:
            return sorted(
                {Fraction(1), Fraction(3)}
                | {
                    fold3(t)
                    for j in range(depth + 1)
                    for t in (
                        Fraction(1, 1 << j),
                        1 / (r_val * (1 << j)),
                        Fraction(2, 3) / (r_val * (1 << j)),
                    )
                }
            )

        c_pts = cuts(h_depth)

        def index(x: Fraction) -> int:
            return bisect_right(c_pts, fold3(x)) - 1

        shapes, successor = [], []
        for left, right in itertools.pairwise(c_pts):
            z = (left + right) / 2
            levels = [
                tuple(
                    range(
                        -fl3(1 / (z * (1 << j))), fl3(3 * r_val * z * (1 << j) / 2) + 1
                    )
                )
                for j in (0, 1)
            ]
            off = levels[0][0]
            shapes.append(
                (
                    tuple(k - off for k in levels[0]),
                    tuple(k - off for k in levels[1]),
                    fl3(r_val * z) - off,
                )
            )
            successor.append(index(2 * z))

        @lru_cache(None)
        def matrix(
            i_lvls: tuple[int, ...], j_lvls: tuple[int, ...], odd_ceil: int
        ) -> Any:
            rows, cols = [], []
            rr = np.arange(q_mod)
            inv3 = (-pow(3, -1, 2 * q_mod)) % (2 * q_mod)

            def options(u: int) -> list[tuple[int, int]]:
                out = [(u, 0)] if u in j_lvls else []
                if u <= odd_ceil and u + 1 in j_lvls:
                    out.append((u + 1, inv3))
                return out

            for i_pos, u in enumerate(i_lvls):
                for j_pos, v in enumerate(i_lvls):
                    t_p = pow(3, v - u, 2 * q_mod)
                    for k, a_v in options(u):
                        for kp, b_v in options(v):
                            x_v = (b_v - t_p * a_v) % 2 + 2 * rr
                            y_v = (
                                pow(3, kp - v, 2 * q_mod)
                                * ((x_v + t_p * a_v - b_v) // 2)
                                % q_mod
                            )
                            rows.append(
                                (
                                    (i_pos * len(i_lvls) + j_pos) * 2 * q_mod + x_v
                                ).astype(np.int32)
                            )
                            cols.append(
                                (
                                    ((k - j_lvls[0]) * len(j_lvls) + kp - j_lvls[0])
                                    * q_mod
                                    + y_v
                                ).astype(np.int32)
                            )
            m_i, n_i = np.concatenate(rows), np.concatenate(cols)
            return coo_matrix(
                (np.ones(len(m_i), dtype=np.int16), (m_i, n_i)),
                shape=(len(i_lvls) ** 2 * 2 * q_mod, len(j_lvls) ** 2 * q_mod),
            ).tocsr()

        def propose(idx: int, v_vec: np.ndarray) -> np.ndarray:
            y_v = (matrix(*shapes[idx]) @ v_vec).reshape(-1, 2, q_mod)
            z_v = np.sum(y_v.astype(float) ** float(h_ord), axis=1).reshape(-1) ** (
                1 / float(h_ord)
            )
            return np.maximum(1, (s_scale * z_v / max(z_v)).astype(np.int32))

        v_map: dict[int, np.ndarray] = {}
        for idx in range(len(shapes)):
            if idx in v_map:
                continue
            chain, seen, t_cur = [], {}, idx
            while t_cur not in v_map and t_cur not in seen:
                seen[t_cur] = len(chain)
                chain.append(t_cur)
                t_cur = successor[t_cur]
            if t_cur in seen:
                cycle = chain[seen[t_cur] :]
                v_tmp = np.ones(len(shapes[t_cur][0]) ** 2 * q_mod, dtype=np.int64)
                for _ in range(3):
                    for j_c in reversed(cycle):
                        v_tmp = propose(j_c, v_tmp)
                        v_map[j_c] = v_tmp
                chain = chain[: seen[t_cur]]
            for j_c in reversed(chain):
                v_map[j_c] = propose(j_c, v_map[successor[j_c]])

        p_s, t_s = 10**5, 1 << 30
        a_h, b_h = h_ord.numerator, h_ord.denominator
        table = np.array([], dtype=np.int64)
        fine = cuts(h_depth + 1)
        total = iv.mpf(0)
        for left, right in itertools.pairwise(fine):
            z = (left + right) / 2
            i_c, j_c = index(z), index(2 * z)
            sums = (
                (matrix(*shapes[i_c]) @ v_map[j_c])
                .astype(np.int64)
                .reshape(-1, 2, q_mod)
            )
            vi = v_map[i_c].reshape(-1, 1, q_mod)
            arg = (p_s * sums + vi - 1) // vi
            limit = int(arg.max()) + 1
            if limit > len(table):
                vals = []
                for k in range(len(table), max(limit, int(1.3 * len(table)))):
                    target = -(-(t_s**b_h * k**a_h) // p_s**a_h)
                    root, exact = iroot(target, b_h)
                    vals.append(int(root) + int(not exact))
                if max(vals) >= (1 << 62):
                    return (-1, -1, -1)
                table = np.concatenate((table, np.array(vals, dtype=np.int64)))
            rate_val = int(table[arg].sum(axis=1).max())
            rl_ratio = right / left
            total += iv.log(iv.mpf(rl_ratio.numerator) / rl_ratio.denominator) * iv.log(
                iv.mpf(rate_val) / t_s
            )
        d_iv = total / ((iv.mpf(h_ord.numerator) / h_ord.denominator + 1) * ln2 * ln3)
        lo_8 = int(mp.floor(mp.mpf(d_iv.a) * 10**8))
        hi_8 = int(mp.floor(mp.mpf(d_iv.b) * 10**8))
        if lo_8 != hi_8:
            return (-1, -1, -1)
        return len(c_pts) - 1, len(fine) - 1, lo_8

    rows = [
        (Fraction(78901, 1000), 15, Fraction(15, 2), 76, (155, 157, 78180071)),
        (Fraction(8871, 1000), 17, Fraction(59, 16), 72, (147, 149, 58632085)),
        (Fraction(67001, 1000), 14, Fraction(59, 8), 72, (147, 149, 77404629)),
        (Fraction(8501, 1000), 16, Fraction(59, 16), 68, (139, 141, 58004379)),
    ]
    return all(spread(r_v, d_b, h_o, h_d) == exp for r_v, d_b, h_o, h_d, exp in rows)


def replay_heavy_spread256_clause_b() -> bool:
    """Replay the Q = 3^9 five-tile binary spread-256 certificate in Clause (b)."""
    r_p = Fraction(256000001, 10**6)
    q_mod = 3**9
    p_s = 1 << 17
    y0 = 1 << 24
    s_s = 1 << 28
    i_lo, i_hi = Fraction(6, 5), Fraction(303, 250)

    def fl2(x: Fraction) -> int:
        k = x.numerator.bit_length() - x.denominator.bit_length()
        return k - int(x < Fraction(2) ** k)

    def fold2(x: Fraction) -> Fraction:
        return x / Fraction(2) ** fl2(x)

    raw_cuts = [Fraction(1), Fraction(4, 3), i_lo, i_hi, fold2(1 / r_p)]
    inv2_tab = [pow(2, -k, 3 * q_mod) for k in range(20)]
    pow2_tab = [pow(2, k, 3 * q_mod) for k in range(5)]
    active2: list[
        tuple[Fraction, Fraction, Fraction, Fraction, list[tuple[int, int, int]]]
    ] = [(i_lo, i_hi, i_lo, i_hi, [])]
    tiles2: list[tuple[Fraction, Fraction, list[tuple[int, int, int]]]] = []
    while active2:
        nxt2 = []
        for olo, ohi, lo, hi, seq in active2:
            pts = [lo] + [c_pt for c_pt in raw_cuts if lo < c_pt < hi] + [hi]
            for c_pt in raw_cuts:
                for mult in (2, 4):
                    pre = c_pt * mult / 3
                    if lo < pre < hi:
                        pts.append(pre)
            pts = sorted(set(pts))
            for a_pt, b_pt in itertools.pairwise(pts):
                na = olo + (ohi - olo) * (a_pt - lo) / (hi - lo)
                nb = olo + (ohi - olo) * (b_pt - lo) / (hi - lo)
                mid = (a_pt + b_pt) / 2
                m0 = fl2(r_p * mid)
                s_base = fl2(3 * mid)
                m1 = fl2(r_p * fold2(3 * mid))
                new_seq = [*seq, (m0, m1, s_base)]
                a_nxt = 3 * a_pt / Fraction(1 << s_base)
                b_nxt = 3 * b_pt / Fraction(1 << s_base)
                if i_lo <= a_nxt and b_nxt <= i_hi:
                    tiles2.append((na, nb, new_seq))
                else:
                    nxt2.append((na, nb, a_nxt, b_nxt, new_seq))
        active2 = nxt2
    tiles2.sort(key=lambda t: t[0])

    @lru_cache(None)
    def build_mat(m0: int, m1: int, s_base: int) -> Any:
        rows, cols = [], []
        xx = np.arange(q_mod, dtype=np.int64)
        p2s = pow2_tab[s_base]
        for a_i in range(m0):
            for b_i in range(m0):
                for e1 in (1, 2):
                    t_lv = a_i + e1 - s_base
                    if not (0 <= t_lv < m1):
                        continue
                    for e2 in (1, 2):
                        u_lv = b_i + e2 - s_base
                        if not (0 <= u_lv < m1):
                            continue
                        diff = (inv2_tab[t_lv] - inv2_tab[u_lv]) % (3 * q_mod)
                        for c_lift in range(3):
                            rhs = (p2s * (xx + c_lift * q_mod) + diff) % (3 * q_mod)
                            mask = (rhs % 3) == 0
                            idx_ok = xx[mask]
                            y_ok = (rhs[mask] // 3).astype(np.int32)
                            rows.append(
                                (
                                    ((a_i * m0 + b_i) * 3 + c_lift) * q_mod + idx_ok
                                ).astype(np.int32)
                            )
                            cols.append(
                                ((t_lv * m1 + u_lv) * q_mod + y_ok).astype(np.int32)
                            )
        m_idx, n_idx = np.concatenate(rows), np.concatenate(cols)
        return coo_matrix(
            (np.ones(len(m_idx), dtype=np.int8), (m_idx, n_idx)),
            shape=(m0 * m0 * 3 * q_mod, m1 * m1 * q_mod),
        ).tocsr()

    h_ord = Fraction(21, 8)
    a_h, b_h = h_ord.numerator, h_ord.denominator
    f_tab = np.empty(2 * p_s + 1, dtype=np.int64)
    p_pow, y_pow = p_s**a_h, y0**b_h
    for j in range(2 * p_s + 1):
        val, _ = iroot((y_pow * (j**a_h)) // p_pow, b_h)
        f_tab[j] = int(val)
    step_z = y0 // p_s

    def step_transfer(v_in: np.ndarray, m0: int, m1: int, s_base: int) -> np.ndarray:
        c_arr = (build_mat(m0, m1, s_base) @ v_in).reshape(m0 * m0, 3, q_mod)
        m_arr = c_arr.max(axis=1)
        nz = m_arr > 0
        out = np.zeros_like(m_arr, dtype=np.int64)
        if not np.any(nz):
            return out.ravel()
        m_nz = m_arr[nz]
        c_nz = c_arr.transpose(0, 2, 1)[nz]
        q_i = (p_s * c_nz + m_nz[:, None] - 1) // m_nz[:, None]
        z_v = np.sum(1 + f_tab[q_i], axis=1)
        z_v = ((z_v + step_z - 1) // step_z) * step_z
        j_idx = np.searchsorted(f_tab, z_v, side='left')
        out[nz] = (m_nz * j_idx + p_s - 1) // p_s
        return out.ravel()

    z_cur = (i_lo + i_hi) / 2
    seed_seq = []
    for _ in range(72):
        m0 = fl2(r_p * z_cur)
        s_base = fl2(3 * z_cur)
        z_nxt = fold2(3 * z_cur)
        seed_seq.append((m0, fl2(r_p * z_nxt), s_base))
        z_cur = z_nxt
    v_w = np.full(seed_seq[-1][1] ** 2 * q_mod, s_s, dtype=np.int64)
    for m0, m1, s_base in reversed(seed_seq):
        v_w = step_transfer(v_w, m0, m1, s_base)
        mx = int(v_w.max())
        v_w = (s_s * v_w + mx - 1) // mx
    w_vec = np.maximum(v_w, 1)

    got_g = []
    for _, _, seq in tiles2:
        v_t = w_vec.copy()
        acc_a = 0
        for m0, m1, s_base in reversed(seq):
            v_t = step_transfer(v_t, m0, m1, s_base)
            a_sh = max(1, int(v_t.max()).bit_length() - 28)
            v_t = (v_t + (1 << a_sh) - 1) >> a_sh
            acc_a += a_sh
        if acc_a != len(seq):
            return False
        got_g.append(int(((v_t * (1 << 20) + w_vec - 1) // w_vec).max()))
    return got_g == [459470, 99037, 99482, 99031, 234482]


def main(argv: list[str] | None = None) -> int:
    """Run the L13712 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13712: coupled ternary/binary cycle counts and all-alphabet spread bounds.'
    )
    parser.add_argument(
        '--all-heavy',
        action='store_true',
        help='Also replay the heavy D=14..17, Q=3^9, and depth-8 spectral certificates.',
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)
    all_heavy = bool(args.all_heavy)

    chk = Checker()
    t0 = time.time()
    mode_str = 'all-heavy' if all_heavy else ('quick' if quick else 'full')
    print(f'L13712 checks [{mode_str}]')

    mp.mp.dps = 150
    iv: Any = mp.iv
    iv.dps = 150
    ln2 = iv.log(2)
    ln3 = iv.log(3)
    theta = ln3 / ln2
    p = theta - 1

    # 1. Clauses (a), (c), (d) exact rational and 150-dps exponent conversions
    a_ww = Fraction(41163051, 10**7)
    mu_ww = Fraction(1, 1) + a_ww
    s_789 = Fraction(781801, 10**6)
    s_887 = Fraction(586321, 10**6)
    s_67 = Fraction(774047, 10**6)
    s_85 = Fraction(580044, 10**6)
    s_bin = Fraction(920849, 2_000_000)

    n_789 = mu_ww * s_789 - 1
    n_887 = mu_ww * s_887 - 1
    n_67 = Fraction(31, 6) * s_67 - 1
    n_85 = Fraction(31, 6) * s_85 - 1
    n_bin_ww = s_bin * a_ww
    d_bin_ww = n_bin_ww / (1 + n_bin_ww + s_bin)
    n_bin_l13505 = s_bin * Fraction(25, 6)
    exp_raw_spread = (iv.mpf(s_bin.numerator) / s_bin.denominator) + (
        (iv.mpf(s_bin.numerator) / s_bin.denominator) + iv.log(iv.mpf(29) / 25) / ln2
    ) / 36

    # Clause (c) charge checks from certified depth-8 Lambda_1, Lambda_2
    h_bin = iv.mpf(11) / 4
    kap_bin = (1 - 1 / h_bin) / 2
    t1_b, t2_b = iv.mpf(29) / 25, iv.mpf(9) / 7
    lam1_b = (iv.mpf(23717) / 10000) * (iv.mpf(9987253) / 10**7) ** (iv.mpf(4) / 11)
    lam2_b = (iv.mpf(26752) / 10000) * (iv.mpf(9993409) / 10**7) ** (iv.mpf(4) / 11)
    c1_b = (iv.log(lam1_b) / 2 - p * iv.log(t1_b)) / ((1 - kap_bin) * ln3)
    c2_b = (iv.log(lam2_b) / 2 - p * iv.log(t2_b)) / ((1 - kap_bin) * ln3)
    s_bin_iv = iv.mpf(s_bin.numerator) / s_bin.denominator

    # Clause (d1) early-stop and failure-branch charge checks
    r_crt = iv.mpf(1470717) / 10**6
    u_crt = iv.log(r_crt) / ln2
    kp_iv, kf_iv = iv.mpf(9) / 28, iv.mpf(5) / 16
    a_raw = [iv.log(iv.mpf(u_v) / 10000) / 2 for u_v in (20181, 23145, 14749, 16227)]
    eta_raw = iv.log(1 / (r_crt * iv.mpf(36) / 53)) / iv.log(
        (iv.mpf(10) / 13) / (iv.mpf(36) / 53)
    )
    a_star = (1 - eta_raw) * a_raw[2] + eta_raw * a_raw[3]
    p_ch = iv.mpf(
        max(
            mp.mpf((a_raw[0] + u_crt * kp_iv * ln3).b),
            mp.mpf((a_raw[1] + u_crt * kp_iv * ln2).b),
        )
    )
    p_ch_iv = a_raw[0] + u_crt * kp_iv * ln3
    p_ch_alt = a_raw[1] + u_crt * kp_iv * ln2
    p_ch_true = p_ch_iv if mp.mpf(p_ch_iv.a) > mp.mpf(p_ch_alt.b) else p_ch_alt
    j_ch_1 = a_star + u_crt * (kf_iv * ln3 - ln2)
    j_ch_2 = a_raw[3] - u_crt * (1 - kf_iv) * ln2
    raw_exp = p_ch_true / ln3

    # Failure branch (h=2, m=k, r0 = (17/10)^3, depth-4 certified rows)
    r0_fail = (iv.mpf(17) / 10) ** 3
    u0_fail = iv.log(r0_fail) / ln2
    a_fail = [
        iv.log(iv.mpf(u_v) / 10**8) / 2
        for u_v in (235018218, 434929641, 106006430, 117216743)
    ]
    k_fail = iv.mpf(1) / 3
    pf_1 = a_fail[0] + u0_fail * k_fail * ln3
    pf_2 = a_fail[1] + u0_fail * k_fail * ln2
    jf_1 = a_fail[2] + u0_fail * (k_fail * ln3 - ln2)
    jf_2 = a_fail[3] - u0_fail * (1 - k_fail) * ln2
    fail_exp = (
        (pf_1 if mp.mpf(pf_1.a) > mp.mpf(pf_2.b) else pf_2)
        + (jf_1 if mp.mpf(jf_1.a) > mp.mpf(jf_2.b) else jf_2)
    ) / ln3

    chk.check(
        'Clause (a) exact all-alphabet exponents: N_78.9 == 2.9999324434851 < 3, N_8.87 == 1.9997971225371 < 2, L13505(b) R=67/8.5',
        n_789 == Fraction(29999324434851, 10**13)
        and n_789 < 3
        and n_887 == Fraction(19997971225371, 10**13)
        and n_887 < 2
        and n_67 < 3
        and n_85 < 2,
    )
    chk.check(
        'Clause (c)-(d) binary charges, H^1.89524771751495, D_bin, raw CRT P/L = 0.4984465042714 < 0.498447, failure < 0.49752, 3^(k/36) < 12/25',
        mp.mpf(t2_b.a) >= mp.mpf((t1_b * (iv.mpf(2) ** (s_bin_iv * kap_bin))).b)
        and check_truncated(c1_b, '0.460249230021')
        and check_truncated(c2_b, '0.460424423944')
        and mp.mpf(c1_b.b) < mp.mpf(s_bin_iv.a)
        and mp.mpf(c2_b.b) < mp.mpf(s_bin_iv.a)
        and n_bin_ww == Fraction(189524771751495, 10**14)
        and n_bin_ww < Fraction(19, 10)
        and d_bin_ww == Fraction(37904954350299, 67113444350299)
        and check_truncated(
            iv.mpf(d_bin_ww.numerator) / iv.mpf(d_bin_ww.denominator),
            '0.564789286516',
        )
        and n_bin_l13505 == Fraction(920849, 480000)
        and mp.mpf(eta_raw.a) > 0
        and mp.mpf(eta_raw.b) < 1
        and mp.mpf((iv.mpf(17) / 15).a) >= mp.mpf((r_crt**kp_iv).b)
        and mp.mpf((iv.mpf(10) / 13).a) >= mp.mpf((r_crt ** (kf_iv - 1)).b)
        and mp.mpf(j_ch_1.b) < 0
        and mp.mpf(j_ch_2.b) < 0
        and mp.mpf(p_ch.b) / mp.mpf(ln3.a) < mp.mpf('0.498447')
        and check_truncated(raw_exp, '0.4984465042714')
        and check_truncated(fail_exp, '0.49751693')
        and mp.mpf(fail_exp.b) < mp.mpf('0.49752')
        and check_truncated(exp_raw_spread, '0.479161980704')
        and mp.mpf(exp_raw_spread.b) < mp.mpf(12) / 25,
    )

    # 2. Clause (b): exact 5-tile Kac return-time identity on [6/5, 303/250)
    r_p = Fraction(256000001, 10**6)
    i_lo_f, i_hi_f = Fraction(6, 5), Fraction(303, 250)

    def fl2(x: Fraction) -> int:
        k = x.numerator.bit_length() - x.denominator.bit_length()
        return k - 1 if x < Fraction(2) ** k else k

    def fold2(x: Fraction) -> Fraction:
        k = fl2(x)
        return x / (1 << k) if k >= 0 else x * (1 << (-k))

    raw_cuts = [Fraction(1), Fraction(4, 3), i_lo_f, i_hi_f, fold2(1 / r_p)]
    active: list[tuple[Fraction, Fraction, Fraction, Fraction, int]] = [
        (i_lo_f, i_hi_f, i_lo_f, i_hi_f, 0)
    ]
    tiles: list[tuple[Fraction, Fraction, int]] = []
    while active:
        nxt: list[tuple[Fraction, Fraction, Fraction, Fraction, int]] = []
        for olo, ohi, lo_c, hi_c, depth in active:
            pts = [lo_c] + [c_pt for c_pt in raw_cuts if lo_c < c_pt < hi_c] + [hi_c]
            for c_pt in raw_cuts:
                for mult in (2, 4):
                    pre = c_pt * mult / 3
                    if lo_c < pre < hi_c:
                        pts.append(pre)
            pts = sorted(set(pts))
            for a_pt, b_pt in itertools.pairwise(pts):
                na = olo + (ohi - olo) * (a_pt - lo_c) / (hi_c - lo_c)
                nb = olo + (ohi - olo) * (b_pt - lo_c) / (hi_c - lo_c)
                s_base = fl2(3 * (a_pt + b_pt) / 2)
                a_nxt = 3 * a_pt / (1 << s_base)
                b_nxt = 3 * b_pt / (1 << s_base)
                if i_lo_f <= a_nxt and b_nxt <= i_hi_f:
                    tiles.append((na, nb, depth + 1))
                else:
                    nxt.append((na, nb, a_nxt, b_nxt, depth + 1))
        active = nxt
    tiles.sort(key=lambda t_item: t_item[0])

    tile_lens = (53, 147, 147, 147, 94)
    tile_g = (459470, 99037, 99482, 99031, 234482)
    kac_sum = iv.mpf(0)
    d_star_256 = iv.mpf(0)
    h_256 = iv.mpf(21) / 8
    lens_match = tuple(t_item[2] for t_item in tiles) == tile_lens
    if lens_match:
        for idx, (a_f, b_f, n_len) in enumerate(tiles):
            a_iv = iv.mpf(a_f.numerator) / iv.mpf(a_f.denominator)
            b_iv = iv.mpf(b_f.numerator) / iv.mpf(b_f.denominator)
            mu_tile = iv.log(b_iv / a_iv) / ln2
            kac_sum += n_len * mu_tile
            d_star_256 += (
                mu_tile
                * (n_len * ln2 + iv.log(iv.mpf(tile_g[idx]) / (1 << 20)))
                / ((1 + 1 / h_256) * ln3)
            )
    chk.check(
        'Clause (b) 5-tile Kac identity sum n_j log_2(b_j/a_j) == 1 and spread-256 d_* < 0.446498',
        lens_match
        and abs(mp.mpf(kac_sum.a) - 1) < mp.mpf('1e-100')
        and abs(mp.mpf(kac_sum.b) - 1) < mp.mpf('1e-100')
        and check_truncated(d_star_256, '0.44649731')
        and mp.mpf(d_star_256.b) < mp.mpf('0.446498'),
    )

    # 3. Paired two-path dyadic and ternary recurrences on exact rational periodic orbits
    dyad_ok = True
    for r_u, r_v, u_lvl, v_lvl in (
        (Fraction(1, 1), Fraction(23, 5), 0, 1),
        (Fraction(319, 13), Fraction(5, -1), 1, 2),
    ):
        i_bit = 1 if (r_u.numerator % 2 != 0) else 0
        j_bit = 1 if (r_v.numerator % 2 != 0) else 0
        r_u_next = (3 * r_u + 1) / 2 if i_bit else r_u / 2
        r_v_next = (3 * r_v + 1) / 2 if j_bit else r_v / 2
        x_cur = r_v - (Fraction(3) ** (v_lvl - u_lvl)) * r_u
        a_i = Fraction(-1, 3) if i_bit else Fraction(0, 1)
        a_j = Fraction(-1, 3) if j_bit else Fraction(0, 1)
        x_next_formula = (
            (Fraction(3) ** j_bit)
            * (x_cur + (Fraction(3) ** (v_lvl - u_lvl)) * a_i - a_j)
            / 2
        )
        x_next_direct = (
            r_v_next - (Fraction(3) ** ((v_lvl + j_bit) - (u_lvl + i_bit))) * r_u_next
        )
        if x_next_formula != x_next_direct:
            dyad_ok = False

    tern_ok = True
    q3_test = 3**4
    mod_hi = 3 * q3_test
    for num_a, den_c, k_per in ((1, 1, 1), (5, -1, 2), (23, 5, 3), (319, 13, 5)):
        xs, es = [], []
        x_v = num_a
        for _ in range(k_per):
            xs.append(x_v)
            y_v = 3 * x_v + den_c
            v_2 = (y_v & -y_v).bit_length() - 1
            es.append(v_2)
            x_v = y_v >> v_2
        if x_v != num_a:
            tern_ok = False
            continue
        inv_c = pow(den_c, -1, mod_hi)
        for p_idx in range(k_per):
            for q_idx in range(k_per):
                a_lvl = b_lvl = 0
                for step in range(k_per):
                    e_p = es[(p_idx - step - 1) % k_per]
                    e_q = es[(q_idx - step - 1) % k_per]
                    s_base = min(a_lvl + e_p, b_lvl + e_q)
                    t_lvl = a_lvl + e_p - s_base
                    u_lvl = b_lvl + e_q - s_base
                    r_p = (xs[(p_idx - step) % k_per] * inv_c) % mod_hi
                    r_q = (xs[(q_idx - step) % k_per] * inv_c) % mod_hi
                    x_cur = (
                        pow(2, -b_lvl, mod_hi) * r_q - pow(2, -a_lvl, mod_hi) * r_p
                    ) % mod_hi
                    rhs = (
                        pow(2, s_base, mod_hi) * x_cur
                        + pow(2, -t_lvl, mod_hi)
                        - pow(2, -u_lvl, mod_hi)
                    ) % mod_hi
                    if rhs % 3 != 0:
                        tern_ok = False
                    r_p_n = (xs[(p_idx - step - 1) % k_per] * inv_c) % mod_hi
                    r_q_n = (xs[(q_idx - step - 1) % k_per] * inv_c) % mod_hi
                    x_nxt = (
                        pow(2, -u_lvl, q3_test) * r_q_n
                        - pow(2, -t_lvl, q3_test) * r_p_n
                    ) % q3_test
                    if (rhs // 3) % q3_test != x_nxt:
                        tern_ok = False
                    a_lvl, b_lvl = t_lvl, u_lvl

    chk.check(
        'Clauses (a)-(b) exact dyadic and ternary paired two-path recurrences on periodic orbits',
        dyad_ok and tern_ok,
    )

    # 4. Clause (f): all four zero-import structural obstructions
    h2_p = -(p * iv.log(p) + (1 - p) * iv.log(1 - p)) / ln2
    d_bin = h2_p / theta
    phi_iv = (1 + iv.sqrt(5)) / 2
    young_bin = [d_bin * (m - 1) / (m - d_bin) for m in (2, 3, 4, 5)]
    young_raw = [
        (ln2 / ln3) * (m - 1) / (m - iv.log(phi_iv) / ln2) for m in (2, 3, 4, 5)
    ]
    f1_ok = (
        check_truncated(young_bin[0], '0.446889479201')
        and check_truncated(young_bin[1], '0.518600299659')
        and check_truncated(young_bin[2], '0.547907230384')
        and check_truncated(young_bin[3], '0.563838949914')
        and check_truncated(young_raw[0], '0.483190385843')
        and check_truncated(young_raw[1], '0.547264483035')
        and check_truncated(young_raw[2], '0.572573434371')
        and check_truncated(young_raw[3], '0.586126522591')
    )

    f_vec = (4, 1, 1)
    g_vec = (0, 3, 3)
    self_f = tuple(
        sum(f_vec[t] * f_vec[(t + d) % 3] for t in range(3)) for d in range(3)
    )
    self_g = tuple(
        sum(g_vec[t] * g_vec[(t + d) % 3] for t in range(3)) for d in range(3)
    )
    cross_fg = tuple(
        sum(f_vec[t] * g_vec[(t + d) % 3] for t in range(3)) for d in range(3)
    )
    lhs_f2 = 6 * iv.sqrt(6) + 30 * iv.sqrt(15)
    rhs_f2 = 18 * iv.sqrt(18) + 54
    f2_ok = (
        self_f == (18, 9, 9)
        and self_g == (18, 9, 9)
        and cross_fg == (6, 15, 15)
        and mp.mpf(lhs_f2.a) > mp.mpf(rhs_f2.b)
    )

    # (f3) Binary two-tilt floor at s0 = 901191/2000000
    s0 = iv.mpf(901191) / 2_000_000
    a_t = iv.mpf(539) / 1000
    v_t = s0 / (1 - (p - a_t) * s0 * ln2 / ln3)
    b_t = (p - v_t * a_t) / (1 - v_t)
    brace = s0 * ln3 - v_t * ln3 + (1 - v_t) * (b_t - p) * s0 * ln2
    h_nat_a = -(a_t * iv.log(a_t) + (1 - a_t) * iv.log(1 - a_t))
    h_nat_b = -(b_t * iv.log(b_t) + (1 - b_t) * iv.log(1 - b_t))
    f3_excess = (v_t * h_nat_a + (1 - v_t) * h_nat_b / 2) / ln3 - s0
    f3_scaled = f3_excess * 10**8
    f3_ok = (
        abs(mp.mpf(brace.a)) < mp.mpf('1e-40')
        and abs(mp.mpf(brace.b)) < mp.mpf('1e-40')
        and mp.mpf(f3_excess.a) > mp.mpf('131e-10')
        and mp.mpf(f3_excess.b) < mp.mpf('132e-10')
        and check_truncated(f3_scaled, '1.31406457456795')
    )

    # (f4) Cap-3 homogeneous floor > 4/mu = 0.781814204160733...
    r_cap3 = (-(1 - p) + iv.sqrt((1 - p) ** 2 + 4 * p * (2 - p))) / (2 * (2 - p))
    d3 = (iv.log(1 + r_cap3 + r_cap3 * r_cap3) - p * iv.log(r_cap3)) / ln3
    cap3_floor = d3 / (2 - d3)
    four_over_mu = iv.mpf(4 * mu_ww.denominator) / iv.mpf(mu_ww.numerator)
    f4_ok = (
        check_truncated(cap3_floor, '0.783005081433')
        and check_truncated(four_over_mu, '0.781814204160733')
        and mp.mpf(cap3_floor.a) > mp.mpf(four_over_mu.b)
    )

    chk.check(
        'Clause (f) all 4 obstructions: (f1) Young, (f2) Z/3->Z/9, (f3) two-tilt excess 1.31406457456795e-8, (f4) cap-3 > 4/mu',
        f1_ok and f2_ok and f3_ok and f4_ok,
    )

    # 5. Live exact integer Collatz-Wielandt check of all 4 depth-4 (d1) failure rows
    r17 = Fraction(17, 10)
    fail_cw_ok = all(
        verify_finite_cap_cw(2, t_v, Fraction(2), [(4, 66)], 10**9, u_v, 10**8, False)
        for t_v, u_v in (
            (Fraction(1), 235018218),
            (r17, 434929641),
            (r17 ** (-3), 106006430),
            (r17 ** (-2), 117216743),
        )
    )
    chk.check(
        'Clause (d1) live depth-4 Collatz-Wielandt certification of all 4 raw CRT failure-branch rows',
        fail_cw_ok,
    )

    if not quick:
        # 6. Live exact integer depth-6 certification of Clause (e) (caps 3, 4, 5, inf)
        cap_e_ok = True
        cap_rows = [
            (
                3,
                Fraction(81971, 10**5),
                Fraction(15, 4),
                Fraction(24, 49),
                Fraction(29, 48),
                [(3, 35), (4, 28), (5, 24), (6, 40)],
                10**9,
                (135352599, 173523575),
                10**8,
                False,
            ),
            (
                4,
                Fraction(90635, 10**5),
                Fraction(3),
                Fraction(391, 1000),
                Fraction(483, 1000),
                [(5, 36), (6, 26)],
                10**6,
                (1256319, 1610002),
                10**6,
                True,
            ),
            (
                5,
                Fraction(93091, 10**5),
                Fraction(2),
                Fraction(73, 200),
                Fraction(43, 100),
                [(5, 36), (6, 26)],
                10**6,
                (1424675, 1727510),
                10**6,
                True,
            ),
        ]
        for cap_e, s_c, h_c, r1, r2, sched, sc, (u1, u2), den_p, rnd in cap_rows:
            s_iv = iv.mpf(s_c.numerator) / s_c.denominator
            kap_iv = (1 - iv.mpf(h_c.denominator) / h_c.numerator) / 2
            r1_iv = iv.mpf(r1.numerator) / r1.denominator
            r2_iv = iv.mpf(r2.numerator) / r2.denominator
            if not (
                mp.mpf((r1_iv * (iv.mpf(2) ** s_iv)).b) <= 1
                and mp.mpf(r2_iv.a)
                >= mp.mpf((r1_iv * (iv.mpf(2) ** (s_iv * kap_iv))).b)
            ):
                cap_e_ok = False
            for r_v, u_v in ((r1, u1), (r2, u2)):
                if not verify_finite_cap_cw(
                    cap_e, r_v, h_c, sched, sc, u_v, den_p, rnd
                ):
                    cap_e_ok = False
                r_v_iv = iv.mpf(r_v.numerator) / r_v.denominator
                lhs_p = (iv.log(iv.mpf(u_v) / den_p) / 2 - p * iv.log(r_v_iv)) / (
                    (1 - kap_iv) * ln3
                )
                if not (mp.mpf(lhs_p.b) < mp.mpf(s_iv.a)):
                    cap_e_ok = False
            if cap_e >= 4:
                for t_b in (r1_iv, iv.sqrt(2) * r2_iv):
                    z_e = sum(t_b**j for j in range(cap_e))
                    fp_val = (
                        -s_iv * (1 - kap_iv) * ln3
                        - (iv.mpf(99) / 200) * ln3
                        + iv.log(z_e)
                        - p * iv.log(t_b)
                    )
                    if not (mp.mpf(fp_val.b) < 0):
                        cap_e_ok = False

        s_inf_iv = iv.mpf(941647) / 10**6
        kap_inf_iv = iv.mpf(1) / 4
        r1_i, r2_i = Fraction(7, 20), Fraction(4121, 10000)
        r1_i_iv = iv.mpf(r1_i.numerator) / r1_i.denominator
        r2_i_iv = iv.mpf(r2_i.numerator) / r2_i.denominator
        if not (
            mp.mpf((r1_i_iv * (iv.mpf(2) ** s_inf_iv)).b) <= 1
            and mp.mpf(r2_i_iv.a)
            >= mp.mpf((r1_i_iv * (iv.mpf(2) ** (s_inf_iv * kap_inf_iv))).b)
        ):
            cap_e_ok = False
        for r_v, u_v in ((r1_i, 58315259), (r2_i, 57824000)):
            if not verify_inf_geom_cw(r_v, u_v):
                cap_e_ok = False
            r_v_iv = iv.mpf(r_v.numerator) / r_v.denominator
            lhs_p = (
                iv.log(iv.mpf(u_v) / 10**8) / 2
                - iv.log(1 - r_v_iv)
                - p * iv.log(r_v_iv)
            ) / ((1 - kap_inf_iv) * ln3)
            if not (mp.mpf(lhs_p.b) < mp.mpf(s_inf_iv.a)):
                cap_e_ok = False
        for t_b in (r1_i_iv, iv.sqrt(2) * r2_i_iv):
            fp_val = (
                -s_inf_iv * (1 - kap_inf_iv) * ln3
                - (iv.mpf(99) / 200) * ln3
                - iv.log(1 - t_b)
                - p * iv.log(t_b)
            )
            if not (mp.mpf(fp_val.b) < 0):
                cap_e_ok = False

        chk.check(
            'Clause (e) live depth-6 exact integer Collatz-Wielandt certification of all 8 rows (caps 3, 4, 5, inf) + freezing',
            cap_e_ok,
        )

        # 7. Live exact integer depth-6 certification of both Clause (d1) high-tilt rows
        d6_raw_ok = (
            run_binary_spectral_fast(
                Fraction(17, 15),
                Fraction(14, 5),
                [(3, 36), (4, 100), (5, 30), (6, 90)],
                1 << 30,
                'raw',
                23145,
            )
            <= 10**8
            and run_binary_spectral_fast(
                Fraction(10, 13),
                Fraction(8, 3),
                [(3, 36), (4, 100), (5, 30), (6, 90)],
                1 << 30,
                'raw',
                16227,
            )
            <= 10**8
        )
        chk.check(
            'Clause (d1) live depth-6 exact integer certification of both raw CRT high-tilt rows (23145, 16227)',
            d6_raw_ok,
        )

    if all_heavy:
        # 8. Heavy full replay: Clauses (a) D=14..17, (b) Q=3^9, and depth-8 rows in (c)/(d1)
        chk.check(
            'Clause (a) full replay of all 4 D=14..17 paired shortcut transfer rows',
            replay_heavy_spread_clause_a(iv, ln2, ln3),
        )
        chk.check(
            'Clause (b) full replay of Q=3^9 five-tile binary spread-256 certificate',
            replay_heavy_spread256_clause_b(),
        )
        d8_bin_ok = (
            run_binary_spectral_fast(
                Fraction(29, 25),
                Fraction(11, 4),
                [(5, 55), (6, 40), (7, 45), (8, 36)],
                10**9,
                'bin',
                23717,
            )
            <= 9987253
            and run_binary_spectral_fast(
                Fraction(9, 7),
                Fraction(11, 4),
                [(5, 55), (6, 40), (7, 45), (8, 36)],
                10**9,
                'bin',
                26752,
            )
            <= 9993409
            and run_binary_spectral_fast(
                Fraction(1),
                Fraction(14, 5),
                [(3, 36), (4, 28), (5, 30), (6, 36), (7, 52), (8, 55)],
                1 << 21,
                'raw',
                20181,
            )
            <= 10**8
            and run_binary_spectral_fast(
                Fraction(36, 53),
                Fraction(8, 3),
                [(3, 36), (4, 28), (5, 30), (6, 36), (7, 52), (8, 55)],
                1 << 30,
                'raw',
                14749,
            )
            <= 10**8
        )
        chk.check(
            'Clauses (c)-(d1) full replay of all 4 depth-8 binary/raw CRT spectral rows',
            d8_bin_ok,
        )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
