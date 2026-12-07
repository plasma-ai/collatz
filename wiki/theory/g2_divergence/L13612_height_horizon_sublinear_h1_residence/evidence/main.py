#!/usr/bin/env python3
"""Exact and 133-bit flint.arb certification for L13612.

Checks:

1. Exact overlap-covering geometry for clause (a) shift-invariance horizon
   extension across six horizons L and B in [30, 300].
2. Exact 133-bit arb checks of (4 s* - 3/5)/3 in (0.56913423, 0.56913424)
   and strict inequalities 5603/10000 < (4 s* - 3/5)/3, 4996/10000 < 1/2.
3. Self-contained exact b = 16 nmod_poly moment table cross-checked on all
   180 shared entries against L13537 moment_rates_16.txt.
4. Continuous 133-bit flint.arb 1D certificates for clause (b):
   a_0 = 2/5 (<= 5603/10000), a_0 = 109/250 (<= 4996/10000 < 1/2), and
   a_0 = 89/200 (<= 4835/10000).

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

import numpy as np
from flint import arb, ctx, nmod_poly
from scipy.optimize import minimize_scalar

from tools import Checker, evidence_parser

ctx.dps = 40  # ~133-bit certified ball arithmetic

LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
P0 = arb(1) / ALPHA
A0 = arb(2) / arb(5)
HALF = arb(1) / arb(2)
ZERO = arb(0)
ONE = arb(1)

Witness = tuple[int, str, Any, Any, int, Any, float, float, float]


def check_horizon_cover(chk: Checker) -> None:
    """Verify clause (a) overlapping-segment endpoints for all L and B in [30, 300]."""
    ok = True
    for l_frac in (
        Fraction(1, 2),
        Fraction(4, 3),
        Fraction(7, 4),
        Fraction(46, 25),
        Fraction(3, 1),
        Fraction(5, 1),
    ):
        m_max = math.ceil(3 * l_frac / 4) + 1
        for b_val in range(30, 301):
            l0 = b_val + b_val // 3
            q_val = (b_val * l_frac.numerator) // l_frac.denominator
            if l_frac <= Fraction(4, 3):
                if q_val > l0:
                    ok = False
                continue
            if q_val <= l0:
                continue
            m_i = (q_val + l0 - 1) // l0
            if m_i < 2 or m_i > m_max:
                ok = False
                continue
            ts = [m * l0 for m in range(m_i - 1)] + [q_val - l0]
            if ts[0] != 0 or ts[-1] != q_val - l0:
                ok = False
            for idx in range(1, len(ts)):
                gap = ts[idx] - ts[idx - 1]
                if not (0 < gap <= l0):
                    ok = False
            for t_m in ts:
                if not (0 <= t_m <= q_val - l0):
                    ok = False
    chk.check(
        'clause (a) overlap-segment cover verified across 6 horizons and B in [30, 300]',
        ok,
    )


def check_comparison_constants(chk: Checker) -> None:
    """Verify (4 s* - 3/5)/3 bracket and clause (b) threshold comparisons in arb."""
    q_25 = (P0 - A0) / (arb(3) / arb(5))
    h2_q = -(q_25 * q_25.log() + (ONE - q_25) * (ONE - q_25).log()) / LN2
    s_star = (arb(3) / arb(5)) * h2_q
    four_piece = (arb(4) * s_star - arb(3) / arb(5)) / arb(3)
    ok = bool(
        arb('0.56913423') < four_piece < arb('0.56913424')
        and arb(5603) / arb(10000) < four_piece
        and arb(4996) / arb(10000) < HALF
    )
    chk.check(
        'four-piece lower limit (4 s* - 3/5)/3 in (0.56913423, 0.56913424) > 5603/10000',
        ok,
    )


def parity_ones_table(b: int) -> list[int]:
    """Return a_b(x) for 0 <= x < 2^b under the shortcut map."""
    n_tot = 1 << b
    ones = [0] * n_tot
    for x in range(n_tot):
        v = x
        c = 0
        for _ in range(b):
            if v & 1:
                c += 1
                v = (3 * v + 1) >> 1
            else:
                v >>= 1
        ones[x] = c
    return ones


def exact_a_kb_from_hist(
    b: int, ks: list[int], tilts: list[Fraction]
) -> tuple[dict[int, list[tuple[Fraction, Any]]], bool]:
    """Compute exact F_{k,b}(z) in flint.arb balls via flint.nmod_poly."""
    n_tot = 1 << b
    p_mod = 998244353
    ok = n_tot < p_mod
    ones = parity_ones_table(b)

    polys_fwd = []
    polys_rev = []
    for w in range(b + 1):
        arr = [1 if ones[x] == w else 0 for x in range(n_tot)]
        rev = [arr[0], *arr[:0:-1]]
        polys_fwd.append(nmod_poly(arr, p_mod))
        polys_rev.append(nmod_poly(rev, p_mod))

    hist = [[0] * (2 * b + 1) for _ in range(n_tot)]
    for u in range(b + 1):
        for v in range(u, b + 1):
            s = u + v
            prod = polys_fwd[u] * polys_rev[v]
            deg = prod.degree()
            for idx in range(deg + 1):
                val = int(prod[idx])
                if val:
                    d = idx % n_tot
                    hist[d][s] += val
                    if u != v:
                        hist[(-d) % n_tot][s] += val

    w_counts = [sum(1 for x in ones if x == w) for w in range(b + 1)]
    for d in range(n_tot):
        if sum(hist[d]) != n_tot:
            ok = False
    for w in range(b + 1):
        if hist[0][2 * w] != w_counts[w]:
            ok = False

    f_table: dict[int, list[tuple[Fraction, Any]]] = {k: [] for k in ks}
    for z in tilts:
        p_num, q_den = z.numerator, z.denominator
        weights = [(p_num**s) * (q_den ** (2 * b - s)) for s in range(2 * b + 1)]
        s_vals = [sum(h_s * w_s for h_s, w_s in zip(row, weights)) for row in hist]
        log2_q = arb(q_den).log() / LN2
        for k in ks:
            a_scaled = sum(sv**k for sv in s_vals)
            f_kb = (arb(a_scaled).log() / LN2) / arb(2 * k * b) - log2_q
            f_table[k].append((z, f_kb))
    return f_table, ok


def h2_upper(q_lo_pt: Any, q_hi_pt: Any) -> Any:
    """Return a certified upper bound on H_2(q) over [q_lo_pt, q_hi_pt]."""

    def eval_h_pt(q: Any) -> Any:
        if q <= ZERO or q >= ONE:
            return ZERO
        return -(q * q.log() + (ONE - q) * (ONE - q).log()) / LN2

    if q_lo_pt <= HALF <= q_hi_pt:
        return ONE
    h_lo = eval_h_pt(q_lo_pt)
    h_hi = eval_h_pt(q_hi_pt)
    return arb(h_lo.max(h_hi).upper())


def h2f(x: float) -> float:
    """Evaluate float binary entropy for heuristic witness ranking."""
    if x <= 1e-15 or x >= 1.0 - 1e-15:
        return 0.0
    return -x * math.log2(x) - (1.0 - x) * math.log2(1.0 - x)


def build_candidate_table(
    ks: list[int], f_table: dict[int, list[tuple[Fraction, Any]]]
) -> tuple[list[Witness], bool]:
    """Flatten entropy and tilted witnesses into parallel arb and float entries."""
    witnesses: list[Witness] = []
    signs_ok = True
    for k in ks:
        if k == 1:
            witnesses.append((1, 'ent', ONE, None, 0, ZERO, 1.0, 0.0, 0.0))
        elif k == 10**9:
            witnesses.append((k, 'ent', HALF, None, 0, ONE, 0.5, 0.0, 1.0))
        else:
            ent_mult_a = arb(k + 1) / arb(2 * k)
            w_coeff_a = ONE - ONE / arb(k)
            ent_mult_f = (k + 1) / (2.0 * k)
            w_coeff_f = 1.0 - 1.0 / k
            witnesses.append(
                (k, 'ent', ent_mult_a, None, 0, w_coeff_a, ent_mult_f, 0.0, w_coeff_f)
            )
            for z, f_ball in f_table[k]:
                if z == Fraction(1, 1):
                    lz_a = ZERO
                    z_sign = 0
                    lz_f = 0.0
                else:
                    lz_a = (arb(z.numerator) / arb(z.denominator)).log() / LN2
                    if z > 1:
                        if not (lz_a > ZERO):
                            signs_ok = False
                        z_sign = 1
                    else:
                        if not (lz_a < ZERO):
                            signs_ok = False
                        z_sign = -1
                    lz_f = math.log2(float(z))
                witnesses.append(
                    (
                        k,
                        'tilt',
                        f_ball,
                        lz_a,
                        z_sign,
                        w_coeff_a,
                        float(f_ball.mid()),
                        lz_f,
                        w_coeff_f,
                    )
                )
    return witnesses, signs_ok


def certify_height_hypothesis_h1(
    chk: Checker,
    label: str,
    a0_frac: Fraction,
    l_frac: Fraction,
    target_frac: Fraction,
    ks: list[int],
    f_table: dict[int, list[tuple[Fraction, Any]]],
) -> None:
    """Certify clause (b) continuously over a in [0, p_0] and l in [0, 1/g_L]."""
    l_val = arb(l_frac.numerator) / arb(l_frac.denominator)
    g_l = arb(2) * (ONE - ONE / l_val)
    a0 = arb(a0_frac.numerator) / arb(a0_frac.denominator)
    target_per_l = (arb(target_frac.numerator) / arb(target_frac.denominator)) / l_val
    l_max = ONE / g_l

    witnesses, signs_ok = build_candidate_table(ks, f_table)
    is_ent = np.array([w[1] == 'ent' for w in witnesses], dtype=bool)
    p_flt = np.array([w[6] for w in witnesses], dtype=np.float64)
    lz_flt = np.array([w[7] for w in witnesses], dtype=np.float64)
    wc_flt = np.array([w[8] for w in witnesses], dtype=np.float64)

    p0_f = float(P0.mid())
    a0_f = float(a0_frac)
    as_f = np.linspace(0.0, p0_f, 201)
    v_f = np.zeros((len(as_f), len(ks)))
    w_f = np.zeros((len(as_f), len(ks)))
    for ia, a in enumerate(as_f):
        q = max(0.0, (p0_f - float(a)) / (1.0 - float(a)))
        hq = h2f(q)
        for ik, k in enumerate(ks):
            if k == 1:
                v_f[ia, ik], w_f[ia, ik] = (1.0 - float(a)) * hq, 0.0
            elif k == 10**9:
                v_f[ia, ik], w_f[ia, ik] = 0.5 * (1.0 - float(a)) * hq, 1.0
            else:
                sk = min(
                    (k + 1) / (2.0 * k) * hq,
                    min(
                        float(fb.mid()) - q * math.log2(float(z))
                        for z, fb in f_table[k]
                    ),
                )
                v_f[ia, ik], w_f[ia, ik] = (1.0 - float(a)) * sk, 1.0 - 1.0 / k

    def suggest_gamma(l_mid: float) -> Fraction:
        psi = np.min(v_f + l_mid * w_f, axis=1)
        res = minimize_scalar(
            lambda g: float(np.max(psi + g * (as_f - a0_f))),
            bounds=(0.0, 5.0),
            method='bounded',
        )
        return Fraction(max(0, round(float(res.x) * 2000)), 2000)

    def rank_witnesses_1d(a_mid: float, l_mid: float) -> list[int]:
        q_mid = max(0.0, min(1.0, (p0_f - a_mid) / (1.0 - a_mid)))
        hm = h2f(q_mid)
        sk = np.where(is_ent, p_flt * hm, np.minimum(hm, p_flt - q_mid * lz_flt))
        vals = (1.0 - a_mid) * sk + l_mid * wc_flt
        top = np.argpartition(vals, 3)[:3]
        top = top[np.argsort(vals[top])]
        return [int(idx) for idx in top]

    p0_top = arb(647) / arb(1024)
    p0_cover_ok = bool(p0_top > P0)

    def verify_1d_for_l(
        l_lo: Any, l_hi: Any, gamma_q: Fraction
    ) -> tuple[bool, float, float]:
        gamma_a = arb(gamma_q.numerator) / arb(gamma_q.denominator)
        l_mid_f = float(((l_lo + l_hi) * HALF).mid())
        n0 = 32
        stack: list[tuple[Any, Any, int]] = [
            (p0_top * arb(i) / arb(n0), p0_top * arb(i + 1) / arb(n0), 0)
            for i in range(n0)
        ]
        worst = -1e9
        while stack:
            al, ah, dep = stack.pop()
            q_hi_raw = (P0 - al) / (ONE - al)
            q_lo_raw = (P0 - ah) / (ONE - ah)
            q_hi_pt = arb(q_hi_raw.upper()).min(ONE)
            q_lo_pt = arb(q_lo_raw.lower()).max(ZERO)
            h_q_hi = h2_upper(q_lo_pt, q_hi_pt)
            one_minus_a_hi = ONE - al
            tilt_ub = gamma_a * (ah - a0)

            a_mid_f = float(((al + ah) * HALF).mid())
            top_idx = rank_witnesses_1d(a_mid_f, l_mid_f)

            certified = False
            best_ub = arb(100)
            for w_idx in top_idx:
                _, mode, param_a, lz_a, _, w_coeff_a, _, _, _ = witnesses[w_idx]
                if mode == 'tilt':
                    v_lo = (
                        (ONE - al) * param_a
                        - (P0 - al) * lz_a
                        + gamma_a * (al - a0)
                        + l_hi * w_coeff_a
                        - l_lo * g_l
                    )
                    v_hi = (
                        (ONE - ah) * param_a
                        - (P0 - ah) * lz_a
                        + gamma_a * (ah - a0)
                        + l_hi * w_coeff_a
                        - l_lo * g_l
                    )
                    ub = arb(v_lo.max(v_hi).upper())
                else:
                    sk_ub = arb((param_a * h_q_hi).upper())
                    tot = (
                        one_minus_a_hi * sk_ub + l_hi * w_coeff_a + tilt_ub - l_lo * g_l
                    )
                    ub = arb(tot.upper())
                if ub < best_ub:
                    best_ub = ub
                if ub < target_per_l:
                    certified = True
                    sig_hi = float((l_val * ub).upper())
                    if sig_hi > worst:
                        worst = sig_hi
                    break
            if certified:
                continue
            if dep >= 14:
                return False, float((l_val * best_ub).upper()), a_mid_f - a0_f
            am = (al + ah) * HALF
            stack.append((al, am, dep + 1))
            stack.append((am, ah, dep + 1))
        return True, worst, 0.0

    l_pts = [ZERO]
    cur = Fraction(0)
    l_max_f = float(l_max.upper()) + 1e-6
    while float(cur) < l_max_f:
        cur = cur + Fraction(1, 32)
        l_pts.append(arb(cur.numerator) / arb(cur.denominator))
    cover_ok = bool(l_pts[-1] > l_max)

    l_stack: list[tuple[Any, Any, int]] = [
        (l_pts[i], l_pts[i + 1], 0) for i in range(len(l_pts) - 1)
    ]
    all_ok = signs_ok and p0_cover_ok and cover_ok
    global_max = -1e9
    max_gamma_used = Fraction(0)
    while l_stack and all_ok:
        l_lo, l_hi, dep = l_stack.pop()
        gq = suggest_gamma(float(((l_lo + l_hi) * HALF).mid()))
        ok, ws, fail_z = verify_1d_for_l(l_lo, l_hi, gq)
        if not ok and float((l_hi - l_lo).mid()) <= 0.008:
            g_lo = max(Fraction(0), gq - Fraction(1, 5))
            g_hi = gq + Fraction(1, 5)
            g_cur = gq
            for _ in range(9):
                if fail_z > 0:
                    g_hi = g_cur
                elif fail_z < 0:
                    g_lo = g_cur
                else:
                    break
                g_cur = (g_lo + g_hi) / 2
                ok, ws, fail_z = verify_1d_for_l(l_lo, l_hi, g_cur)
                if ok:
                    gq = g_cur
                    break
        if ok:
            if gq < 0:
                all_ok = False
            if ws > global_max:
                global_max = ws
            if gq > max_gamma_used:
                max_gamma_used = gq
        elif dep >= 12:
            all_ok = False
        else:
            lm = (l_lo + l_hi) * HALF
            l_stack.append((l_lo, lm, dep + 1))
            l_stack.append((lm, l_hi, dep + 1))

    chk.check(
        f'{label}: continuous 133-bit arb certifies sigma < {target_frac} (max gamma = {max_gamma_used})',
        all_ok and global_max < float(target_frac),
    )


def main() -> int:
    """Run all L13612 checks and return the process exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    chk = Checker()
    check_horizon_cover(chk)
    check_comparison_constants(chk)

    repo_root = Path(__file__).resolve().parents[5]
    path16 = (
        repo_root
        / 'wiki'
        / 'theory'
        / 'spine_potential'
        / 'L13537_guarded_count_horizon_171'
        / 'evidence'
        / 'assets'
        / 'moment_rates_16.txt'
    )
    ref: dict[tuple[Fraction, int], int] = {}
    if path16.exists():
        with path16.open(encoding='utf-8') as fh:
            for line in fh:
                parts = line.strip().split()
                if len(parts) == 3:
                    ref[(Fraction(parts[0]), int(parts[1]))] = int(parts[2])
    chk.check(
        'L13537 moment_rates_16.txt asset loaded via repo-relative path',
        len(ref) >= 600,
    )

    if args.quick:
        return chk.finish()

    ks_16_fin = [2, 3, 4, 5, 6, 8, 10, 12, 16, 24]
    ks_16 = [1, *ks_16_fin, 10**9]
    tilts_16 = sorted(
        set(
            [Fraction(t, 16) for t in range(4, 33)]
            + [Fraction(t, 20) for t in range(9, 18)]
            + [Fraction(1, 7), Fraction(1, 5), Fraction(5, 2), Fraction(3, 1)]
        )
    )
    f16_table, hist16_ok = exact_a_kb_from_hist(16, ks_16_fin, tilts_16)
    shared = 0
    match_ok = hist16_ok
    for k in ks_16_fin:
        for z, f_ball in f16_table[k]:
            if (z, k) in ref:
                scaled = f_ball * arb(10**12)
                ref_val = ref[(z, k)]
                if not (
                    arb(ref_val - 1) - arb('1e-20')
                    <= scaled
                    <= arb(ref_val) + arb('1e-20')
                ):
                    match_ok = False
                shared += 1
    chk.check(
        f'exact b = 16 nmod_poly table matches L13537 on all {shared} shared entries',
        match_ok and shared == 180,
    )

    certify_height_hypothesis_h1(
        chk,
        'clause (b)(1) a_0 = 2/5',
        Fraction(2, 5),
        Fraction(46, 25),
        Fraction(5603, 10000),
        ks_16,
        f16_table,
    )
    certify_height_hypothesis_h1(
        chk,
        'clause (b)(2) a_0 = 109/250',
        Fraction(109, 250),
        Fraction(7, 4),
        Fraction(4996, 10000),
        ks_16,
        f16_table,
    )
    certify_height_hypothesis_h1(
        chk,
        'clause (b)(3) a_0 = 89/200',
        Fraction(89, 200),
        Fraction(7, 4),
        Fraction(4835, 10000),
        ks_16,
        f16_table,
    )
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
