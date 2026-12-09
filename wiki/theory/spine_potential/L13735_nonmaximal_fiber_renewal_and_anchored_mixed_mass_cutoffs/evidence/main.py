"""Zero-assert exact Fraction and 80-dps outward mpmath.iv verifier for L13735.

Modes:
  default    : Fast live verification of Clauses (a)-(g), including all 140 exact
               Fraction LP duals (assets/lp_duals.json), 53 depth-2 and 144 depth-5
               binary rows, 6-phase 3.89 elimination, mod-81/243/729 fiber Perron +
               5-row induction, non-maximal p = 2, 3, 4 moments, 4 visit cutoffs,
               224-row 0.252 wall, L13537 S_1.71 intercepts, high-side sparse dual,
               12 critical sparse cutoffs, K = 6 ranked renewal, and q = 7 transfer.
  --full     : Adds heavy Python grid replays (Clause (d) moving-cut N = 2048 and
               real-order m = 8192 wall; Clause (e) prefix renewal at 0.737 and
               K = 3.50/3.52; Clause (f) all 6 critical shell cutoffs at N = 131072
               and 331-int interior wall).
  --replay-c : Compiles and executes assets/certs.c (-O3 -pthread -Wall -Wextra -Werror)
               to live-certify every C spectral and Perron witness from scratch.
"""

from __future__ import annotations

import hashlib
import json
import math
import shutil
import subprocess
import tempfile
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]
import numpy as np

from tools import Checker, evidence_parser

_mp.mp.dps = 80
_mp.iv.dps = 80
iv: Any = _mp.iv

HERE = Path(__file__).resolve().parent
ASSETS_DIR = HERE / 'assets'
LP_DUALS_PATH = ASSETS_DIR / 'lp_duals.json'
CERTS_C_PATH = ASSETS_DIR / 'certs.c'
RATES_171_PATH = (
    HERE.parents[1]
    / 'L13537_guarded_count_horizon_171'
    / 'evidence'
    / 'assets'
    / 'rates_171_100.txt'
)


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f'L13735 verification failed: {msg}')


def _ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def _ceil_frac(x: F) -> int:
    return -((-x.numerator) // x.denominator)


def _floor_frac(x: F) -> int:
    return x.numerator // x.denominator


def _iv_lo(x: Any) -> Any:
    return _mp.mpf(x.a)


def _iv_hi(x: Any) -> Any:
    return _mp.mpf(x.b)


def _ln_iv(x: F, terms: int = 45) -> tuple[F, F]:
    _require(x > 0, 'ln_iv domain')
    v = (x - 1) / (x + 1)
    v2 = v * v
    p = v
    s = F(0)
    for j in range(terms):
        s += p / (2 * j + 1)
        p *= v2
    lo = 2 * s
    rem = 2 * p / ((2 * terms + 1) * (1 - v2))
    return lo, lo + rem


_LN2_CACHE: dict[int, tuple[F, F]] = {
    18: _ln_iv(F(2), 18),
    45: _ln_iv(F(2), 45),
    64: _ln_iv(F(2), 64),
}


@lru_cache(None)
def _log2_iv(x: F, terms: int = 45) -> tuple[F, F]:
    if x == 1:
        return F(0), F(0)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    m = x / (F(2) ** k)
    if m < 1:
        m *= 2
        k -= 1
    elif m >= 2:
        m /= 2
        k += 1
    if m == 1:
        return F(k), F(k)
    l2_lo, l2_hi = _LN2_CACHE.get(terms) or _ln_iv(F(2), terms)
    lo, hi = _ln_iv(m, terms)
    return k + lo / l2_hi, k + hi / l2_lo


def _h2_iv(x: F, terms: int = 45) -> tuple[F, F]:
    if x == 0 or x == 1:
        return F(0), F(0)
    l1_lo, l1_hi = _log2_iv(x, terms)
    l2_lo, l2_hi = _log2_iv(1 - x, terms)
    return -x * l1_hi - (1 - x) * l2_hi, -x * l1_lo - (1 - x) * l2_lo


def _lg_iv_mp(x: F) -> Any:
    n, d = x.numerator, x.denominator
    if n > 0 and (n & (n - 1)) == 0 and (d & (d - 1)) == 0:
        return iv.mpf(n.bit_length() - d.bit_length())
    v = iv.mpf(n) / iv.mpf(d)
    return iv.log(v) / iv.log(2)


def _h2_iv_mp(x: F) -> Any:
    if x == 0 or x == 1:
        return iv.mpf(0)
    if x == F(1, 2):
        return iv.mpf(1)
    v = iv.mpf(x.numerator) / iv.mpf(x.denominator)
    return -(v * iv.log(v) + (1 - v) * iv.log(1 - v)) / iv.log(2)


def _lg_lo_mp(x: F, scale: int) -> int:
    val = _lg_iv_mp(x)
    a = int(_mp.floor(_iv_lo(val * scale)))
    b = int(_mp.floor(_iv_hi(val * scale)))
    _require(a == b, f'ambiguous floor lg({x})*{scale}')
    return a


def _lg_hi_mp(x: F, scale: int) -> int:
    val = _lg_iv_mp(x)
    a = int(_mp.ceil(_iv_lo(val * scale)))
    b = int(_mp.ceil(_iv_hi(val * scale)))
    _require(a == b, f'ambiguous ceil lg({x})*{scale}')
    return a


def _iroot_floor(val: int, k: int) -> int:
    if val <= 0:
        return 0
    if k == 1:
        return val
    bl = val.bit_length()
    hi = 1 << ((bl + k - 1) // k)
    lo = 0
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**k <= val:
            lo = mid
        else:
            hi = mid - 1
    return lo


ALPHA_IV = iv.log(3) / iv.log(2)
P0_IV = 1 / ALPHA_IV
ZSTAR_IV = P0_IV / (1 - P0_IV)
TSTAR_IV = iv.log(ZSTAR_IV) / iv.log(2)
DSTAR_IV = iv.log((1 + ZSTAR_IV) / 2) / iv.log(2)
H_P0_IV = -(P0_IV * iv.log(P0_IV) + (1 - P0_IV) * iv.log(1 - P0_IV)) / iv.log(2)
DELTA_NU1 = 2 * (1 - H_P0_IV) + iv.mpf(5761472256199) / 6250000000000 - 1
DELTA_NU2 = 2 * (1 - H_P0_IV) + iv.mpf(91963) / 100000 - 1
DELTA_NU3 = 2 * (1 - H_P0_IV) + iv.mpf(91878885) / 100000000 - 1


def _verify_dual_exact(
    a_rows: list[list[F]],
    b_rhs: list[F],
    c_obj: list[F],
    group_slices: list[tuple[int, int, F]],
    indiv_ubs: list[tuple[int, F]],
    y_dual: list[F],
) -> F:
    m = len(a_rows)
    n = len(c_obj)
    _require(len(y_dual) == m and all(v >= 0 for v in y_dual), 'dual nonnegativity')
    ya = [F(0)] * n
    bound = F(0)
    for i in range(m):
        yi = y_dual[i]
        if yi == 0:
            continue
        bound += yi * b_rhs[i]
        row = a_rows[i]
        for j in range(n):
            if row[j]:
                ya[j] += yi * row[j]
    for lo, hi, cap in group_slices:
        mx = F(0)
        for j in range(lo, hi):
            r = c_obj[j] - ya[j]
            if r > mx:
                mx = r
        bound += cap * mx
    for j, ub in indiv_ubs:
        r = c_obj[j] - ya[j]
        if r > 0:
            bound += ub * r
    return bound


def _gen_144_depth5() -> list[tuple[int, int, int, int]]:
    ks = [4, 8, 12, 16, 24, 32, 48, 64]
    is_list = [*range(14, 28), 30, 33, 36, 40]
    inv3_64 = pow(3, -1, 64)
    d5_e = [((pow(3, r, 64) - 1) // 2) % 32 for r in range(16)]
    d5_o = [((1 - pow(3, r - 1, 64)) // 2) % 32 for r in range(16)]
    d5_o[0] = ((1 - inv3_64) // 2) % 32
    out: list[tuple[int, int, int, int]] = []
    recs: list[str] = []
    for k in ks:
        t_tbl = [_iroot_floor((1024**k) * (1024**k + i**k), k) for i in range(1025)]
        s1e8k = 10 ** (8 * k)
        for iv_idx in is_list:
            g = math.gcd(iv_idx, 20)
            u, v = iv_idx // g, 20 // g
            u2, v2, uv = u * u, v * v, u * v
            vec = [10**8] * 512
            for _ in range(100):
                y_vec = [0] * 512
                for r in range(16):
                    rp1 = (r + 1) & 15
                    rm1 = (r - 1) & 15
                    er, or_v = d5_e[r], d5_o[r]
                    for j in range(32):
                        h0 = j >> 1
                        h1 = h0 + 16
                        if (j & 1) == 0:
                            x0 = (
                                v2 * vec[r * 32 + h0]
                                + u2 * vec[r * 32 + ((3 * h0 - er) & 31)]
                            )
                            x1 = (
                                v2 * vec[r * 32 + h1]
                                + u2 * vec[r * 32 + ((3 * h1 - er) & 31)]
                            )
                        else:
                            x0 = uv * (
                                vec[rp1 * 32 + ((3 * h0 + 2) & 31)]
                                + vec[rm1 * 32 + ((h0 + or_v) & 31)]
                            )
                            x1 = uv * (
                                vec[rp1 * 32 + ((3 * h1 + 2) & 31)]
                                + vec[rm1 * 32 + ((h1 + or_v) & 31)]
                            )
                        mx_x = x0 if x0 >= x1 else x1
                        mn_x = x1 if x0 >= x1 else x0
                        f_idx = (65536 * mn_x) // mx_x
                        n_idx = min(1023, f_idx // 64)
                        rp = f_idx - 64 * n_idx
                        y_vec[r * 32 + j] = (
                            mx_x
                            * (((64 - rp) * t_tbl[n_idx] + rp * t_tbl[n_idx + 1]) // 64)
                        ) >> 20
                mx_y = max(y_vec)
                den = max(1, mx_y // 100)
                vec = [max(1, (10**6 * y_val) // den) for y_val in y_vec]
            p_need = 0
            for r in range(16):
                rp1 = (r + 1) & 15
                rm1 = (r - 1) & 15
                er, or_v = d5_e[r], d5_o[r]
                for j in range(32):
                    h0 = j >> 1
                    h1 = h0 + 16
                    if (j & 1) == 0:
                        x0 = (
                            v2 * vec[r * 32 + h0]
                            + u2 * vec[r * 32 + ((3 * h0 - er) & 31)]
                        )
                        x1 = (
                            v2 * vec[r * 32 + h1]
                            + u2 * vec[r * 32 + ((3 * h1 - er) & 31)]
                        )
                    else:
                        x0 = uv * (
                            vec[rp1 * 32 + ((3 * h0 + 2) & 31)]
                            + vec[rm1 * 32 + ((h0 + or_v) & 31)]
                        )
                        x1 = uv * (
                            vec[rp1 * 32 + ((3 * h1 + 2) & 31)]
                            + vec[rm1 * 32 + ((h1 + or_v) & 31)]
                        )
                    vrj = vec[r * 32 + j]
                    rhs = s1e8k * (x0**k + x1**k)
                    if (p_need * vrj) ** k >= rhs:
                        continue
                    rt = _iroot_floor(rhs, k)
                    if rt**k < rhs:
                        rt += 1
                    pn = _ceil_div(rt, vrj)
                    if pn > p_need:
                        p_need = pn
            out.append((k, u, v, p_need))
            recs.append(f'{k},{iv_idx},{p_need}')
    _require(
        hashlib.sha256('|'.join(recs).encode()).hexdigest()
        == '135960357aa22504f5699ef2a78e86830553efd055f839581a188bd7fda45df6',
        '144 depth-5 binary rows SHA-256 mismatch',
    )
    return out


def _check_clause_a(c: Checker, duals: dict[str, Any]) -> None:
    rows: dict[int, int] = {}
    csv_lines: list[str] = []
    for i in range(16, 69):
        vec = [10**8] * 8
        for _ in range(72):
            y_vec = [0] * 8
            for r in range(2):
                for j in range(4):
                    xs = []
                    for ell in range(2):
                        h = (j // 2 + 2 * ell) % 4
                        if j % 2 == 0:
                            x = (
                                1024 * vec[r * 4 + h]
                                + i * i * vec[r * 4 + ((3 * h - r) % 4)]
                            )
                        else:
                            x = (
                                32
                                * i
                                * (
                                    vec[(1 - r) * 4 + ((3 * h + 2) % 4)]
                                    + vec[(1 - r) * 4 + ((h - (1 - r)) % 4)]
                                )
                            )
                        xs.append(x)
                    y_vec[r * 4 + j] = _iroot_floor(xs[0] ** 32 + xs[1] ** 32, 32)
            mx = max(y_vec)
            vec = [max(1, (10**8 * y_val) // mx) for y_val in y_vec]
        p_need = 0
        for r in range(2):
            for j in range(4):
                xs = []
                for ell in range(2):
                    h = (j // 2 + 2 * ell) % 4
                    if j % 2 == 0:
                        x = (
                            1024 * vec[r * 4 + h]
                            + i * i * vec[r * 4 + ((3 * h - r) % 4)]
                        )
                    else:
                        x = (
                            32
                            * i
                            * (
                                vec[(1 - r) * 4 + ((3 * h + 2) % 4)]
                                + vec[(1 - r) * 4 + ((h - (1 - r)) % 4)]
                            )
                        )
                    xs.append(x)
                rhs = (10**256) * (xs[0] ** 32 + xs[1] ** 32)
                rt = _iroot_floor(rhs, 32)
                if rt**32 < rhs:
                    rt += 1
                ph = _ceil_div(rt, 1024 * vec[r * 4 + j])
                if ph > p_need:
                    p_need = ph
        rows[i] = p_need
        csv_lines.append(f'{i},{p_need},' + ','.join(str(v) for v in vec))
    d2_sha = hashlib.sha256(('\n'.join(csv_lines) + '\n').encode()).hexdigest()
    _require(
        d2_sha == '7a7f897bde553446815f44fb882009a4488a753a3166d738eb851efa2e75b85b',
        'depth-2 SHA',
    )

    q_sc = 10**9
    a_num = 1584962500
    t_plus = F(_lg_hi_mp(F(17, 16), q_sc), q_sc)
    d_minus = F(_lg_lo_mp(F(33, 32), q_sc), q_sc)

    def build_atoms(n_grid: int) -> list[tuple[int, int, int, int, int, int, int]]:
        cent = [(0, 0)]
        for i in range(16, 69):
            l_up = _lg_hi_mp(F(rows[i], 10**8), q_sc)
            cent.append((515625000 - (l_up + 1) // 2, _lg_lo_mp(F(i, 32), q_sc)))

        def tang(jr: range) -> list[tuple[int, int]]:
            return [(0, 0)] + [
                (
                    q_sc + _lg_lo_mp(F(100 - j, 100), q_sc),
                    _lg_lo_mp(F(j, 100 - j), q_sc),
                )
                for j in jr
            ]

        zones = [
            ((0, 1), (32, 100), tang(range(1, 35)), q_sc),
            ((32, 100), (63, 100), cent, 515625000),
            ((63, 100), (q_sc, a_num), tang(range(60, 67)), q_sc),
            ((q_sc, a_num), (1, 1), tang(range(61, 100)), q_sc),
        ]
        atoms = []
        for (u0, v0), (u1, v1), pls, om_q in zones:
            f0, f1 = F(u0, v0), F(u1, v1)
            pts = (
                [(u0, v0)]
                + [(i, n_grid) for i in range(1, n_grid) if f0 < F(i, n_grid) < f1]
                + [(u1, v1)]
            )
            seen = set()
            for k in range(len(pts) - 1):
                ua, va = pts[k]
                ub, vb = pts[k + 1]
                mid = (F(ua, va) + F(ub, vb)) / 2
                c0, c1 = max(pls, key=lambda pl: pl[0] + pl[1] * mid)
                for u, v in ((ua, va), (ub, vb)):
                    dqv = c0 * v + c1 * u
                    omqv = om_q * v
                    if (u, v, dqv, omqv) in seen:
                        continue
                    seen.add((u, v, dqv, omqv))
                    g_val = q_sc * v - a_num * u
                    c_val = max(g_val, 0)
                    atoms.append((v, u, dqv, omqv, g_val, c_val, c_val - g_val))
        return atoms

    atoms128 = build_atoms(128)
    atoms512 = build_atoms(512)
    _require(len(atoms128) == 224 and len(atoms512) == 608, 'atom counts')

    def gen_masks(nh: int) -> list[tuple[int, ...]]:
        ms: list[tuple[int, ...]] = [(0,)]
        for i in range(2, nh + 1):
            ms = [(*m, m[-1]) for m in ms] + [(*m, i - 1) for m in ms]
        return ms

    def flq(x: F) -> F:
        return F(_floor_frac(x * q_sc), q_sc)

    s2_d = duals['s2']
    caps_req = {F(350, 100): 3180000, F(363, 100): 3640000, F(364, 100): 3821486}
    n_checked = 0
    for k_frac, cap_1e9 in caps_req.items():
        k_key = str(k_frac)
        worst = -(10**18)
        for gname, mode, mv in [
            ('m1', 'interlaced', 1),
            ('m2', 'interlaced', 2),
            ('m3', 'interlaced', 3),
            ('rem', 'remainder', 0),
        ]:
            if mode == 'interlaced':
                gs_n = 2 * mv + 1
                brs: list[tuple[int, tuple[int, ...] | None]] = [
                    (c_i, None) for c_i in range(1, gs_n - 1)
                ] + [(gs_n - 1, msk) for msk in gen_masks(gs_n - 2)]
            else:
                gs_n = 5
                brs = [(c_i, None) for c_i in range(1, 5)]
            for c_star, msk in brs:
                b_key = f'{gname}_c{c_star}_m{"".join(map(str, msk)) if msk else "x"}'
                ent = s2_d[k_key][b_key]
                atoms = atoms512 if ent['N'] == 512 else atoms128
                n_a = len(atoms)
                n_av = gs_n * n_a
                n_idx = n_av
                nv = n_av + 1
                heads = (
                    [(i, i + 2) for i in range(gs_n - 1)]
                    if mode == 'interlaced'
                    else [(0, 1), (1, 2), (2, 3), (3, 4)]
                )
                c_obj = [F(0)] * nv
                for g in range(gs_n):
                    for ai, a_t in enumerate(atoms):
                        c_obj[g * n_a + ai] = F(
                            _ceil_frac(q_sc * t_plus * F(a_t[1], a_t[0])), q_sc
                        )
                c_obj[n_idx] = F(-1)
                a_rows: list[list[F]] = []
                b_rhs: list[F] = []

                def add_le(
                    cgap: dict[int, list[F]],
                    nc: F,
                    rhs: F,
                    nv_loc: int = nv,
                    na_loc: int = n_a,
                    nidx_loc: int = n_idx,
                    rows_out: list[list[F]] = a_rows,
                    rhs_out: list[F] = b_rhs,
                ) -> None:
                    row = [F(0)] * nv_loc
                    for g_k, vec_g in cgap.items():
                        base = g_k * na_loc
                        for ai, val in enumerate(vec_g):
                            if val:
                                row[base + ai] = flq(val)
                    row[nidx_loc] = flq(nc)
                    rows_out.append(row)
                    rhs_out.append(rhs)

                v1 = [F(1)] * n_a
                vd = [F(a[2], q_sc * a[0]) for a in atoms]
                vom = [F(a[3], q_sc * a[0]) for a in atoms]
                vg = [F(a[4], q_sc * a[0]) for a in atoms]
                vc = [F(a[5], q_sc * a[0]) for a in atoms]
                ve = [F(a[6], q_sc * a[0]) for a in atoms]
                add_le(dict.fromkeys(range(gs_n), v1), F(0), k_frac)
                add_le({g: [F(-1)] * n_a for g in range(gs_n)}, F(0), -k_frac)
                for i, _j in heads:
                    if i == 0:
                        continue
                    if i < c_star:
                        add_le(dict.fromkeys(range(i), vc), F(0), F(1))
                    else:
                        add_le({g: [-v for v in vc] for g in range(i)}, F(0), F(-1))
                for i, j in heads:
                    if i < c_star:
                        pos = dict.fromkeys(range(i), vg)
                        neg = {g: [-v for v in vg] for g in range(i)}
                        for g in range(i, j):
                            pos[g] = vom
                            neg[g] = [-v for v in vom]
                        add_le(pos, F(0), F(1))
                        add_le(neg, F(0), F(-1))
                    else:
                        pos = {g: [-v for v in ve] for g in range(i)}
                        neg = dict.fromkeys(range(i), ve)
                        for g in range(i, j):
                            pos[g] = vom
                            neg[g] = [-v for v in vom]
                        add_le(pos, F(0), F(0))
                        add_le(neg, F(0), F(0))
                is_nc = mode == 'interlaced' and c_star == gs_n - 1
                for i, j in heads:
                    cg = {g: list(vd) for g in range(i, j)}
                    if is_nc:
                        if i > 0 and msk is not None:
                            lv = msk[i - 1]
                            for g in range(lv, i):
                                base = cg.get(g, [F(0)] * n_a)
                                cg[g] = [
                                    base[a_i] + vg[a_i] - (vc[a_i] if g == lv else 0)
                                    for a_i in range(n_a)
                                ]
                    else:
                        for g in range(i):
                            base = cg.get(g, [F(0)] * n_a)
                            cg[g] = [base[a_i] - ve[a_i] for a_i in range(n_a)]
                    add_le(cg, F(-1), F(0))
                yf = [F(n_v, d_v) for n_v, d_v in ent['y']]
                if ent['infeas']:
                    _require(
                        _verify_dual_exact(
                            a_rows,
                            b_rhs,
                            [F(0)] * nv,
                            [(0, n_av, k_frac)],
                            [(n_idx, F(1))],
                            yf,
                        )
                        < 0,
                        f'Clause (a) infeas {b_key}',
                    )
                else:
                    ub = (
                        _verify_dual_exact(
                            a_rows,
                            b_rhs,
                            c_obj,
                            [(0, n_av, k_frac)],
                            [(n_idx, F(1))],
                            yf,
                        )
                        - k_frac * d_minus
                    )
                    worst = max(worst, _ceil_frac(ub * q_sc))
                n_checked += 1
        _require(worst <= cap_1e9, f'Clause (a) K={k_frac} worst={worst} > {cap_1e9}')
    _, lg34_33 = _log2_iv(F(34, 33), 64)
    tot36419 = F(3821486, q_sc) + F(4, q_sc) + F(19, 10000) * lg34_33
    _require(
        tot36419 < F(19516602859, 5 * 10**12) < F(3903321, q_sc) < F(1, 256),
        '3.6419 bound',
    )

    v389 = [
        100000000,
        98547092,
        99025871,
        98547092,
        99444589,
        99027658,
        99578696,
        98066525,
    ]
    for r in range(2):
        for j in range(4):
            xs = []
            for ell in range(2):
                h = (j // 2 + 2 * ell) % 4
                x = (
                    (400 * v389[r * 4 + h] + 529 * v389[r * 4 + ((3 * h - r) % 4)])
                    if j % 2 == 0
                    else 460
                    * (
                        v389[(1 - r) * 4 + ((3 * h + 2) % 4)]
                        + v389[(1 - r) * 4 + ((h - (1 - r)) % 4)]
                    )
                )
                xs.append(x)
            _require(
                (274857990 * 400 * v389[r * 4 + j]) ** 4
                >= (10**32) * (xs[0] ** 4 + xs[1] ** 4),
                '3.89 k=4 cert',
            )
    durs = [F(v, 10000) for v in (9942, 9984, 7498, 75, 6074, 5327)]
    dens = [F(v, 100000) for v in (53417, 52837, 54056, 52746, 53460, 54799)]
    a_lo, a_hi = _log2_iv(F(3), 64)
    s389 = F(30377, 10000)
    b389 = F(389, 100) - s389
    a_s = sum(durs[i] * dens[i] for i in range(4)) + F(2878, 10000) * dens[4]
    a_k = sum(durs[i] * dens[i] for i in range(6))
    gs_lo = s389 - a_hi * a_s
    gs_hi = s389 - a_lo * a_s
    sl_lo = 2 * (b389 - 1 + gs_lo) - F(3, 4) * b389
    r_lo = sum(
        durs[i] * (1 - a_hi * dens[i]) * (1 - _h2_iv(dens[i], 64)[1]) for i in range(4)
    ) + F(2878, 10000) * (1 - a_hi * dens[4]) * (1 - _h2_iv(dens[4], 64)[1])
    t17_hi = _log2_iv(F(17, 16), 64)[1]
    d17_lo = _log2_iv(F(33, 32), 64)[0]
    lam389_hi = _log2_iv(F(274857990, 10**8), 64)[1]
    z23_lo = _log2_iv(F(23, 20), 64)[0]
    loss389_hi = (
        t17_hi * a_k
        - 1
        - F(389, 100) * d17_lo
        + gs_hi
        - r_lo
        + b389 * lam389_hi / 2
        - z23_lo * (a_k - a_s)
        + b389 * F(1, 10**8)
    )
    tup389 = (
        _floor_frac(sl_lo * q_sc),
        _floor_frac(r_lo * q_sc),
        _ceil_frac(loss389_hi * q_sc),
    )
    _require(tup389 == (37443, 1556098, 3706451), f'3.89 triple {tup389}')
    sha389 = hashlib.sha256((','.join(map(str, tup389)) + '\n').encode()).hexdigest()
    _require(
        sha389 == '84649c47b1183dd09671d908a3a01c96f684c118a221cd6cdfd0d535e76d4bc0',
        '3.89 SHA',
    )
    c.check(
        'clause_a_all_interval_36419_and_389_witness',
        n_checked == 102 and tup389[2] == 3706451,
        detail=f'{n_checked} exact Fraction LP duals -> M(17/16, 3.6419, 0.003903321 < 1/256) & 3.89 witness <= 0.003706451',
    )


def _check_clause_b(c: Checker, duals: dict[str, Any]) -> None:
    s_sc = 1024 * 10**7
    a_f = F(1584962500, 10**9)
    k_f = F(29185, 10000)
    t_up_s = _ceil_frac(s_sc * F(874628414, 10**10))
    _require(
        _log2_iv(F(17, 16), 64)[1] < F(874628414, 10**10)
        and _log2_iv(F(33, 32), 64)[0] > F(443941192, 10**10),
        'Clause (b) constants',
    )
    const_shift = -F(443941192, 10**10) * k_f + k_f * F(1, 10**8)

    @lru_cache(None)
    def build_s3_atoms(
        n_grid: int,
    ) -> tuple[list[tuple[F, F, F, F]], list[tuple[F, F, F, F]]]:
        r_at, p_at = [], []
        for j in range(n_grid):
            u = F(2 * j + 1, 2 * n_grid)
            lu_lo = _log2_iv(u, 18)[0]
            l1u_lo = _log2_iv(1 - u, 18)[0]
            allow_r = a_f * j < n_grid
            f_mult = max(F(0), 1 - a_f * F(j + 1, n_grid))
            for ep in (j, j + 1):
                p = F(ep, n_grid)
                dv = F(_floor_frac(s_sc * (1 + p * lu_lo + (1 - p) * l1u_lo)), s_sc)
                p_at.append((p, dv, 1 - a_f * p, F(0)))
                if allow_r:
                    r_at.append(
                        (p, dv, 1 - a_f * p, F(_floor_frac(s_sc * f_mult * dv), s_sc))
                    )
        return r_at, p_at

    leaves = [
        (2, '', 64, -2740725),
        (3, '00', 64, -18185746),
        (3, '0100', 64, 230296),
        (3, '0101', 64, 1717384),
        (3, '011', 64, 3653394),
        (3, '10', 64, 1900916),
        (3, '1100', 64, 969292),
        (3, '1101', 64, 2650580),
        (3, '1110', 64, 535913),
        (3, '11110', 64, 2521376),
        (3, '11111', 1024, 3904732),
        (4, '', 64, 1900916),
        (0, '', 64, -11793471),
    ]
    tbl_str = '\n'.join(f'{m}:{p}:{n_g}:{cap}' for m, p, n_g, cap in leaves) + '\n'
    _require(
        hashlib.sha256(tbl_str.encode()).hexdigest()
        == 'b5c932bfaf3811f88e53e087cd816a98c280851acdbb399b08667cb719876015',
        'Clause (b) leaf table SHA',
    )

    s3_d = duals['s3']
    max_leaf_ub = -(10**18)
    for mv, pref, n_grid, tgt in leaves:
        r_at, p_at = build_s3_atoms(n_grid)
        nr, np_a = len(r_at), len(p_at)
        gs_n = 5 if mv == 0 else (2 * mv + 1)
        g_specs = [
            (False, False)
            if (g < len(pref) and pref[g] == '0')
            else ((True, True) if (g < len(pref) and pref[g] == '1') else (True, False))
            for g in range(gs_n)
        ]
        offsets: list[tuple[int, int, int]] = []
        cur = 0
        for hr, hp in g_specs:
            or_i = cur if hr else -1
            if hr:
                cur += nr
            op_i = cur if hp else -1
            if hp:
                cur += np_a
            oq_i = cur
            cur += np_a
            offsets.append((or_i, op_i, oq_i))
        n_av = cur
        n_idx = cur
        nv = cur + 1
        c_obj = [F(0)] * nv
        for g in range(gs_n):
            or_i, op_i, oq_i = offsets[g]
            if or_i >= 0:
                for i, (p, _, _, _) in enumerate(r_at):
                    c_obj[or_i + i] = F(_ceil_frac(t_up_s * p), s_sc)
            if op_i >= 0:
                for i, (p, _, _, _) in enumerate(p_at):
                    c_obj[op_i + i] = F(_ceil_frac(t_up_s * p), s_sc)
            for i, (p, _, _, _) in enumerate(p_at):
                c_obj[oq_i + i] = F(_ceil_frac(t_up_s * p), s_sc)
        c_obj[n_idx] = F(-1)
        a_rows: list[list[F]] = []
        b_rhs: list[F] = []

        def add_eq(
            row: list[F],
            rhs: F,
            rows_out: list[list[F]] = a_rows,
            rhs_out: list[F] = b_rhs,
        ) -> None:
            rows_out.append(row)
            rhs_out.append(rhs)
            rows_out.append([-v for v in row])
            rhs_out.append(-rhs)

        def fill_g(
            row: list[F],
            g: int,
            kind: str,
            coef: F = F(1),
            only: str = 'all',
            offs_loc: list[tuple[int, int, int]] = offsets,
            rat_loc: list[tuple[F, F, F, F]] = r_at,
            pat_loc: list[tuple[F, F, F, F]] = p_at,
        ) -> None:
            or_i, op_i, oq_i = offs_loc[g]
            if only in ('all', 'R') and or_i >= 0:
                for i, (p, dv, dr, fv) in enumerate(rat_loc):
                    row[or_i + i] += coef * (
                        F(1)
                        if kind == 'len'
                        else (
                            p
                            if kind == 'x'
                            else (dv if kind == 'D' else (dr if kind == 'g' else fv))
                        )
                    )
            if only in ('all', 'P') and op_i >= 0:
                for i, (p, dv, dr, fv) in enumerate(pat_loc):
                    row[op_i + i] += coef * (
                        F(1)
                        if kind == 'len'
                        else (
                            p
                            if kind == 'x'
                            else (dv if kind == 'D' else (dr if kind == 'g' else fv))
                        )
                    )
            if only in ('all', 'Q'):
                for i, (p, dv, dr, fv) in enumerate(pat_loc):
                    row[oq_i + i] += coef * (
                        F(1)
                        if kind == 'len'
                        else (
                            p
                            if kind == 'x'
                            else (dv if kind == 'D' else (dr if kind == 'g' else fv))
                        )
                    )

        rt = [F(0)] * nv
        for g in range(gs_n):
            fill_g(rt, g, 'len')
        add_eq(rt, k_f)
        if mv > 0:
            r0 = [F(0)] * nv
            fill_g(r0, 0, 'len')
            fill_g(r0, 1, 'len')
            add_eq(r0, F(1))
            for i in range(gs_n - 2):
                ri = [F(0)] * nv
                fill_g(ri, i + 2, 'len', F(1))
                fill_g(ri, i, 'x', -a_f)
                add_eq(ri, F(0))
        else:
            for i in range(4):
                ri = [F(0)] * nv
                fill_g(ri, i, 'len', F(1))
                for g in range(i):
                    fill_g(ri, g, 'g', F(1))
                add_eq(ri, F(1))
            r4 = [F(0)] * nv
            fill_g(r4, 4, 'len', F(-1))
            for g in range(4):
                fill_g(r4, g, 'g', F(-1))
            a_rows.append(r4)
            b_rhs.append(F(-1))
        for i in range(1, gs_n + 1):
            ri = [F(0)] * nv
            for g in range(i):
                fill_g(ri, g, 'g', F(1), 'all')
                fill_g(ri, g, 'g', F(-1), 'R')
            a_rows.append(ri)
            b_rhs.append(F(0))
        for i, bit in enumerate(pref):
            if bit == '1':
                ri = [F(0)] * nv
                fill_g(ri, i, 'g', F(1), 'P')
                for g in range(i):
                    fill_g(ri, g, 'g', F(1), 'all')
                    fill_g(ri, g, 'g', F(-1), 'R')
                add_eq(ri, F(0))
        if mv > 0:
            for i in range(gs_n - 1):
                ri = [F(0)] * nv
                for g in range(i):
                    fill_g(ri, g, 'g', F(1), 'all')
                    fill_g(ri, g, 'g', F(-1), 'R')
                    fill_g(ri, g, 'F', F(1), 'R')
                fill_g(ri, i, 'D', F(1))
                fill_g(ri, i + 1, 'D', F(1))
                ri[n_idx] = F(-1)
                a_rows.append(ri)
                b_rhs.append(F(0))
        else:
            for i in range(4):
                ri = [F(0)] * nv
                for g in range(i):
                    fill_g(ri, g, 'g', F(1), 'all')
                    fill_g(ri, g, 'g', F(-1), 'R')
                    fill_g(ri, g, 'F', F(1), 'R')
                fill_g(ri, i, 'D', F(1))
                ri[n_idx] = F(-1)
                a_rows.append(ri)
                b_rhs.append(F(0))
            r4 = [F(0)] * nv
            for g in range(4):
                fill_g(r4, g, 'g', F(-1), 'R')
                fill_g(r4, g, 'F', F(1), 'R')
            fill_g(r4, 4, 'D', F(1))
            fill_g(r4, 4, 'len', F(-1))
            r4[n_idx] = F(-1)
            a_rows.append(r4)
            b_rhs.append(F(-1))
        key = f'm{mv}_{pref or "empty"}'
        yf = [F(n_v, d_v) for n_v, d_v in s3_d[key]['y']]
        ub = (
            _verify_dual_exact(
                a_rows, b_rhs, c_obj, [(0, n_av, k_f)], [(n_idx, F(2))], yf
            )
            + const_shift
        )
        ub9 = _ceil_frac(ub * 10**9)
        _require(ub9 <= tgt, f'Clause (b) leaf {key}: {ub9} > {tgt}')
        max_leaf_ub = max(max_leaf_ub, ub9)

    _require(364**256 > 2 * (363**256), '364^256 > 2 * 363^256')
    z_iv = iv.mpf(17) / 16
    lo_c, hi_c = _mp.mpf('0.18'), _mp.mpf('0.20')
    for _ in range(250):
        mid = (lo_c + hi_c) / 2
        val = iv.power(2, mid) + z_iv * iv.power(iv.mpf(2) / 3, mid) - 2 * z_iv
        if _iv_hi(val) < 0:
            lo_c = mid
        elif _iv_lo(val) > 0:
            hi_c = mid
        else:
            break
    c_iv = iv.mpf([lo_c, hi_c])
    k_max_iv = (c_iv + iv.mpf(1) / 256) / (iv.log(iv.mpf(34) / 33) / iv.log(2))
    k_ok = _mp.nstr(_iv_lo(k_max_iv), 22).startswith(
        '4.532794355834977968'
    ) and _mp.nstr(_iv_hi(k_max_iv), 22).startswith('4.532794355834977968')
    c.check(
        'clause_b_zero_import_29185_and_exclusion_ceiling',
        max_leaf_ub <= 3904732 and k_ok,
        detail=f'13/13 Fraction LP duals max={max_leaf_ub}/10^9 < 1/256; K_max=4.532794355834977968...',
    )


def _check_clause_c(c: Checker) -> None:
    for mod3m, exp_g in ((81, 1209364), (243, 1175162), (729, 1156490)):
        m = mod3m // 3
        d0 = (mod3m + 1) // 2
        ln = 2 * m
        res_i, idx_j = [], []
        r = d0
        for _ in range(ln):
            res_i.append(r % m)
            num = 2 * r - 1
            idx_j.append(((num // 3) % m) if num % 3 == 0 else 0)
            r = (r * d0) % mod3m
        w_vec = [10**8 if i % 3 else 0 for i in range(m)]
        s0 = _ceil_div(100 * 10**8, 31)
        warm = min(ln, 128)
        u_vec = [0] * m
        for rnd in range(56):
            s_val = s0
            for t_i in range(ln - warm, ln):
                s_val = w_vec[idx_j[t_i]] + _ceil_div(69 * s_val, 100)
            u_vec = [0] * m
            for t_i in range(ln):
                s_val = w_vec[idx_j[t_i]] + _ceil_div(69 * s_val, 100)
                if s_val > u_vec[res_i[t_i]]:
                    u_vec[res_i[t_i]] = s_val
            if rnd < 55:
                mx_u = max(u_vec[i] for i in range(m) if i % 3)
                w_vec = [(10**8 * u_vec[i]) // mx_u if i % 3 else 0 for i in range(m)]
        got_g = max(_ceil_div(10**6 * u_vec[i], w_vec[i]) for i in range(m) if i % 3)
        _require(got_g == exp_g, f'fiber mod {mod3m}: {got_g} != {exp_g}')

    v_iv = iv.mpf(69) / 100
    lg_v = iv.log(v_iv) / iv.log(2)
    for g6, c3, w4, x4, exp_j, exp_p, exp_q in [
        (1209364, 663, 3402, 5828, 66282275, -16156, -19366),
        (1175162, 653, 3018, 5707, 65251944, -47616, -52338),
        (1156490, 646, 2786, 5632, 64558277, -42036, -39273),
        (1095865, 617, 1901, 5325, 61678844, -21517, -27792),
        (1091958, 615, 1836, 5298, 61469579, -30381, -39073),
    ]:
        c_iv = iv.mpf(c3) / 1000
        w_iv = iv.mpf(w4) / 10000
        x_iv = iv.mpf(x4) / 10000
        lg_g = iv.log(iv.mpf(g6) / 10**6) / iv.log(2)
        j_iv = w_iv * iv.log(1 + x_iv) / iv.log(2) + (1 - w_iv) * c_iv
        p_iv = -(ALPHA_IV - 1) * j_iv + (1 - w_iv) * (-(ALPHA_IV - 1) * lg_v + lg_g)
        q_iv = -w_iv * iv.log(x_iv) / iv.log(2) + (1 - w_iv) * (-c_iv - lg_v - lg_g)
        _require(
            int(_mp.ceil(_iv_hi(j_iv * 10**8))) == exp_j
            and int(_mp.ceil(_iv_hi(p_iv * 10**8))) == exp_p
            and int(_mp.ceil(_iv_hi(q_iv * 10**8))) == exp_q,
            f'fiber induction c={c3}',
        )
        _require(
            _iv_hi(j_iv) < _iv_lo(c_iv) and _iv_hi(p_iv) < 0 and _iv_hi(q_iv) < 0,
            f'fiber sign c={c3}',
        )

    nm_lams = [
        [33337313, 11115104, 3706374],
        [33334921, 11112701, 3704765],
        [33333974, 11111752, 3704132],
    ]
    nm_e = [
        [12263587, 16414828, 20566506],
        [12263329, 16414048, 20564940],
        [12263226, 16413740, 20564324],
    ]
    _, lg43 = _log2_iv(F(4, 3), 64)
    a_lo, a_hi = _log2_iv(F(3), 64)
    for di in range(3):
        for pi in range(3):
            p = 2 + pi
            e_hi = (
                p * lg43
                + F(p, 4) * a_hi
                + F(1, 4) * _log2_iv(F(nm_lams[di][pi], 10**8), 64)[1]
            )
            _require(_ceil_frac(e_hi * 10**7) == nm_e[di][pi], f'nonmax E {di},{pi}')
    _require(
        F(1226315623737976, 10**15)
        < 4 - F(7, 4) * a_hi
        < 4 - F(7, 4) * a_lo
        < F(1226315623737977, 10**15),
        '4-7a/4',
    )
    # Holder lower bounds at p = 3, 4: p * H_2(1/4) - (p - 1) * alpha / 4
    h_q = _h2_iv_mp(F(1, 4))
    lb3 = 3 * h_q - 2 * ALPHA_IV / 4
    lb4 = 4 * h_q - 3 * ALPHA_IV / 4
    _require(
        _iv_lo(lb3) > _mp.mpf('1.6413531')
        and _iv_hi(lb3) < _mp.mpf('1.6413532')
        and _iv_lo(lb4) > _mp.mpf('2.0563906')
        and _iv_hi(lb4) < _mp.mpf('2.0563907'),
        'Holder p=3,4 lower bounds',
    )

    c615 = iv.mpf(615) / 1000
    x_iv = (ALPHA_IV - 1) / (ALPHA_IV - c615)
    hx = -(x_iv * iv.log(x_iv) + (1 - x_iv) * iv.log(1 - x_iv)) / iv.log(2)
    for z_iv, k_v, eps_iv, h4, tgt in [
        (iv.mpf(8) / 5, 3, iv.mpf(1) / 100, 636, 11881943),
        (ZSTAR_IV, 2, DELTA_NU1, 1826, 41253320),
        (ZSTAR_IV, 2, DELTA_NU2, 1826, 40983493),
        (ZSTAR_IV, 2, DELTA_NU3, 1826, 40880588),
    ]:
        t_iv = iv.log(z_iv) / iv.log(2)
        d_iv = iv.log((1 + z_iv) / 2) / iv.log(2)
        a_iv = 1 + eps_iv - k_v * (t_iv - d_iv)
        h_iv = iv.mpf(h4) / 10000
        m1 = h_iv * hx + ((1 - h_iv) * c615 - t_iv) * x_iv
        m2 = h_iv * iv.log(1 + iv.power(2, -t_iv / h_iv)) / iv.log(2)
        cut = min(
            _iv_lo(a_iv + (t_iv - c615) * x_iv),
            (_iv_lo(a_iv) - max(_iv_hi(m1), _iv_hi(m2))) / _iv_hi(1 - h_iv),
        )
        _require(cut > _mp.mpf(tgt) / 10**8, f'visit cutoff {tgt}')

    c.check(
        'clause_c_fibers_nonmax_moments_and_visits',
        True,
        detail='mod 81/243/729 Perron + 5-row induction -> 2^(0.615 e); d=7..9 p=2,3,4 table; 4 visit cutoffs',
    )


def _check_clause_d2(c: Checker, rows_144: list[tuple[int, int, int, int]]) -> None:
    ords = [
        [5797315897, 6106589423, 6374693755, 6924557530],
        [6022664652, 6350298271, 6612078602, 7185515604],
        [6452948997, 6802811477, 7078145879, 7718549084],
        [5942814855, 6260510801, 6524621027, 7094874812],
        [4545070848, 4822122127, 5009186512, 5014222693],
    ]
    _require(
        hashlib.sha256(
            ('\n'.join(','.join(map(str, r)) for r in ords) + '\n').encode()
        ).hexdigest()
        == '6be0567e11253aa2aa68e4985cce250e217cccfceb428ccbf94cb549c4c3f871',
        '224-row ordinate SHA',
    )
    tern_40 = [
        (
            F(3, 2),
            [20, 23, 25, 26, 29, 32],
            [75186794, 73028073, 71898487, 71425530, 70398219, 69838124],
        ),
        (F(5, 3), [20, 23, 26, 29], [72070016, 69394696, 67284089, 65870303]),
        (
            F(2),
            [20, 22, 23, 24, 26, 28, 29, 30, 32, 34, 36, 38, 42],
            [
                68716319,
                66413067,
                65322073,
                64276347,
                62143103,
                60472236,
                60062393,
                59247960,
                58729696,
                58281688,
                58028069,
                57893320,
                57783993,
            ],
        ),
        (
            F(5, 2),
            [26, 27, 29, 31, 32, 33],
            [59902054, 58762158, 56302333, 54617147, 53795273, 53140406],
        ),
        (
            F(3),
            [30, 32, 34, 36, F(75, 2), 38, 39, 42],
            [
                54741929,
                52407650,
                50466263,
                48906390,
                48439554,
                48372785,
                48278876,
                48149821,
            ],
        ),
        (F(4), [40, 41, 42], [44164118, 44034756, 43976352]),
    ]
    t_lines = [
        (kf, F(y, 100), F(lam, 10**8))
        for kf, ys, lams in tern_40
        for y, lam in zip(ys, lams)
    ]
    b_lines = [(F(k), F(u, v), F(p_n, 10**8 * v * v)) for k, u, v, p_n in rows_144]
    b_lines += [
        (F(k), F(u, v), F(p6, 10**6 * v * v))
        for k, u, v, p6 in [
            (2, 13, 10, 374060181),
            (6, 19, 10, 472141384),
            (32, 13, 10, 270300009),
        ]
    ]
    b_lines += [
        (kf, F(zb), F(lam8, 10**8))
        for kf, zb, lam8 in [
            (F(5, 3), 10, 10295817832),
            (F(5, 3), 20, 40363132045),
            (F(7, 4), 11, 12346587357),
            (F(9, 5), 9, 8311807244),
            (F(3, 2), 12, 14896701350),
            (F(2), 8, 6545774662),
            (F(9, 8), 35, 126561068954),
            (F(7, 4), 18, 32674532640),
            (F(2), 9, 8247870062),
            (F(2), 10, 10147691552),
            (F(2), 13, 17049391015),
            (F(5, 4), 50, 253064404345),
            (F(7, 5), 14, 20340983742),
            (F(9, 5), 11, 12318763744),
            (F(5, 2), 6, 3706504765),
            (F(2), 7, 5050625848),
        ]
    ]
    b_lines += [
        (F(a_k, b_k), F(u, v), F(p6, 10**6 * v * v))
        for a_k, b_k, u, v, p6 in [
            (3, 1, 13, 4, 185621472),
            (2, 1, 9, 2, 87882768),
            (2, 1, 6, 1, 37500659),
            (2, 1, 7, 1, 50493394),
            (3, 1, 25, 8, 693434850),
            (4, 1, 21, 8, 505353386),
            (3, 1, 27, 8, 794751515),
            (2, 1, 17, 4, 318006105),
            (5, 2, 7, 2, 54078321),
            (7, 2, 23, 8, 593865570),
            (9, 2, 5, 2, 29004875),
            (9, 1, 16, 9, 337641056),
            (14, 1, 49, 31, 3363277436),
            (28, 1, 11, 8, 185057232),
            (34, 1, 4, 3, 25008924),
            (16, 1, 8, 5, 89000002),
            (8, 1, 19, 10, 461002997),
            (32, 1, 13, 10, 270335163),
            (26, 1, 39, 28, 2305568253),
            (30, 1, 49, 36, 3697582961),
            (4, 1, 11, 4, 137035726),
        ]
    ]
    _require(len(t_lines) == 40 and len(b_lines) == 184, '224 rows')
    rs = [F(v, 2000) for v in (1611, 1573, 1489, 1587, 1779)]
    ls = [F(v, 200) for v in (45, 53, 60, 77)]
    for ri, x in enumerate(rs):
        h_iv = _h2_iv_mp(x)
        x_iv = iv.mpf(x.numerator) / x.denominator
        c_iv = ALPHA_IV * x_iv
        for li, lv in enumerate(ls):
            l_iv = iv.mpf(lv.numerator) / lv.denominator
            best = min(_iv_lo(h_iv), _iv_lo(h_iv / 2 + l_iv * c_iv))
            for kf, y, lam in t_lines:
                u_iv = 1 - iv.mpf(kf.denominator) / kf.numerator
                v = (
                    -_lg_iv_mp(y)
                    + x_iv * (_lg_iv_mp(y / (1 - y)) + _lg_iv_mp(lam) / 2)
                    + l_iv * c_iv * u_iv
                )
                if _iv_lo(v) < best:
                    best = _iv_lo(v)
            for kf, zb, lam in b_lines:
                u_iv = 1 - iv.mpf(kf.denominator) / kf.numerator
                v = _lg_iv_mp(lam) / 2 - x_iv * _lg_iv_mp(zb) + l_iv * c_iv * u_iv
                if _iv_lo(v) < best:
                    best = _iv_lo(v)
            _require(best >= _mp.mpf(ords[ri][li]) / 10**10, f'252 ord {ri},{li}')
    kn = [F(v, 20) for v in (0, 19, 22, 30, 32, 60)]
    a_v = F(int(_mp.floor(_iv_lo(ALPHA_IV) * 10**12)), 10**12)
    t_v = F(int(_mp.floor(_iv_lo(_lg_iv_mp(F(8, 5))) * 10**12)), 10**12)
    d_v = F(int(_mp.ceil(_iv_hi(_lg_iv_mp(F(13, 10))) * 10**12)), 10**12)
    base = (
        t_v * sum((kn[i + 1] - kn[i]) * rs[i] for i in range(5))
        - 1
        - 3 * d_v
        - F(252, 1000)
    )
    hk = [F(1)]
    for i in range(5):
        hk.append(hk[-1] + (kn[i + 1] - kn[i]) * (a_v * rs[i] - 1))

    def clip_le(poly: list[tuple[F, F]], a_c: F, b_c: F, c_c: F) -> list[tuple[F, F]]:
        if not poly:
            return []
        out = []
        for i in range(len(poly)):
            p1, p2 = poly[i], poly[(i + 1) % len(poly)]
            v1 = a_c * p1[0] + b_c * p1[1] - c_c
            v2 = a_c * p2[0] + b_c * p2[1] - c_c
            if v1 <= 0:
                out.append(p1)
                if v2 > 0:
                    t = v1 / (v1 - v2)
                    out.append(
                        (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1]))
                    )
            elif v2 <= 0:
                t = v1 / (v1 - v2)
                out.append((p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])))
        return out

    empty_at = []
    for pi in range(5):
        for pj in range(pi, 5):
            poly = (
                [(kn[pi], kn[pi]), (kn[pi], kn[pi + 1]), (kn[pi + 1], kn[pi + 1])]
                if pi == pj
                else [
                    (kn[pi], kn[pj]),
                    (kn[pi], kn[pj + 1]),
                    (kn[pi + 1], kn[pj]),
                    (kn[pi + 1], kn[pj + 1]),
                ]
            )
            emp = -1
            for li, lv in enumerate(ls):
                sl_h = a_v * rs[pi] - 1
                h_b = hk[pi] - kn[pi] * sl_h
                fp = F(ords[pi][li], 10**10) - 2 * lv
                fq = F(ords[pj][li], 10**10) - 2 * lv
                if pi == pj:
                    c0, cs, ce = 2 * lv * h_b + base, 2 * lv * sl_h - fp, fp
                else:
                    mid = sum(
                        (kn[k + 1] - kn[k]) * (F(ords[k][li], 10**10) - 2 * lv)
                        for k in range(pi + 1, pj)
                    )
                    c0, cs, ce = (
                        2 * lv * h_b + kn[pi + 1] * fp - kn[pj] * fq + mid + base,
                        2 * lv * sl_h - fp,
                        fq,
                    )
                poly = clip_le(poly, cs, ce, -c0)
                if not poly and emp == -1:
                    emp = li
            _require(not poly, '252 poly nonempty')
            empty_at.append(emp)
    c.check(
        'clause_d2_144_rows_and_224row_0252_wall',
        empty_at == [3, 3, 3, 3, 1, 2, 2, 1, 1, 1, 1, 2, 1, 2, 2],
        detail='144 depth-5 rows (SHA 13596035...) & 224-row 0.252 wall (15/15 polygons empty)',
    )


def _check_clause_e(c: Checker, duals: dict[str, Any]) -> None:
    raw = RATES_171_PATH.read_bytes()
    _require(
        hashlib.sha256(raw).hexdigest()
        == 'efc1aa223a0218791970fab8c43239ea43ea07af2890ed74d53faf122c772711',
        'L13537 rates_171_100.txt SHA',
    )
    rmap: dict[int, int] = {}
    for ln in raw.decode().splitlines():
        ps = ln.strip().split()
        if len(ps) >= 2 and ps[0].isdigit():
            rmap[int(ps[0])] = int(ps[1])
    exp_s171 = [
        0,
        -1273200,
        -2546399,
        -3824742,
        -5113878,
        -6413842,
        -7724620,
        -9046181,
        -10378944,
        -11723295,
        -13076979,
        -14444413,
        -15818743,
        -17209937,
        -18609621,
        -20018651,
        -21437894,
        -22877390,
        -24573375,
        -26283375,
        -27995281,
        -29715801,
        -31447852,
        -33208984,
        -34974572,
        -36740822,
        -38507991,
        -40287573,
        -42085129,
        -43900084,
        -45718903,
        -47538903,
        -49362440,
        -51203072,
        -53059005,
        -54922755,
        -56787413,
    ]
    pts = (
        [(F(j, 2000), F(0)) for j in range(1000)]
        + [
            (F(j, 2000), max(F(0), F(100, 171) - F(rmap[j], 10**12) - F(15, 10**6)))
            for j in range(1000, 2001)
        ]
        + [(F(1099459942949, 2158853026500), F(0))]
    )
    _require(
        [
            _floor_frac(min(sv - F(i, 40) * xv for xv, sv in pts) * 10**8)
            for i in range(37)
        ]
        == exp_s171,
        'S171',
    )

    def uq(x: F) -> F:
        return 1 - F(72, 25) * (x - F(1, 2)) ** 2

    _require(
        max(
            uq(F(i + 1, 1000)) * F(192, 100) * (1 - F(15849, 10000) * F(i, 1000))
            for i in range(320)
        )
        == F(237731019123, 244140625000),
        'k<=1.92 a',
    )
    _require(
        max(
            uq(F(i, 1000))
            * (F(192, 100) - F(92, 100) / max(F(1), F(1585, 1000) * F(i + 1, 1000)))
            for i in range(630, 1000)
        )
        == F(2046850590344, 2114365234375),
        'k<=1.92 b',
    )
    a_lo, a_hi = _log2_iv(F(3), 64)
    t85_lo, t85_hi = _log2_iv(F(8, 5), 64)
    d85_lo, d85_hi = _log2_iv(F(13, 10), 64)
    _require(F(79, 100) * (1 - _h2_iv(F(21, 100), 64)[1]) > F(2042, 10000), 'G>=0.79')

    def clip_poly_le(
        poly: list[tuple[F, F]], a_c: F, b_c: F, c_c: F
    ) -> list[tuple[F, F]]:
        if not poly:
            return []
        out = []
        for i in range(len(poly)):
            p1, p2 = poly[i], poly[(i + 1) % len(poly)]
            v1 = a_c * p1[0] + b_c * p1[1] - c_c
            v2 = a_c * p2[0] + b_c * p2[1] - c_c
            if v1 <= 0:
                out.append(p1)
                if v2 > 0:
                    t = v1 / (v1 - v2)
                    out.append(
                        (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1]))
                    )
            elif v2 <= 0:
                t = v1 / (v1 - v2)
                out.append((p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])))
        cl: list[tuple[F, F]] = []
        for pt in out:
            if not cl or pt != cl[-1]:
                cl.append(pt)
        if len(cl) >= 2 and cl[0] == cl[-1]:
            cl.pop()
        return cl

    def area2(pl: list[tuple[F, F]]) -> F:
        return (
            F(0)
            if len(pl) < 3
            else abs(
                sum(
                    pl[i][0] * pl[(i + 1) % len(pl)][1]
                    - pl[(i + 1) % len(pl)][0] * pl[i][1]
                    for i in range(len(pl))
                )
            )
        )

    def cent(pl: list[tuple[F, F]]) -> tuple[F, F]:
        return sum(p[0] for p in pl) / len(pl), sum(p[1] for p in pl) / len(pl)

    def split_p(
        pls: list[list[tuple[F, F]]], a_c: F, b_c: F, c_c: F
    ) -> list[list[tuple[F, F]]]:
        out = []
        for pl in pls:
            p1 = clip_poly_le(pl, a_c, b_c, c_c)
            p2 = clip_poly_le(pl, -a_c, -b_c, -c_c)
            if area2(p1) > 0:
                out.append(p1)
            if area2(p2) > 0:
                out.append(p2)
        return out

    def c_knots(
        pl: list[tuple[F, F]],
    ) -> tuple[dict[str, tuple[F, F, F]], dict[str, str]]:
        cu, cg = cent(pl)
        u_lt = cu < F(171, 100) * cg
        suf_lt = cu + F(171, 100) * (1 - cg) < 3
        kn = {
            '0': (F(0), F(0), F(0)),
            'G': (F(0), F(0), F(1)),
            '1': (F(1), F(0), F(0)),
            'u': (F(0), F(1), F(0)),
            '171G': (F(0), F(0), F(171, 100)),
            '171': (F(171, 100), F(0), F(0)),
            'J': (F(192, 100), F(0), F(0)),
            'u_h1': (F(1), F(1), F(-1)),
            'J_h1': (F(264, 100), F(0), F(0)),
            '3': (F(3), F(0), F(0)),
        }
        if suf_lt:
            kn['u_h171'] = (F(171, 100), F(1), F(-171, 100))
        hm = {
            'u_p1': 'G',
            'u_p171': 'u' if u_lt else '171G',
            'J_p1': 'G',
            'J_p171': '171G',
            'u_s1': 'u_h1',
            'u_s171': 'u_h171' if suf_lt else '3',
            'J_s1': 'J_h1',
            'J_s171': '3',
        }
        return kn, hm

    polys = split_p(
        split_p(
            [
                [
                    (F(20, 100), F(20, 100)),
                    (F(192, 100), F(20, 100)),
                    (F(192, 100), F(79, 100)),
                    (F(79, 100), F(79, 100)),
                ]
            ],
            F(1),
            F(-171, 100),
            F(0),
        ),
        F(1),
        F(-171, 100),
        F(129, 100),
    )
    changed = True
    while changed:
        changed = False
        nxt = []
        for pl in polys:
            kn, _ = c_knots(pl)
            cu, cg = cent(pl)
            nms = sorted(
                kn.keys(),
                key=lambda nm: (kn[nm][0] + kn[nm][1] * cu + kn[nm][2] * cg, nm),
            )
            did = False
            for i in range(len(nms) - 1):
                a0, au, ag = kn[nms[i]]
                b0, bu, bg = kn[nms[i + 1]]
                vs = [(a0 - b0) + (au - bu) * vu + (ag - bg) * vg for vu, vg in pl]
                if max(vs) > 0 and min(vs) < 0:
                    p1 = clip_poly_le(pl, au - bu, ag - bg, b0 - a0)
                    p2 = clip_poly_le(pl, bu - au, bg - ag, a0 - b0)
                    if area2(p1) > 0:
                        nxt.append(p1)
                    if area2(p2) > 0:
                        nxt.append(p2)
                    did = True
                    changed = True
                    break
            if not did:
                nxt.append(pl)
        polys = nxt
    _require(len(polys) == 25, f'expected 25 chambers, got {len(polys)}')

    u8 = 10**8
    a_lo8 = F(_floor_frac(a_lo * u8) - 1, u8)
    a_hi8 = F(_ceil_frac(a_hi * u8) + 1, u8)
    t_hi8 = F(_ceil_frac(t85_hi * u8) + 1, u8)
    d_lo8 = F(_floor_frac(d85_lo * u8) - 1, u8)
    s1_lines = [(F(0), F(0))]
    for p in [
        F(-2),
        F(-1),
        F(-1, 2),
        F(-1, 4),
        F(1, 8),
        F(1, 4),
        F(3, 8),
        F(1, 2),
        F(5, 8),
        F(3, 4),
        F(7, 8),
        F(1),
        F(5, 4),
        F(3, 2),
        F(7, 4),
        F(2),
        F(5, 2),
        F(3),
    ]:
        p_iv = iv.mpf(p.numerator) / p.denominator
        dp_iv = iv.log((1 + iv.power(2, p_iv)) / 2) / iv.log(2)
        s1_lines.append((p, -F(int(_mp.ceil(_iv_hi(dp_iv * u8))) + 1, u8)))
    s171_lines = [(F(i, 40), F(exp_s171[i], u8)) for i in range(37)]

    s6_d = duals['s6_25']
    worst25 = -(10**18)
    for ci, pl in enumerate(polys):
        kn, hm = c_knots(pl)
        cu, cg = cent(pl)
        uf = {form: nm for nm, form in kn.items()}
        of = sorted(uf.keys(), key=lambda f_k: f_k[0] + f_k[1] * cu + f_k[2] * cg)
        fi = {f_k: idx for idx, f_k in enumerate(of)}
        ng = len(of) - 1
        iu_v, ig_v_cap, ig_v, im_v = 0, 1, 2, 3
        ow, od1, od171 = 4, 4 + ng, 4 + 2 * ng
        nv = 4 + 3 * ng
        a_rows: list[list[F]] = []
        b_rhs: list[F] = []

        def add_r(
            d_c: dict[int, F],
            rhs: F,
            nv_loc: int = nv,
            rows_out: list[list[F]] = a_rows,
            rhs_out: list[F] = b_rhs,
        ) -> None:
            r = [F(0)] * nv_loc
            for k_c, v_c in d_c.items():
                r[k_c] = v_c
            rows_out.append(r)
            rhs_out.append(rhs)

        for i in range(len(pl)):
            x1, y1 = pl[i]
            x2, y2 = pl[(i + 1) % len(pl)]
            a_e, b_e = y2 - y1, -(x2 - x1)
            c_e = a_e * x1 + b_e * y1
            if a_e * cu + b_e * cg > c_e:
                a_e, b_e, c_e = -a_e, -b_e, -c_e
            mx = max(abs(a_e), abs(b_e))
            a_e /= mx
            b_e /= mx
            c_e /= mx
            q14 = 10**14
            add_r(
                {
                    iu_v: F(_floor_frac(a_e * q14), q14),
                    ig_v_cap: F(_floor_frac(b_e * q14), q14),
                },
                F(_ceil_frac(c_e * q14), q14),
            )
        add_r({ig_v: F(1)}, F(28, 100))
        add_r({ig_v: F(-1)}, F(-20, 100))
        add_r({ig_v: F(1), ig_v_cap: F(-1)}, F(0))
        for i in range(ng):
            f0, f1 = of[i], of[i + 1]
            b0, bu, bg = f1[0] - f0[0], f1[1] - f0[1], f1[2] - f0[2]
            add_r({ow + i: F(1), iu_v: -bu, ig_v_cap: -bg}, b0)
            for s_l, bp_l in s1_lines:
                if s_l or bp_l:
                    add_r(
                        {
                            ow + i: s_l,
                            iu_v: bp_l * bu,
                            ig_v_cap: bp_l * bg,
                            od1 + i: F(-1),
                        },
                        -bp_l * b0,
                    )
            for s_l, bp_l in s171_lines:
                if s_l or bp_l:
                    add_r(
                        {
                            ow + i: s_l,
                            iu_v: bp_l * bu,
                            ig_v_cap: bp_l * bg,
                            od171 + i: F(-1),
                        },
                        -bp_l * b0,
                    )

        def add_a(
            ki: int,
            c0: F,
            cu_c: F,
            cg_cap_c: F,
            cg_c: F,
            le: bool,
            ow_loc: int = ow,
            iu_loc: int = iu_v,
            igcap_loc: int = ig_v_cap,
            ig_loc: int = ig_v,
            add_r_fn: Any = add_r,
        ) -> None:
            d = {ow_loc + i: (a_lo8 if le else -a_hi8) for i in range(ki)}
            sgn = -1 if le else 1
            if cu_c:
                d[iu_loc] = sgn * cu_c
            if cg_cap_c:
                d[igcap_loc] = sgn * cg_cap_c
            if cg_c:
                d[ig_loc] = sgn * cg_c
            add_r_fn(d, c0 if le else -c0)

        iu, ij = fi[kn['u']], fi[kn['J']]
        add_a(iu, F(0), F(1), F(-1), F(0), True)
        add_a(iu, F(0), F(1), F(-1), F(0), False)
        add_a(ij, F(192, 100), F(0), F(0), F(-1), True)
        add_a(ij, F(192, 100), F(0), F(0), F(-1), False)
        for ki in range(1, ij):
            f0, fu, fg_c = of[ki]
            add_a(ki, f0, fu, fg_c - 1, F(0), False)
        add_a(ng, F(2737, 1000), F(0), F(0), F(0), True)

        def add_db(
            pe: str,
            po: int,
            sb: str,
            se: str,
            so: int,
            rec: bool,
            fi_loc: dict[tuple[F, F, F], int] = fi,
            kn_loc: dict[str, tuple[F, F, F]] = kn,
            im_loc: int = im_v,
            igcap_loc: int = ig_v_cap,
            ig_loc: int = ig_v,
            add_r_fn: Any = add_r,
        ) -> None:
            ip, isb, ise = fi_loc[kn_loc[pe]], fi_loc[kn_loc[sb]], fi_loc[kn_loc[se]]
            d: dict[int, F] = {im_loc: F(-1)}
            for i in range(ip):
                d[po + i] = d.get(po + i, F(0)) + 1
            for i in range(isb, ise):
                d[so + i] = d.get(so + i, F(0)) + 1
            if rec:
                d[igcap_loc] = d.get(igcap_loc, F(0)) - 1
                d[ig_loc] = d.get(ig_loc, F(0)) + 1
            add_r_fn(d, F(0))

        for jk, po in (('1', od1), ('171', od171)):
            for kk, so in (('1', od1), ('171', od171)):
                add_db(hm[f'u_p{jk}'], po, 'u', hm[f'u_s{kk}'], so, False)
                add_db(hm[f'J_p{jk}'], po, 'J', hm[f'J_s{kk}'], so, True)
        for nm_i, off_i in (('1', od1), ('171', od171)):
            d = {im_v: F(-1)}
            for i in range(fi[kn[nm_i]]):
                d[off_i + i] = F(1)
            add_r(d, F(0))
        c_obj = [F(0)] * nv
        for i in range(ng):
            c_obj[ow + i] = t_hi8
        c_obj[im_v] = F(-1)
        ent = s6_d[str(ci)]
        yf = [F(n_v, d_v) for n_v, d_v in ent['y']]
        iubs = [(j, F(4)) for j in range(nv)]
        if ent['infeas']:
            _require(
                _verify_dual_exact(a_rows, b_rhs, [F(0)] * nv, [], iubs, yf) < 0,
                f'chamber {ci} infeas',
            )
        else:
            ub = _verify_dual_exact(a_rows, b_rhs, c_obj, [], iubs, yf) - 3 * d_lo8
            worst25 = max(worst25, _ceil_frac(ub * 10**9))
    _require(worst25 <= 9769082, f'25 LPs {worst25}')
    _require(
        hashlib.sha256(f'25|{worst25}'.encode()).hexdigest()
        == 'e8a5a08883917faee989789ee89b843e17dcacffab4982548121109ffce41182',
        '25 chambers SHA',
    )

    suf78 = [
        (1126, 573824245484),
        (1159, 567236894187),
        (1178, 562598189803),
        (1192, 558906324037),
        (1203, 555933197940),
        (1211, 554063807787),
        (1217, 552707901415),
        (1221, 551819476860),
        (1223, 551375264583),
        (1225, 550931052305),
        (1226, 550711332057),
        (1227, 550493313784),
    ]
    s1179 = max(F(0), F(100, 171) - F(rmap[1179], 10**12) - F(15, 10**6))
    a78 = F(15849625007, 10**10)
    mx78 = F(-10)
    for j in range(2000):
        rv = None
        for idx, val in suf78:
            if idx <= j:
                rv = val
        sj = (
            F(0)
            if rv is None
            else max(F(0), F(100, 171) - F(rv, 10**12) - F(15, 10**6))
        )
        lo_j = F(j, 2000)
        hi_j = lo_j + F(1, 2000)
        gv = min(
            F(20, 100),
            max(F(19, 100), F(1) - F(78, 100) - F(108, 100) + a78 * F(108, 100) * lo_j),
        )
        gam = min(F(1), F(78, 100) + gv + F(108, 100) - a78 * F(108, 100) * lo_j)
        val = (
            gam
            - 1
            + F(6780719052, 10**10) * ((F(192, 100) - gv) / a78 + F(108, 100) * hi_j)
            - 3 * F(3785116232, 10**10)
            + F(1, 10000)
            - F(324, 1000) * s1179
            - F(108, 100) * sj
        )
        if val > mx78:
            mx78 = val
    _require(mx78 < F(9960054, 10**9), 'restricted 0.78 fail')

    kap = F(197444, 10**5)
    r_p = 3 - kap
    x_p = F(592673, 10**6)
    y_p = F(539010, 10**6)
    ak = r_p * x_p + (kap - r_p) * y_p
    a3 = ak + r_p * x_p
    _require(
        ak == F(27981938267, 25000000000) and a3 == F(21588740657, 12500000000),
        'periodic Ak, A3',
    )
    r_hi = max(
        r_p * (1 - _h2_iv(x_p, 64)[0]),
        kap * (1 - _h2_iv(ak / kap, 64)[0]),
        1 - kap * _h2_iv(ak / kap, 64)[0] / 2,
    )
    t_per = (
        _ceil_frac((a_hi * a3 - 2) * 10**12),
        _ceil_frac(r_hi * 10**12),
        _floor_frac((t85_lo * a3 - 3 * d85_hi - r_hi) * 10**12),
    )
    _require(t_per == (737387550332, 25561687851, 10000922890), f'periodic {t_per}')
    _require(
        hashlib.sha256(','.join(map(str, t_per)).encode()).hexdigest()
        == '34fd871a4664d8d9cbe6e4db889979de0e2ac017a5c13a5b2c3b22b5775a51f2',
        'periodic SHA',
    )

    d_stg = [F(7, 10), F(3, 10), F(6, 10), F(2, 10), F(12, 10)]
    hmap = {
        0: (F(2), 7, 5050625848),
        1: (F(2), 8, 6545774662),
        3: (F(2), 10, 10147691552),
        6: (F(5, 2), 6, 3706504765),
        8: (F(5, 3), 20, 40363132045),
        9: (F(5, 4), 50, 253064404345),
        10: (F(7, 4), 11, 12346587357),
        11: (F(7, 4), 18, 32674532640),
        14: (F(9, 5), 11, 12318763744),
    }
    d_loc = [
        (0, 0, 0, 55, 8507844),
        (0, 1, 0, 38, 8507844),
        (1, 0, 2, 10, 4048966),
        (1, 0, 2, 14, 7211092),
        (1, 1, 2, 1, 11260059),
        (1, 2, 2, 0, 11260059),
        (2, 0, 2, 1, 13596409),
        (2, 0, 2, 6, 5245474),
        (2, 1, 2, 6, 18841883),
        (2, 2, 2, 6, 18841883),
        (2, 3, 2, 3, 18841883),
        (3, 1, 2, 1, 5118201),
        (3, 2, 2, 6, 5118201),
        (3, 3, 2, 3, 5118201),
        (3, 4, 2, 8, 84597),
        (3, 4, 2, 11, 5033604),
        (4, 2, 2, 6, 18933345),
        (4, 3, 2, 3, 18933345),
        (4, 4, 0, 120, 11303285),
        (4, 4, 2, 9, 7630060),
    ]
    d_glb = [(0, 8507844), (1, 11260059), (2, 18841883), (3, 5118201), (4, 18933345)]
    q9 = 10**9

    def dn9(x: F) -> F:
        return F(_floor_frac(x * q9) - 1, q9)

    def up9(x: F) -> F:
        return F(_ceil_frac(x * q9) + 1, q9)

    vk = [
        (0, 0),
        (0, 1),
        (1, 0),
        (1, 1),
        (1, 2),
        (2, 0),
        (2, 1),
        (2, 2),
        (2, 3),
        (3, 1),
        (3, 2),
        (3, 3),
        (3, 4),
        (4, 2),
        (4, 3),
        (4, 4),
    ]
    vi = {k: 10 + i for i, k in enumerate(vk)}
    nv = 10 + len(vk)
    c_min = [F(1)] * 5 + [F(0)] * (nv - 5)
    ya = [F(0)] * nv
    yb = F(0)
    for win, stg, kind, idx, wt in d_loc:
        y = F(wt, 10**8)
        row = [F(0)] * nv
        if kind == 0:
            z = F(idx)
            row[vi[(win, stg)]] = dn9(F(1))
            row[stg] = dn9(-_log2_iv(z, 64)[1])
            rhs = up9(d_stg[stg] * _log2_iv(1 + 1 / z, 64)[1])
        else:
            kf, zi, l8 = hmap[idx]
            z = F(zi)
            zl, zh = _log2_iv(z, 64)
            row[vi[(win, stg)]] = dn9(F(1))
            row[stg] = dn9(-zh)
            row[5 + win] = dn9(-a_hi * d_stg[stg] * (1 - 1 / kf))
            rhs = up9(
                d_stg[stg] * (_log2_iv(F(l8, 10**8), 64)[1] / 2 - zl + F(1, 10**8))
            )
        for j in range(nv):
            ya[j] += y * row[j]
        yb += y * rhs
    c_lo = F(1) + F(9999, 10**6) + 3 * (d85_lo - t85_hi)
    win_defs = [
        (F(0), F(1), [0, 1]),
        (F(0), F(16, 10), [0, 1, 2]),
        (F(0), F(18, 10), [0, 1, 2, 3]),
        (F(7, 10), F(3), [1, 2, 3, 4]),
        (F(1), F(3), [2, 3, 4]),
    ]
    for win, wt in d_glb:
        y = F(wt, 10**8)
        wa, wb, stgs = win_defs[win]
        row = [F(0)] * nv
        for s in range(5):
            row[s] = dn9(t85_lo)
        for s in stgs:
            row[vi[(win, s)]] = dn9(F(-1))
        if win == 0:
            row[5] = dn9(F(4))
        else:
            ae = wa - (F(165, 10000) if wa == 1 else F(0))
            row[5 + win] = dn9(2 * (wb - 1 - a_hi * ae))
            if wa > 0:
                row[5] = dn9(F(-1))
        for j in range(nv):
            ya[j] += y * row[j]
        yb += y * up9(-c_lo)
    m_lb = -yb + sum(8 * min(F(0), c_min[j] + ya[j]) for j in range(nv))
    _require(
        m_lb == F(2563995972821513, 50000000000000000)
        and m_lb > 3 - F(467365, 10**5) / a_lo,
        f'm_lb={m_lb}',
    )
    _require(
        all(16 * (1 + F(z, 81)) < 1 + z for z in (55, 38))
        and _h2_iv(F(165, 10000), 64)[1] < c_lo + t85_lo * F(165, 10000),
        'high aux',
    )

    k_hi = [F(0), F(165, 100), F(3)]
    r_hi_v = [F(970, 1000), F(987, 1000)]
    ahl = F(15849625007, 10**10)
    ords_hi = [
        (F(0), (F(97195, 10**6), F(50041, 10**6))),
        (F(64, 1000), (F(146393, 10**6), F(100082, 10**6))),
        (F(1264, 10000), (F(194360, 10**6), F(100082, 10**6))),
    ]
    for lv, (o0, o1) in ords_hi:
        for ri, ov in zip(r_hi_v, (o0, o1)):
            hl = _h2_iv(ri, 64)[0]
            _require(ov <= min(hl, (hl + lv * ahl * ri) / 2), 'high obstruction ord')
    h1v = F(1) + k_hi[1] * (ahl * r_hi_v[0] - 1)

    def g_hi_fn(lv: F, o0: F, o1: F, pi: int, pj: int) -> tuple[F, F, F]:
        slh = ahl * r_hi_v[pi] - 1
        hb = F(1) if pi == 0 else h1v - k_hi[1] * slh
        f0, f1 = o0 - 2 * lv, o1 - 2 * lv
        if pi == pj:
            fi_v = f0 if pi == 0 else f1
            return 2 * lv * hb, 2 * lv * slh - fi_v, fi_v
        return 2 * lv * hb + k_hi[1] * (f0 - f1), 2 * lv * slh - f0, f1

    c_min_hi: F | None = None
    for pi, pj, verts in [
        (0, 0, [(F(0), F(0)), (F(0), k_hi[1]), (k_hi[1], k_hi[1])]),
        (1, 1, [(k_hi[1], k_hi[1]), (k_hi[1], k_hi[2]), (k_hi[2], k_hi[2])]),
        (
            0,
            1,
            [(F(0), k_hi[1]), (F(0), k_hi[2]), (k_hi[1], k_hi[2]), (k_hi[1], k_hi[1])],
        ),
    ]:
        fns = [g_hi_fn(lv, o0, o1, pi, pj) for lv, (o0, o1) in ords_hi]

        def em(s_v: F, e_v: F, fns_loc: list[tuple[F, F, F]] = fns) -> F:
            return max(c0 + cs * s_v + ce * e_v for c0, cs, ce in fns_loc)

        cand = [em(s_v, e_v) for s_v, e_v in verts]
        for ei in range(len(verts)):
            s1, e1 = verts[ei]
            s2, e2 = verts[(ei + 1) % len(verts)]
            ds, de = s2 - s1, e2 - e1
            for a_i in range(3):
                for b_i in range(a_i + 1, 3):
                    den = (fns[a_i][1] - fns[b_i][1]) * ds + (
                        fns[a_i][2] - fns[b_i][2]
                    ) * de
                    if den:
                        t = (
                            -(
                                (fns[a_i][0] - fns[b_i][0])
                                + (fns[a_i][1] - fns[b_i][1]) * s1
                                + (fns[a_i][2] - fns[b_i][2]) * e1
                            )
                            / den
                        )
                        if 0 <= t <= 1:
                            cand.append(em(s1 + t * ds, e1 + t * de))
        a11, a12, b1 = (
            fns[0][1] - fns[1][1],
            fns[0][2] - fns[1][2],
            fns[1][0] - fns[0][0],
        )
        a21, a22, b2 = (
            fns[0][1] - fns[2][1],
            fns[0][2] - fns[2][2],
            fns[2][0] - fns[0][0],
        )
        det = a11 * a22 - a12 * a21
        if det:
            sv, ev = (b1 * a22 - a12 * b2) / det, (a11 * b2 - b1 * a21) / det
            if (
                min(x for x, _ in verts) <= sv <= max(x for x, _ in verts)
                and min(y for _, y in verts) <= ev <= max(y for _, y in verts)
                and sv <= ev
            ):
                cand.append(em(sv, ev))
        mv = min(cand)
        if c_min_hi is None or mv < c_min_hi:
            c_min_hi = mv
    _require(c_min_hi == F(1813599021229843759, 11530542506790000000), 'c_min_hi')
    _require(
        hashlib.sha256(
            f'{c_min_hi.numerator}/{c_min_hi.denominator}\n'.encode()
        ).hexdigest()
        == '3a5fbd049509b3470df9f5ce2d458a21ca5561814829f779a3973880bbed512b',
        'high obstruction SHA',
    )
    c.check(
        'clause_e_anchored_85_cutoffs_and_obstructions',
        True,
        detail='37 S_1.71 intercepts, 25/25 chronological LP duals <= 9769082/10^9, 0.78 restricted, high dual, & obstructions',
    )


def _check_clause_f2(c: Checker) -> None:
    _require(
        int(_mp.floor(_iv_lo(DELTA_NU1 * 10**12))) == 21924506615
        and int(_mp.floor(_iv_hi(DELTA_NU1 * 10**12))) == 21924506615,
        'Delta nu_1',
    )
    _require(
        int(_mp.floor(_iv_lo(DELTA_NU2 * 10**12))) == 19718945623
        and int(_mp.floor(_iv_hi(DELTA_NU2 * 10**12))) == 19718945623,
        'Delta nu_2',
    )
    _require(
        int(_mp.floor(_iv_lo(DELTA_NU3 * 10**12))) == 18877795623
        and int(_mp.floor(_iv_hi(DELTA_NU3 * 10**12))) == 18877795623,
        'Delta nu_3',
    )
    c615 = iv.mpf(615) / 1000
    sp = []
    for tn, td in ((1, 1), (5, 4), (3, 2), (167, 100)):
        th = iv.mpf(tn) / td
        for dv in (DELTA_NU1, DELTA_NU2, DELTA_NU3):
            d_iv = (
                1
                + 2 * DSTAR_IV
                + dv
                - 2 * TSTAR_IV
                + (TSTAR_IV - c615) * max(iv.mpf(0), 2 - (1 + th) / ALPHA_IV)
            )
            a_i = int(_mp.floor(_iv_lo(d_iv * 10**8)))
            b_i = int(_mp.floor(_iv_hi(d_iv * 10**8)))
            _require(a_i == b_i, 'sparse cutoff ambiguous')
            sp.append(a_i)
    sha_sp = hashlib.sha256(','.join(map(str, sp)).encode()).hexdigest()
    c.check(
        'clause_f2_critical_shell_gap_and_12_sparse_cutoffs',
        sha_sp == '747cf08e9e4c19ef7ef94f2878f93aa088ebfa846a7af5b92bd5523197a02d37',
        detail='exact Delta(nu_1..3) = 2(1 - H_2(1/alpha)) + nu - 1 & 12 sparse interior cutoffs',
    )


def _check_clause_g(c: Checker) -> None:
    t17 = iv.log(iv.mpf(17) / 16) / iv.log(2)
    d17 = iv.log(iv.mpf(33) / 32) / iv.log(2)

    def p_iv_fn(w: Any) -> Any:
        return iv.log(1 + iv.power(2, w)) / iv.log(2)

    def cs_fn(s: Any, w: Any) -> Any:
        v1 = p_iv_fn(w)
        v2 = s + p_iv_fn(w - s * ALPHA_IV)
        return iv.mpf([max(_iv_lo(v1), _iv_lo(v2)), max(_iv_hi(v1), _iv_hi(v2))])

    def run_pl(u0: Any, slist: list[Any]) -> list[tuple[Any, Any]]:
        us = [u0]
        for s in slist:
            us.append((1 + 1 / s) * us[-1])
        um = us[-1]
        pls = [(iv.mpf(1), p_iv_fn(um) - 1), (p_iv_fn(um) - um, um)]
        for i in range(len(slist) - 1, -1, -1):
            ui, s = us[i], slist[i]
            pls = [(iv.mpf(1), p_iv_fn(ui) - 1)] + [
                (
                    (cs_fn(s, (1 + s) * ui + s * a_v * ALPHA_IV) - s * b_v) / (1 + s),
                    s * b_v / (1 + s),
                )
                for a_v, b_v in pls
            ]
        return pls

    k6_rows = [
        (22, 40, 7212, 26679, 12593, 7790, -29098),
        (40, 50, 6650, 22995, 12372, 7724, -13214),
        (50, 60, 5977, 18703, 12146, 7656, -3382),
        (60, 70, 5453, 15726, 11987, 7608, -1188),
        (70, 75, 4217, 12368, 9944, 6514, 3409),
        (75, 78, 1050, 1657, 9742, 6445, 93),
    ]
    _require(
        hashlib.sha256(
            ';'.join(
                f'{lo_b},{hi_b},{u},{s0},{s1},{s2}'
                for lo_b, hi_b, u, s0, s1, s2, _ in k6_rows
            ).encode()
        ).hexdigest()
        == 'bb8bb821a810c9f12647981c060eaca00f2698d696c8ad04d00af3ff7e695b83',
        'K=6 params SHA',
    )
    for l1, h1, u4, s0, s1, s2, tgt in k6_rows:
        lv, hv, u0 = iv.mpf(l1) / 100, iv.mpf(h1) / 100, iv.mpf(u4) / 10000
        sv0, sv1, sv2 = iv.mpf(s0) / 10000, iv.mpf(s1) / 10000, iv.mpf(s2) / 10000
        spl = run_pl((1 + 1 / sv0) * u0, [sv1, sv2])
        worst = _mp.mpf('-1e9')
        for a_v, b_v in spl:
            w = (1 + sv0) * u0 + sv0 * a_v * ALPHA_IV
            bv = min(
                _iv_hi(
                    (
                        5 * sv0 * b_v
                        + cs_fn(sv0, vc)
                        + max(_iv_hi((w - vc) * lv), _iv_hi((w - vc) * hv))
                    )
                    / (1 + sv0)
                )
                for vc in [w] + [iv.mpf(j) / 100 for j in range(-400, 1001)]
            )
            if bv > worst:
                worst = bv
        sub = 1 + 6 * d17 + (u0 - t17) * (5 + iv.mpf(3255) / 1000) / ALPHA_IV
        _require(int(_mp.ceil((worst - _iv_lo(sub)) * 10**6)) <= tgt, f'K=6 band {l1}')
    for rb in (iv.mpf(22) / 100, iv.mpf(78) / 100):
        hr = -(rb * iv.log(rb) + (1 - rb) * iv.log(1 - rb)) / iv.log(2)
        _require(
            _iv_hi(hr + (5 + rb) * t17 - 1 - 6 * d17) < _mp.mpf(1) / 256,
            'K=6 outside [0.22,0.78]',
        )
    c615 = iv.mpf(615) / 1000
    _require(
        _iv_hi(
            6 * c615 - 1 - 6 * d17 - (c615 - t17) * (5 + iv.mpf(2270) / 1000) / ALPHA_IV
        )
        < _mp.mpf(389656) / 10**8,
        'K=6 sparse',
    )
    ms = iv.mpf(22769) / 10000
    lsm = ms / 1000 + 6 * c615 - 1 - 6 * d17 - (c615 - t17) * (5 + ms) / ALPHA_IV
    _require(
        _mp.mpf(3876868339) / 10**12 < _iv_lo(lsm)
        and _iv_hi(lsm) < _mp.mpf(3876868340) / 10**12,
        'K=6 smooth',
    )
    kap = iv.log(iv.mpf(20) / 17) / (iv.log(2) * ALPHA_IV)
    ft_pl = run_pl(
        t17,
        [
            iv.mpf(v) / 10**6
            for v in (1058437, 1137139, 1257067, 1314086, 795002, 502852, 698811, 94422)
        ],
    )
    mx_ft = max(
        _iv_hi(iv.mpf(46443) / 10**5 * (a_v - kap) + 5 * b_v) for a_v, b_v in ft_pl
    )
    _require(
        all(_iv_lo(a_v - kap) > _mp.mpf(706) / 1000 for a_v, _ in ft_pl)
        and mx_ft < _mp.mpf('0.76571750077007472'),
        'K=6 fixed-time',
    )
    _require(
        mx_ft
        + _iv_hi(iv.log(iv.mpf(14186755) / 10**7) / iv.log(2))
        - 1
        - 6 * _iv_lo(d17)
        < _mp.mpf(3897418) / 10**9,
        'K=6 fixed-time loss',
    )
    lam_a = t17 / ALPHA_IV
    _require(
        _iv_hi(
            (iv.mpf(5507175) / 10**6 - 1) * lam_a
            + (6 - iv.mpf(5507175) / 10**6) * t17 / 2
            - 6 * d17
        )
        < _mp.mpf(3906248536) / 10**12,
        'absorption 5.507175',
    )
    _require(
        _iv_hi((iv.mpf(589772) / 10**5 - 1) * lam_a - 6 * d17)
        < _mp.mpf(3905720314) / 10**12,
        'absorption 5.89772',
    )

    # Exhaustive q = 7 signed/Z[1/5] fiber transfer + explicit d = -1, 5 cycles
    def step(x: int, d_c: int) -> int:
        return (3 * x + d_c) >> 1 if (x & 1) else (x >> 1)

    _require(step(1, -1) == 1, 'T_-1(1)=1 fixed point')
    cyc_m1 = [5, 7, 10]
    _require(
        all(step(cyc_m1[i], -1) == cyc_m1[(i + 1) % 3] for i in range(3)), 'd=-1 cycle'
    )
    cyc_5 = [19, 31, 49, 76, 38]
    _require(
        all(step(cyc_5[i], 5) == cyc_5[(i + 1) % 5] for i in range(5)), 'd=5 cycle'
    )

    m3 = 2187
    vecs: dict[int, list[list[int]]] = {}
    for d_c in (-1, 1, 5):
        dp = [[1] for _ in range(m3)]
        for _ in range(7):
            ndp = [[0] * (len(dp[0]) + 1) for _ in range(m3)]
            for y in range(m3):
                e_v = dp[(2 * y) % m3]
                for k_i, v in enumerate(e_v):
                    ndp[y][k_i + 1] += v
                if (2 * y - d_c) % 3 == 0:
                    o_v = dp[((2 * y - d_c) // 3) % m3]
                    for k_i, v in enumerate(o_v):
                        ndp[y][k_i] += v
            dp = ndp
        vecs[d_c] = dp
    inv5 = pow(5, -1, m3)
    for y in range(m3):
        _require(
            vecs[-1][y] == vecs[1][(-y) % m3]
            and vecs[5][y] == vecs[1][(y * inv5) % m3],
            'q=7 transfer',
        )
    bs = bytearray()
    for d_c in (-1, 1, 5):
        for y in range(m3):
            bs.extend(vecs[d_c][y])
    for y in range(m3):
        bs.extend(vecs[1][(y * inv5) % m3])
    q7_sha = hashlib.sha256(bytes(bs)).hexdigest()
    c.check(
        'clause_g_k6_ranked_renewal_absorption_and_q7_transfer',
        q7_sha == 'b66fd873b86d214506c551914ee5a83e444ef6499c3f5712dff79705e933ddfa',
        detail='y>=B^3.255 (6 bands), sparse/smooth, |T^L|<=B^0.46443 hypothesis, absorption, & q=7 transfer',
    )


def _check_full_grids(c: Checker, rows_144: list[tuple[int, int, int, int]]) -> None:
    # 1. Clause (d): moving-cut 0.265515 (N=2048) & real-order 0.21225 wall (m=8192)
    u0, n_g, p0 = 10**7, 2048, 800
    a_l, a_h = _lg_lo_mp(F(3), u0) - 1, _lg_hi_mp(F(3), u0) + 1
    t_p, d_m = _lg_hi_mp(F(8, 5), u0) + 1, _lg_lo_mp(F(13, 10), u0) - 1
    hc, olc, wlc, whc, gc = [0] * n_g, [0] * n_g, [0] * n_g, [0] * n_g, [0] * n_g
    for i in range(n_g):
        ep = (
            F(i + 1, n_g)
            if i + 1 <= n_g // 2
            else (F(i, n_g) if i >= n_g // 2 else F(1, 2))
        )
        hc[i] = (
            0
            if (ep == 0 or ep == 1)
            else (
                u0 + 1
                if ep == F(1, 2)
                else int(_mp.ceil(_iv_hi(_h2_iv_mp(ep) * u0))) + 1
            )
        )
        ol = min(u0, (2 * a_l * i) // n_g)
        cl = max(u0, (a_l * i) // n_g)
        oh = min(u0, _ceil_div(2 * a_h * (i + 1), n_g))
        ch = max(u0, _ceil_div(a_h * (i + 1), n_g))
        olc[i], wlc[i], whc[i], gc[i] = (
            ol,
            (ol * cl) // u0,
            _ceil_div(oh * ch, u0),
            max(0, u0 - (a_l * i) // n_g),
        )
    t4 = [
        (2, 1, F(7, 25), 60726752),
        (5, 2, F(33, 100), 53140406),
        (3, 1, F(9, 25), 48906390),
        (4, 1, F(2, 5), 44164118),
    ]
    vb = [
        [hc[i] for i in range(n_g)],
        [hc[i] - (olc[i] * hc[i]) // (2 * u0) for i in range(n_g)],
    ]
    wb = [[0] * n_g, list(whc)]
    for a_k, b_k, y, lam in t4:
        iu = -(_lg_lo_mp(y, u0) - 1)
        ju = (_lg_hi_mp(y / (1 - y), u0) + 1) + _ceil_div(
            _lg_hi_mp(F(lam, 10**8), u0) + 1, 2
        )
        vr, wr = [], []
        for i in range(n_g):
            s_v = min(
                iu + _ceil_div(ju * (i if ju < 0 else i + 1), n_g) + 2,
                _ceil_div((a_k + b_k) * hc[i], 2 * a_k),
            )
            vr.append(
                max(
                    hc[i] - (olc[i] * max(0, hc[i] - s_v)) // u0,
                    hc[i] - (wlc[i] * (a_k - b_k)) // (2 * a_k),
                )
            )
            wr.append(_ceil_div(whc[i] * (a_k - b_k), a_k))
        vb.append(vr)
        wb.append(wr)
    bs = [60, 65, 68, 70, 72, 74, 76, 78, 80, 82, 85, 90, 95, 99]
    q40 = 1 << 40
    kpr: dict[int, int] = {}
    for b in bs:
        gam = 100 - b
        rhs = (q40**gam) * (8**100)
        d5 = 5**100
        lo, hi = 0, q40 * (1 << min(100, 1000 // gam + 10))
        while lo < hi:
            mid = (lo + hi) // 2
            if (mid**gam) * d5 >= rhs:
                hi = mid
            else:
                lo = mid + 1
        kpr[b] = _ceil_div(gam * (_lg_hi_mp(F(q40 + lo, q40), u0) + 1), 100)
    t0 = _ceil_div(2 * u0 * t_p, a_l)
    jl = [(2 * u0 * u0 * n_g) // (a_h * (j + 1)) for j in range(n_g)]
    jh = [_ceil_div(2 * u0 * u0 * n_g, a_l * max(1, j)) for j in range(n_g)]
    mx_mc = 0
    for l_i in range(400):
        psi = [
            min(vb[bi][i] + _ceil_div((l_i + 1) * wb[bi][i], p0) for bi in range(6))
            for i in range(n_g)
        ]
        best_j = [10**18] * n_g
        for b in bs:
            gam = 100 - b
            vals = [_ceil_div(b * psi[i] + gam * gc[i], 100) for i in range(n_g)]
            kn = (
                [vals[0]]
                + [
                    vals[i - 1] if vals[i - 1] >= vals[i] else vals[i]
                    for i in range(1, n_g)
                ]
                + [vals[-1]]
            )
            hx, hy = [], []
            for xi, yi in enumerate(kn):
                while len(hx) >= 2 and (hx[-1] - hx[-2]) * (yi - hy[-1]) >= (
                    hy[-1] - hy[-2]
                ) * (xi - hx[-1]):
                    hx.pop()
                    hy.pop()
                hx.append(xi)
                hy.append(yi)
            hev = [0] * (n_g + 1)
            seg = 0
            for xi in range(n_g // 2, n_g + 1):
                while seg + 1 < len(hx) and hx[seg + 1] < xi:
                    seg += 1
                hev[xi] = hy[seg] + _ceil_div(
                    (hy[seg + 1] - hy[seg]) * (xi - hx[seg]), hx[seg + 1] - hx[seg]
                )
            d0p = (2 * b * l_i * u0) // (100 * p0)
            kp = kpr[b]
            bc = t0 + d0p + 3 * kp - u0 - 3 * d_m
            for j in range(n_g // 2, n_g):
                cp = max(hev[j], hev[j + 1]) - d0p - kp
                tot = bc + _ceil_div(cp * (jh[j] if cp >= 0 else jl[j]), u0)
                if tot < best_j[j]:
                    best_j[j] = tot
        mx_mc = max(mx_mc, max(best_j[n_g // 2 :]))
    _require(mx_mc == 2655144, f'moving cut {mx_mc}')

    rs_ro = [
        F(v, 10**6) for v in (816767, 740567, 717984, 694094, 729431, 807203, 888000)
    ]
    q8, m8 = 10**8, 8192
    xs = sorted(set([F(j, 200) for j in range(201)] + rs_ro))
    hm = {
        x: (
            0
            if (x == 0 or x == 1)
            else _floor_frac(
                -x * (_lg_lo_mp(x, q8) + 1) - (1 - x) * (_lg_lo_mp(1 - x, q8) + 1)
            )
        )
        for x in xs
    }
    ls_ro = [40, 59, 62, 65, 71, 72, 77, 83, 89]
    psi_ro = [[10**18] * 9 for _ in range(7)]

    def uch(pts: list[tuple[F, int]]) -> list[tuple[F, int]]:
        h: list[tuple[F, int]] = []
        for x, y in pts:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (y - h[-1][1]) >= (
                h[-1][1] - h[-2][1]
            ) * (x - h[-1][0]):
                h.pop()
            h.append((x, y))
        return h

    def evf(h: list[tuple[F, int]], x: F) -> int:
        lo, hi = 0, len(h) - 2
        while lo < hi:
            mid = (lo + hi) // 2
            if h[mid + 1][0] < x:
                lo = mid + 1
            else:
                hi = mid
        x1, y1 = h[lo]
        x2, y2 = h[lo + 1]
        return (
            y1
            if x == x1
            else (y2 if x == x2 else _floor_frac(y1 + (y2 - y1) * (x - x1) / (x2 - x1)))
        )

    for j in range(1, m8 + 1):
        b2s = _ceil_div(q8 * j, 2 * m8)
        p2, p3 = [], []
        for x in xs:
            hx = hm[x]
            c_v = max(hx // 2, (hx * (m8 - j)) // m8)
            p2.append((x, max(c_v, hx - b2s)))
            p3.append((x, max(c_v, hx - _ceil_frac(F(158496251) * x * j / (2 * m8)))))
        h2, h3 = uch(p2), uch(p3)
        for i, r in enumerate(rs_ro):
            sij = min(evf(h2, r), evf(h3, r), (hm[r] * (2 * m8 - j)) // (2 * m8))
            for li, lv in enumerate(ls_ro):
                v = sij + _floor_frac(F(lv * 158496250) * r * (j - 1) / (200 * m8))
                if v < psi_ro[i][li]:
                    psi_ro[i][li] = v
    _require(
        hashlib.sha256(
            ('\n'.join(','.join(map(str, r)) for r in psi_ro) + '\n').encode()
        ).hexdigest()
        == 'aa05859330bdce2302f7135fa20b5c079fcbd9ac79e1523ea9f1ecd4f0c83a3d',
        'real-order wall SHA',
    )
    c.check(
        'full_clause_d_moving_cut_and_real_order_wall',
        True,
        detail='2655144/10^7 < 0.265515 & real-order wall > 0.21225',
    )

    # 2. Clause (e) / (a): prefix renewal at theta=0.737 and K=3.50/3.52
    q_p, n_p = 10**8, 10000
    a_l8, a_h8 = _lg_lo_mp(F(3), q_p) - 1, _lg_hi_mp(F(3), q_p) + 1
    gen_ks: list[F | None] = [
        F(k) for k in (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 20, 24, 32, 48, 64)
    ] + [None]
    x_arr = np.arange(n_p, dtype=np.int64)
    y_arr = x_arr + 1
    hc_p = np.array(
        [
            0
            if i == 0
            else (
                q_p + 1
                if i == n_p // 2 - 1 or i == n_p // 2
                else int(
                    _mp.ceil(
                        _iv_hi(
                            _h2_iv_mp(F(i + 1 if i + 1 <= n_p // 2 else i, n_p)) * q_p
                        )
                    )
                )
                + 1
            )
            for i in range(n_p)
        ],
        dtype=np.int64,
    )
    ol_p = np.minimum(q_p, (2 * a_l8 * x_arr) // n_p)
    oh_p = np.minimum(q_p, -((-(2 * a_h8 * y_arr)) // n_p))
    ch_p = np.maximum(q_p, -((-(a_h8 * y_arr)) // n_p))
    coh_p = -((-(oh_p * ch_p)) // q_p)
    c_up = np.maximum(0, q_p - (a_l8 * x_arr) // n_p)
    c_lo = np.maximum(0, q_p - (-((-(a_h8 * y_arr)) // n_p)))
    w_up = np.maximum(0, -((-(a_h8 * y_arr)) // n_p) - q_p)
    p_ends = [
        0,
        50,
        100,
        200,
        250,
        300,
        340,
        370,
        390,
        410,
        430,
        440,
        450,
        460,
        470,
        475,
        480,
        485,
        490,
        495,
        500,
        510,
        520,
        540,
        570,
        620,
        720,
        2000,
    ]
    p_bands = [(p_ends[i], p_ends[i + 1]) for i in range(len(p_ends) - 1)]

    def run_14(tern11: list[int], mode: str) -> None:
        sp: dict[F, list[tuple[int, int]]] = {}

        def add_b(kf: F, u: int, v: int, pv: int, pd: int) -> None:
            lam = F(pv, pd * v * v)
            sp.setdefault(kf, []).append(
                (
                    int(
                        _mp.ceil(
                            (_iv_hi(_lg_iv_mp(lam)) / 2 + _mp.mpf(1) / 10**8) * q_p
                        )
                    )
                    + 1,
                    int(_mp.ceil(_iv_hi(-_lg_iv_mp(F(u, v))) * q_p)) + 1,
                )
            )

        for k, u, v, pn in rows_144:
            add_b(F(k), u, v, pn, 10**8)
        for k, u, v, p6 in [
            (2, 13, 10, 374060181),
            (6, 19, 10, 472141384),
            (32, 13, 10, 270300009),
        ]:
            add_b(F(k), u, v, p6, 10**6)
        for (kt, yt), l8 in zip(
            [
                (2, F(34, 100)),
                (2, F(36, 100)),
                (2, F(38, 100)),
                (2, F(42, 100)),
                (3, F(36, 100)),
                (3, F(375, 1000)),
                (3, F(39, 100)),
                (3, F(42, 100)),
                (4, F(40, 100)),
                (4, F(41, 100)),
                (4, F(42, 100)),
            ],
            tern11,
        ):
            sp.setdefault(F(kt), []).append(
                (
                    int(_mp.ceil((_iv_hi(-_lg_iv_mp(yt)) + _mp.mpf(1) / 10**8) * q_p))
                    + 1,
                    int(
                        _mp.ceil(
                            _iv_hi(
                                _lg_iv_mp(yt / (1 - yt)) + _lg_iv_mp(F(l8, 10**8)) / 2
                            )
                            * q_p
                        )
                    )
                    + 1,
                )
            )
        no = len(gen_ks)
        vm = np.empty((no, n_p), dtype=np.int64)
        wm = np.empty((no, n_p), dtype=np.int64)
        for oi, kf in enumerate(gen_ks):
            if kf is None:
                s_a = -((-hc_p) // 2)
                vm[oi] = hc_p - (ol_p * (hc_p - s_a)) // q_p
                wm[oi] = coh_p
            elif kf == 1:
                vm[oi] = hc_p
                wm[oi] = 0
            else:
                a_k, b_k = kf.numerator, kf.denominator
                s_a = -((-((a_k + b_k) * hc_p)) // (2 * a_k))
                for bu, mu in sp.get(kf, []):
                    s_a = np.minimum(
                        s_a, bu + (-((-np.maximum(x_arr * mu, y_arr * mu)) // n_p))
                    )
                vm[oi] = hc_p - (ol_p * np.maximum(0, hc_p - s_a)) // q_p
                wm[oi] = -((-((a_k - b_k) * coh_p)) // a_k)

        @lru_cache(None)
        def vfb(gi: int) -> Any:
            b = np.full(n_p, 10**18, dtype=np.int64)
            for oi in range(no):
                b = np.where(wm[oi] <= gi, np.minimum(b, vm[oi]), b)
            for o1 in range(no):
                w1, v1 = wm[o1], vm[o1]
                for o2 in range(o1 + 1, no):
                    w2, v2 = wm[o2], vm[o2]
                    m1 = (w1 < gi) & (w2 > gi)
                    if np.any(m1):
                        b[m1] = np.minimum(
                            b[m1],
                            v1[m1]
                            + (
                                -(
                                    (-((v2[m1] - v1[m1]) * (gi - w1[m1])))
                                    // (w2[m1] - w1[m1])
                                )
                            ),
                        )
                    m2 = (w2 < gi) & (w1 > gi)
                    if np.any(m2):
                        b[m2] = np.minimum(
                            b[m2],
                            v2[m2]
                            + (
                                -(
                                    (-((v1[m2] - v2[m2]) * (gi - w2[m2])))
                                    // (w1[m2] - w2[m2])
                                )
                            ),
                        )
            return b

        rc = hc_p.copy()
        for jp in (145, 165, 175, 185, 190, 193, 195, 197, 200):
            vj = vfb((q_p * (2 * jp - 200)) // jp) + 1
            rc = np.where(
                jp * c_up <= 100 * q_p, np.minimum(rc, -((-(jp * vj)) // 100)), rc
            )
        f0c = w_up - (c_lo * (q_p - rc)) // q_p

        @lru_cache(None)
        def get_vs(j100: int) -> tuple[list[Any], Any]:
            gj = (q_p * (2 * j100 - 200)) // j100
            vj = vfb(gj)
            vs = [
                np.minimum(
                    vj,
                    np.min(
                        vm + (-((-np.maximum(lp * (wm - gj), hp * (wm - gj))) // 1000)),
                        axis=0,
                    ),
                )
                for lp, hp in p_bands
            ]
            return vs, w_up + (-((-(18 * (c_up - (100 * q_p) // j100))) // 100))

        @lru_cache(None)
        def get_cs(j100: int, s100: int, fi: int) -> list[Any]:
            vs, f1 = get_vs(j100)
            fc = f0c if fi == 0 else f1
            out = []
            for vst in vs:
                yc = vst + (-((-(s100 * fc)) // 100))
                kn = np.empty(n_p + 1, dtype=np.int64)
                kn[0] = yc[0]
                kn[1:n_p] = np.maximum(yc[:-1], yc[1:])
                kn[n_p] = yc[-1]
                hx, hy = [], []
                for xi, yi in enumerate(kn.tolist()):
                    while len(hx) >= 2 and (hx[-1] - hx[-2]) * (yi - hy[-1]) >= (
                        hy[-1] - hy[-2]
                    ) * (xi - hx[-1]):
                        hx.pop()
                        hy.pop()
                    hx.append(xi)
                    hy.append(yi)
                ev = [0] * (n_p + 1)
                seg = 0
                for xi in range(n_p + 1):
                    while seg + 1 < len(hx) and hx[seg + 1] < xi:
                        seg += 1
                    ev[xi] = (
                        hy[seg]
                        if xi == hx[seg]
                        else hy[seg]
                        + _ceil_div(
                            (hy[seg + 1] - hy[seg]) * (xi - hx[seg]),
                            hx[seg + 1] - hx[seg],
                        )
                    )
                enp = np.array(ev, dtype=np.int64)
                out.append(np.maximum(enp[:-1], enp[1:]))
            return out

        def de_j(j100: int, uiv: Any) -> int:
            if j100 == 100:
                return 0
            uu = int(_mp.ceil(_iv_hi(uiv) * q_p)) + 1
            dl = (
                int(
                    _mp.floor(
                        _iv_lo(iv.log((1 + iv.power(2, uiv)) / 2) / iv.log(2)) * q_p
                    )
                )
                - 1
            )
            return max(
                0,
                -(
                    (
                        -(
                            j100
                            * (
                                int(
                                    np.max(
                                        vfb((q_p * (2 * j100 - 200)) // j100)
                                        + (-((-(y_arr * uu)) // n_p))
                                    )
                                )
                                + 1
                                - dl
                            )
                        )
                    )
                    // 100
                )
                - q_p,
            )

        def solve(
            k100: int,
            j100: int,
            tps: list[Any],
            sls: list[int],
            chs: list[tuple[int, int]],
            adj: Any = None,
        ) -> Any:
            m100 = k100 - j100
            z0 = q_p + (j100 * ((a_l8 * x_arr) // n_p - q_p)) // 100
            nb = len(p_bands)
            best = [
                [np.full(n_p, 10**18, dtype=np.int64) for _ in range(nb)]
                for _ in range(2)
            ]
            for tp in tps:
                tpu = int(_mp.ceil(_iv_hi(tp) * q_p)) + 1
                ad = 0 if adj is None else adj(tp)
                for s100 in sls:
                    uiv = (1 + iv.mpf(100) / s100) * tp
                    uu = int(_mp.ceil(_iv_hi(uiv) * q_p)) + 1
                    du = iv.log((1 + iv.power(2, uiv)) / 2) / iv.log(2)
                    duu, dul = (
                        int(_mp.ceil(_iv_hi(du) * q_p)) + 1,
                        int(_mp.floor(_iv_lo(du) * q_p)) - 1,
                    )
                    el = []
                    for j_c, inj in chs:
                        ej = de_j(j_c, uiv)
                        if inj > 0:
                            ai = solve(
                                j_c,
                                inj,
                                [uiv],
                                [10, 16, 22, 28, 36, 45, 55, 70, 90, 120],
                                [
                                    (jc, 0)
                                    for jc in (
                                        100,
                                        140,
                                        160,
                                        172,
                                        182,
                                        190,
                                        195,
                                        200,
                                        205,
                                        210,
                                    )
                                ],
                            )
                            ej = min(
                                ej, max(0, int(np.max(ai)) - q_p - (j_c * dul) // 100)
                            )
                        el.append((j_c, ej))
                    b0 = np.full(n_p, 10**18, dtype=np.int64)
                    for j_c, ej in el:
                        b0 = np.minimum(
                            b0,
                            -((-(ej * m100)) // j_c)
                            + (
                                -(
                                    (
                                        -(
                                            np.maximum(
                                                0, -((-(m100 * q_p - j_c * z0)) // 100)
                                            )
                                            * max(0, uu - dul - (100 * ej) // j_c)
                                        )
                                    )
                                    // q_p
                                )
                            ),
                        )
                    tm = -((-(j100 * y_arr * tpu)) // (100 * n_p))
                    sr = -((-(s100 * (q_p + (-((-(m100 * duu)) // 100)) + b0))) // 100)
                    for fi in (0, 1):
                        csl = get_cs(j100, s100, fi)
                        for bi in range(nb):
                            best[fi][bi] = np.minimum(
                                best[fi][bi],
                                tm
                                + (
                                    -(
                                        (-(100 * (-((-(j100 * csl[bi])) // 100) + sr)))
                                        // (100 + s100)
                                    )
                                )
                                + 10
                                + ad,
                            )
            out = np.full(n_p, -(10**18), dtype=np.int64)
            for fi in (0, 1):
                for bi in range(nb):
                    out = np.maximum(out, best[fi][bi])
            return out

        if mode == '0.737':
            t85, d85, t17 = (
                _lg_iv_mp(F(8, 5)),
                _lg_iv_mp(F(13, 10)),
                _lg_iv_mp(F(17, 16)),
            )
            tps = [
                iv.mpf(m) / 100 * t17
                for m in (
                    110,
                    140,
                    160,
                    175,
                    190,
                    205,
                    220,
                    235,
                    250,
                    270,
                    295,
                    325,
                    360,
                    400,
                    500,
                    600,
                )
            ]
            bl = solve(
                300,
                192,
                tps,
                [
                    9,
                    13,
                    17,
                    22,
                    27,
                    33,
                    39,
                    46,
                    54,
                    65,
                    77,
                    90,
                    110,
                    130,
                    160,
                    200,
                    300,
                    500,
                    1500,
                ],
                [(j, 0) for j in (100, 140, 160, 172, 182, 190, 195, 200, 205, 210)],
                lambda tp: (
                    int(
                        _mp.ceil(
                            _iv_hi(
                                (t85 - tp) * (iv.mpf(2737) / 1000) / ALPHA_IV
                                - 1
                                - 3 * d85
                            )
                            * q_p
                        )
                    )
                    + 1
                ),
            )
            _require(
                int(np.max(bl[:5417])) <= 997606 and int(np.max(bl[5651:])) <= 999488,
                'prefix renewal 0.737',
            )
        else:
            t17 = _lg_iv_mp(F(17, 16))
            d17l = int(_mp.floor(_iv_lo(_lg_iv_mp(F(33, 32))) * q_p)) - 1
            chs = [
                (j, 0) for j in (100, 140, 160, 172, 182, 190, 195, 200, 205, 210)
            ] + [
                (203, 172),
                (213, 178),
                (220, 185),
                (228, 185),
                (236, 185),
                (245, 185),
                (255, 185),
                (265, 185),
            ]
            for k100, tgt in ((350, 382605), (352, 388598)):
                arr = solve(
                    k100,
                    191,
                    [t17],
                    [13, 18, 24, 30, 36, 41, 47, 53, 60, 68, 77, 90, 110, 135],
                    chs,
                )
                _require(
                    int(np.max(arr)) - q_p - (k100 * d17l) // 100 <= tgt,
                    f'prefix renewal K={k100}',
                )

    run_14(
        [
            58281688,
            58028069,
            57893320,
            57783993,
            48906390,
            48439554,
            48278876,
            48149821,
            44164118,
            44034756,
            43976352,
        ],
        '0.737',
    )
    run_14(
        [
            58553455,
            58198092,
            58009151,
            57878579,
            49194541,
            48680790,
            48440973,
            48316989,
            44390428,
            44172269,
            44068086,
        ],
        '3.52',
    )
    c.check(
        'full_clause_ae_prefix_renewal',
        True,
        detail='prefix renewal at theta=0.737 & K=3.50/3.52',
    )

    # 3. Clause (f): all 6 critical shell cutoffs (N=131072) & 331-int interior wall
    q7, n7, m7 = 10**7, 131072, 4096

    @lru_cache(None)
    def lg_sq40(num: int, den: int) -> tuple[int, int]:
        k = num.bit_length() - den.bit_length()
        a, b = (num, den << k) if k >= 0 else (num << (-k), den)
        if a < b:
            a <<= 1
            k -= 1
        elif a >= 2 * b:
            b <<= 1
            k += 1
        m = (a << 80) // b
        bits = 0
        two81 = 1 << 81
        for _ in range(40):
            m = (m * m) >> 80
            bits <<= 1
            if m >= two81:
                m >>= 1
                bits |= 1
        bi = (k << 40) + bits
        return (bi * q7) >> 40, _ceil_div((bi + 2) * q7, 1 << 40)

    a7l, a7h = lg_sq40(3, 1)
    ia = np.arange(n7, dtype=np.int64)
    ha = np.where(ia + 1 <= n7 // 2, ia + 1, np.where(ia >= n7 // 2, ia, n7 // 2))
    pa = np.clip((m7 * ha + n7 // 2) // n7, 1, m7 - 1)
    lmp = np.array([0] + [lg_sq40(m7, p)[1] for p in range(1, m7)], dtype=np.int64)
    hp = -((-(ha * lmp[pa] + (n7 - ha) * lmp[m7 - pa])) // n7)
    ol7 = np.minimum(q7, (2 * a7l * ia) // n7)
    coh7 = -(
        (
            -(
                np.minimum(q7, -((-(2 * a7h * (ia + 1))) // n7))
                * np.maximum(q7, -((-(a7h * (ia + 1))) // n7))
            )
        )
        // q7
    )

    def b_vw(
        b_rows: list[tuple[int, int, int, int, int]],
        t_rows: list[tuple[int, int, int, int, int]],
    ) -> tuple[Any, Any]:
        ords: list[F | None] = [
            F(1),
            None,
            *sorted({F(r[0], r[1]) for r in b_rows} | {F(r[0], r[1]) for r in t_rows}),
        ]
        vm, wm = (
            np.empty((len(ords), n7), dtype=np.int64),
            np.empty((len(ords), n7), dtype=np.int64),
        )
        for oi, kf in enumerate(ords):
            if kf is None:
                vm[oi] = -((-((q7 - ol7) * hp + ol7 * (-((-hp) // 2)))) // q7)
                wm[oi] = coh7
            elif kf == 1:
                vm[oi] = hp
                wm[oi] = 0
            else:
                a_k, b_k = kf.numerator, kf.denominator
                s_a = -((-((a_k + b_k) * hp)) // (2 * a_k))
                for ra, rb, u, v, p6 in b_rows:
                    if F(ra, rb) == kf:
                        s_a = np.minimum(
                            s_a,
                            (-((-lg_sq40(p6, 10**6 * v * v)[1]) // 2))
                            - (ia * lg_sq40(u, v)[0]) // n7
                            + 1,
                        )
                for ra, rb, yu, yv, l8 in t_rows:
                    if F(ra, rb) == kf:
                        iu = -lg_sq40(yu, yv)[0]
                        ju = lg_sq40(yu, yv - yu)[1] + (
                            -((-lg_sq40(l8, 10**8)[1]) // 2)
                        )
                        s_a = np.minimum(
                            s_a,
                            iu + (-((-((ia if ju < 0 else ia + 1) * ju)) // n7)) + 1,
                        )
                vm[oi] = -((-((q7 - ol7) * hp + ol7 * s_a)) // q7)
                wm[oi] = -((-((a_k - b_k) * coh7)) // a_k)
        return vm, wm

    def cvb(vm: Any, wm: Any, gi: int, pb: tuple[int, int] | None = None) -> Any:
        no = vm.shape[0]
        best = np.full(n7, 10**18, dtype=np.int64)
        for oi in range(no):
            best = np.where(wm[oi] <= gi, np.minimum(best, vm[oi]), best)
        for o1 in range(no):
            w1, v1 = wm[o1], vm[o1]
            for o2 in range(o1 + 1, no):
                w2, v2 = wm[o2], vm[o2]
                m1 = (w1 < gi) & (w2 > gi)
                if np.any(m1):
                    best[m1] = np.minimum(
                        best[m1],
                        v1[m1]
                        + (
                            -(
                                (-((v2[m1] - v1[m1]) * (gi - w1[m1])))
                                // (w2[m1] - w1[m1])
                            )
                        ),
                    )
                m2 = (w2 < gi) & (w1 > gi)
                if np.any(m2):
                    best[m2] = np.minimum(
                        best[m2],
                        v2[m2]
                        + (
                            -(
                                (-((v1[m2] - v2[m2]) * (gi - w2[m2])))
                                // (w1[m2] - w2[m2])
                            )
                        ),
                    )
        if pb is not None:
            dw = wm - gi
            best = np.minimum(
                best,
                np.min(vm + (-((-np.maximum(pb[0] * dw, pb[1] * dw)) // 1000)), axis=0),
            )
        return best

    vl, wl = b_vw(
        [
            (9, 1, 16, 9, 337641056),
            (14, 1, 49, 31, 3363277436),
            (28, 1, 11, 8, 185057232),
            (34, 1, 4, 3, 25008924),
            (3, 1, 13, 4, 185621472),
        ],
        [(3, 1, 3, 8, 48680790)],
    )
    llens = [186, 4, 4, 6]
    lb = [
        [9494300, 8512800],
        [9705800, 9463700, 9212700],
        [10005500, 10128200, 10319600, 9527900],
    ]
    vo1 = [cvb(vl, wl, g) for g in lb[1]]
    vo2 = [cvb(vl, wl, g) for g in lb[2]]
    lp = [0, 390, 408, 422, 435, 446, 460, 480, 500, 1130]
    lrows = [
        (65721, 11426, 22853, 35856, [7087897, 7352749, 4189634, 3780759]),
        (56725, 19801, 23474, 35968, [7087793, 7338861, 4559632, 3811484]),
        (57738, 18968, 23294, 36219, [7104900, 7366740, 4539083, 3826149]),
        (56599, 20678, 22723, 36605, [7128250, 7394218, 4616713, 3841188]),
        (52082, 24856, 23062, 37151, [7156758, 7413707, 4844387, 3898484]),
        (48926, 27691, 23383, 37976, [7202700, 7455767, 5040540, 3981615]),
        (47371, 28770, 23859, 39165, [7271445, 7528204, 5197079, 4101771]),
        (44608, 32099, 23293, 41022, [7379248, 7634218, 5458871, 4269296]),
        (42510, 36845, 20645, 45919, [7665737, 7915430, 5932113, 4714445]),
    ]
    caps_all = []
    lw = [_mp.mpf('-1e9')] * 3
    lth = [iv.mpf(94863) / 10**5, iv.mpf(94006) / 10**5, iv.mpf(93679) / 10**5]
    for bi, (w0, w1, w2, phi5, ec) in enumerate(lrows):
        vo0 = [cvb(vl, wl, g, (lp[bi], lp[bi + 1])) for g in lb[0]]
        pt = -((-((phi5 * 100) * (ia + 1))) // n7)
        gc_row = [
            int(
                np.max(
                    pt
                    + (
                        -(
                            (
                                -(
                                    (w2 * vo2[s])
                                    + (w0 * vo0[s] if s < 2 else 0)
                                    + (w1 * vo1[s] if s < 3 else 0)
                                )
                            )
                            // 100000
                        )
                    )
                )
            )
            for s in range(4)
        ]
        _require(gc_row == ec, f'crit low band {bi}')
        caps_all.append(gc_row)
        hs = sum(iv.mpf(llens[s]) / 100 * iv.mpf(gc_row[s]) / q7 for s in range(4))
        for ti, th in enumerate(lth):
            lw[ti] = max(
                lw[ti],
                _iv_hi(
                    hs
                    - 1
                    - 2 * DSTAR_IV
                    + (TSTAR_IV - iv.mpf(phi5) / 10**5) * (1 + th) / ALPHA_IV
                ),
            )
    _require(
        hashlib.sha256(
            ';'.join(','.join(map(str, cap)) for cap in caps_all).encode()
        ).hexdigest()
        == '28ec9c8ff1c8dd9896226707a714fe0577f2a884bc359048822aab634ddbc294',
        'low caps SHA',
    )
    for wv, tg, bm in zip(
        lw, (21922098589, 19718534804, 18877735087), (DELTA_NU1, DELTA_NU2, DELTA_NU3)
    ):
        _require(int(_mp.ceil(wv * 10**12)) <= tg and wv < _iv_lo(bm), 'crit low loss')

    vh, wh = b_vw(
        [
            (3, 1, 13, 4, 185621472),
            (2, 1, 9, 2, 87882768),
            (2, 1, 6, 1, 37500659),
            (2, 1, 7, 1, 50493394),
            (3, 1, 25, 8, 693434850),
            (4, 1, 21, 8, 505353386),
            (3, 1, 27, 8, 794751515),
            (2, 1, 17, 4, 318006105),
            (5, 2, 7, 2, 54078321),
            (7, 2, 23, 8, 593865570),
            (9, 2, 5, 2, 29004875),
        ],
        [],
    )
    hlens = [155, 15, 9, 7, 7, 7]
    hwts = [1491, 14045, 10097, 18450, 4972, 50945]
    hb = [
        [70967],
        [82344, 82435],
        [89823, 82314, 71402],
        [93228, 91833, 94781, 74147],
        [97632, 97910, 95148, 87742, 75400],
        [102193, 102421, 95606, 98318, 76143, 77423],
    ]
    pht = -((-(14168000 * (ia + 1))) // n7)
    ghc = []
    for s in range(6):
        ws = np.zeros(n7, dtype=np.int64)
        for oi in range(s, 6):
            ws += hwts[oi] * cvb(vh, wh, hb[oi][s] * 100)
        ghc.append(int(np.max(pht + (-((-ws) // 100000)))))
    _require(
        ghc == [15199897, 15165525, 14797640, 14604553, 14345722, 14282476],
        f'hi caps {ghc}',
    )
    hhs = sum(iv.mpf(hlens[s]) / 100 * iv.mpf(ghc[s]) / q7 for s in range(6))
    for th, tg, bm in zip(
        (176299, 176842, 177050),
        (21921560215, 19717935119, 18873820902),
        (DELTA_NU1, DELTA_NU2, DELTA_NU3),
    ):
        lv = (
            hhs
            - 1
            - 2 * DSTAR_IV
            + (TSTAR_IV - iv.mpf(141680) / 10**5) * (1 + iv.mpf(th) / 10**5) / ALPHA_IV
        )
        _require(
            int(_mp.ceil(_iv_hi(lv * 10**12))) <= tg and _iv_hi(lv) < _iv_lo(bm),
            'crit high loss',
        )

    u6 = 10**6
    hj = (
        [0]
        + [
            999999 if j == 500 else int(_mp.floor(_iv_lo(_h2_iv_mp(F(j, 1000)) * u6)))
            for j in range(1, 1000)
        ]
        + [0]
    )
    samp = list(range(0, 1001, 5))
    clj = [max(u6, (1584962 * j) // 1000) for j in range(1001)]
    psi_jm = [[10**18] * 251 for _ in range(1001)]

    def ef5(hx: list[int], hy: list[int]) -> list[int]:
        o = [0] * 1001
        seg = 0
        for j in range(1001):
            while seg + 1 < len(hx) and hx[seg + 1] < j:
                seg += 1
            o[j] = (
                hy[seg]
                if j == hx[seg]
                else hy[seg]
                + ((hy[seg + 1] - hy[seg]) * (j - hx[seg])) // (hx[seg + 1] - hx[seg])
            )
        return o

    for n in range(1000):
        s2 = _ceil_div(u6 * (n + 1), 2000)
        hx2, hy2, hx3, hy3 = [], [], [], []
        for j in samp:
            y2 = max(hj[j] // 2, hj[j] - s2)
            y3 = max(hj[j] // 2, hj[j] - _ceil_div(1584963 * j * (n + 1), 2000000))
            while len(hx2) >= 2 and (hx2[-1] - hx2[-2]) * (y2 - hy2[-1]) >= (
                hy2[-1] - hy2[-2]
            ) * (j - hx2[-1]):
                hx2.pop()
                hy2.pop()
            hx2.append(j)
            hy2.append(y2)
            while len(hx3) >= 2 and (hx3[-1] - hx3[-2]) * (y3 - hy3[-1]) >= (
                hy3[-1] - hy3[-2]
            ) * (j - hx3[-1]):
                hx3.pop()
                hy3.pop()
            hx3.append(j)
            hy3.append(y3)
        e2, e3 = ef5(hx2, hy2), ef5(hx3, hy3)
        for j in range(632, 1001):
            vnj = min(e2[j], e3[j], ((1999 - n) * hj[j]) // 2000)
            wnj = (n * clj[j]) // 1000
            row = psi_jm[j]
            for m in range(251):
                v = vnj + (wnj * m) // 500
                if v < row[m]:
                    row[m] = v
    dm = [(2 * u6 * m) // 500 for m in range(251)]
    r331 = []
    for i in range(1270, 1601):
        bi = -(10**18)
        for b, d_s in ((100, 0), (150, -18), (165, -18)):
            r = i // 2 + d_s
            l_w = 200 - b
            v = (100 * i - b * r) // l_w
            w = _ceil_div(100 * (i + 1) - b * r, l_w)
            if not (r >= 632 and v >= 632 and w <= 1000):
                continue
            ps1 = psi_jm[r]
            ps2 = [min(psi_jm[k][m] for k in range(v, w + 1)) for m in range(251)]
            nph = b // 5
            sk = [[100 * dm[m] for m in range(251)]]
            ek = [[0] * 251]
            for si in range(40):
                z_v, ps = (r, ps1) if si < nph else (v, ps2)
                sk.append(
                    [
                        sk[-1][m] + 5 * ((dm[m] * 1584962 * z_v) // (1000 * u6) - ps[m])
                        for m in range(251)
                    ]
                )
                ek.append([ek[-1][m] + 5 * (ps[m] - dm[m]) for m in range(251)])
            mp_v = 10**18
            for p_i in range(40):
                sp0, sp1, ep0, ep1 = sk[p_i], sk[p_i + 1], ek[p_i], ek[p_i + 1]
                mp_v = min(
                    mp_v,
                    max(
                        min(sp0[m] + ep0[m], sp0[m] + ep1[m], sp1[m] + ep1[m])
                        for m in range(251)
                    ),
                )
                for q_i in range(p_i + 1, 40):
                    eq0, eq1 = ek[q_i], ek[q_i + 1]
                    mp_v = min(
                        mp_v,
                        max(
                            min(
                                sp0[m] + eq0[m],
                                sp0[m] + eq1[m],
                                sp1[m] + eq0[m],
                                sp1[m] + eq1[m],
                            )
                            for m in range(251)
                        ),
                    )
            bi = max(bi, (mp_v // 100) + (773560 * i) // 1000 - 1876080)
        r331.append(bi)
    _require(
        hashlib.sha256(','.join(map(str, r331)).encode()).hexdigest()
        == 'b2c2a754185cc85666cc7bd58a579388d15e8f1bab968a5858b5e6bda54626fa',
        '331 SHA',
    )
    _require(
        (min(r331[14:313]), min(r331[11:321]), min(r331[9:323]))
        == (22280, 19820, 19041),
        '331 minima',
    )
    c.check(
        'full_clause_f_critical_cutoffs_and_331_wall',
        True,
        detail='6 critical cutoffs (N=131072) & 331-int wall',
    )


def _check_replay_c(c: Checker) -> None:
    _require(CERTS_C_PATH.exists(), 'missing assets/certs.c')
    cc = shutil.which('cc') or '/usr/bin/cc'
    with tempfile.TemporaryDirectory() as td:
        bin_path = Path(td) / 'certs'
        subprocess.run(  # noqa: S603
            [
                cc,
                '-O3',
                '-pthread',
                '-Wall',
                '-Wextra',
                '-Werror',
                '-o',
                str(bin_path),
                str(CERTS_C_PATH),
            ],
            check=True,
        )
        res = subprocess.run(  # noqa: S603
            [str(bin_path), 'all', '12'], capture_output=True, text=True
        )
        _require(res.returncode == 0, f'certs.c failed:\n{res.stdout}\n{res.stderr}')
    c.check(
        'replay_c_all_spectral_and_perron_witnesses',
        True,
        detail='assets/certs.c all PASS',
    )


def main() -> int:
    """Run L13735 verification suite and return Checker exit code."""
    parser = evidence_parser('Exact rational and outward interval verifier for L13735.')
    parser.add_argument(
        '--full', action='store_true', help='Run full-resolution Python grid replays.'
    )
    parser.add_argument(
        '--replay-c', action='store_true', help='Compile and execute assets/certs.c.'
    )
    args = parser.parse_args()

    duals = json.loads(LP_DUALS_PATH.read_text())
    c = Checker()
    _check_clause_a(c, duals)
    _check_clause_b(c, duals)
    _check_clause_c(c)
    rows_144 = _gen_144_depth5()
    _check_clause_d2(c, rows_144)
    _check_clause_e(c, duals)
    _check_clause_f2(c)
    _check_clause_g(c)
    if args.full:
        _check_full_grids(c, rows_144)
    if args.replay_c:
        _check_replay_c(c)
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
