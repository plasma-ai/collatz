#!/usr/bin/env python3
"""Exact and 133-bit flint.arb certification for L13611.

Checks:

1. Brute-force verification of clause (a) generalized fixed-1 + free lifting
   at b = 6 (nmod_poly vs brute force) and u = 8 (exact Fraction, b = 1, 2).
2. Continuous 133-bit flint.arb 2D certificate for clause (c) at b = 1
   (closed-form A_{k,1}(z), certifying sigma <= 5728/10000).
3. Exact self-contained b = 16 autocorrelation table via flint.nmod_poly,
   cross-checked bit-for-bit across all 180 shared entries against L13537.
4. Continuous 133-bit flint.arb 2D certificate for clause (c) at b = 16
   (certifying sigma <= 5719/10000) and clause (d) window-maximum constants.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/evidence/main.py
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

Witness = tuple[
    int,
    str,
    Any,
    Any,
    int,
    Any,
    float,
    float,
    float,
]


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


def check_generalized_lifting(chk: Checker) -> None:
    """Verify clause (a) exact lifting and b = 6 nmod_poly vs brute force."""
    b = 6
    n_tot = 1 << b
    ones = parity_ones_table(b)
    z_test = Fraction(5, 8)
    f6, hist_ok = exact_a_kb_from_hist(b, [2, 3, 4], [z_test])
    p_n, q_d = z_test.numerator, z_test.denominator
    b6_ok = hist_ok
    for k in (2, 3, 4):
        a_bf = 0
        for d in range(n_tot):
            tot = 0
            for x in range(n_tot):
                s = ones[x] + ones[(x + d) % n_tot]
                tot += (p_n**s) * (q_d ** (2 * b - s))
            a_bf += tot**k
        f_bf = (arb(a_bf).log() / LN2) / arb(2 * k * b) - arb(q_d).log() / LN2
        if not f6[k][0][1].overlaps(f_bf):
            b6_ok = False
    chk.check(
        'nmod_poly exact_a_kb matches brute force at b = 6 for k in {2, 3, 4}',
        b6_ok,
    )

    u = 8
    nu = 1 << u
    words: list[tuple[int, ...]] = []
    for x in range(nu):
        v = x
        w: list[int] = []
        for _ in range(u):
            w.append(v & 1)
            v = (3 * v + 1) >> 1 if (v & 1) else (v >> 1)
        words.append(tuple(w))

    z_q = Fraction(5, 8)
    a_b1 = {k: (1 + z_q * z_q) ** k + (2 * z_q) ** k for k in (2, 3, 4)}
    patterns_b1 = [
        '11FFFFFF',
        'FF111FFF',
        '1F1F1F1F',
        'FFF1111F',
        '11111111',
        '1111FFFF',
    ]
    b1_lift_ok = True
    for pat in patterns_b1:
        g_vec: list[Fraction] = []
        for x in range(nu):
            w_t = words[x]
            ok = True
            pw = Fraction(1, 1)
            for i, ch in enumerate(pat):
                if ch == '1':
                    if w_t[i] != 1:
                        ok = False
                        break
                elif w_t[i] == 1:
                    pw *= z_q
            g_vec.append(pw if ok else Fraction(0, 1))
        n_free = pat.count('F')
        for k in (2, 3, 4):
            ak_actual = sum(
                (sum(g_vec[x] * g_vec[(x + d) % nu] for x in range(nu))) ** k
                for d in range(nu)
            )
            if ak_actual > a_b1[k] ** n_free:
                b1_lift_ok = False
    chk.check(
        'exact Fraction clause (a) lifting holds on 6 mixed u = 8 patterns (b = 1)',
        b1_lift_ok,
    )

    ones2 = parity_ones_table(2)
    a_b2 = {
        k: sum(
            (sum(z_q ** (ones2[x] + ones2[(x + d) % 4]) for x in range(4))) ** k
            for d in range(4)
        )
        for k in (2, 3, 4)
    }
    b2_lift_ok = True
    for pat in ('11FFFF11', 'FF11FF11', '1111FFFF'):
        g_vec = []
        for x in range(nu):
            w_t = words[x]
            ok = True
            pw = Fraction(1, 1)
            for i, ch in enumerate(pat):
                if ch == '1':
                    if w_t[i] != 1:
                        ok = False
                        break
                elif w_t[i] == 1:
                    pw *= z_q
            g_vec.append(pw if ok else Fraction(0, 1))
        n_free_blocks = pat.count('F') // 2
        for k in (2, 3, 4):
            ak_actual = sum(
                (sum(g_vec[x] * g_vec[(x + d) % nu] for x in range(nu))) ** k
                for d in range(nu)
            )
            if ak_actual > a_b2[k] ** n_free_blocks:
                b2_lift_ok = False
    chk.check(
        'exact Fraction clause (a) lifting holds on 3 mixed u = 8 patterns (b = 2)',
        b2_lift_ok,
    )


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


def h2f(x: float) -> float:
    """Evaluate float binary entropy for heuristic witness ranking."""
    if x <= 1e-15 or x >= 1.0 - 1e-15:
        return 0.0
    return -x * math.log2(x) - (1.0 - x) * math.log2(1.0 - x)


def eval_witness_2d_arb(
    w: Witness,
    al: Any,
    ah: Any,
    ql: Any,
    qh: Any,
    h_q_hi: Any,
    om_lo: Any,
    c_om_hi: Any,
    l_lo: Any,
    l_hi: Any,
    g_l: Any,
    gamma_a: Any,
    sp: Any,
    tilt_ub: Any,
    omega_is_one: bool,
) -> Any:
    """Evaluate a rigorous flint.arb upper bound on one 2D box for witness w."""
    k, mode, param_a, lz_a, z_sign, w_coeff_a, _, _, _ = w
    if k == 1:
        lam = gamma_a * sp
        two_lam = arb(2) ** lam
        q_star = two_lam / (ONE + two_lam)
        if q_star > qh:
            q_max_val = (
                (ONE - qh) * (ZERO if qh >= ONE else -(ONE - qh).log() / LN2)
                + (ZERO if qh <= ZERO else -qh * qh.log() / LN2)
                + lam * qh
            )
        elif q_star < ql:
            q_max_val = (
                (ONE - ql) * (ZERO if ql >= ONE else -(ONE - ql).log() / LN2)
                + (ZERO if ql <= ZERO else -ql * ql.log() / LN2)
                + lam * ql
            )
        else:
            q_max_val = (ONE + two_lam).log() / LN2
        best_c: Any = None
        for a_c in (al, ah):
            val = (
                (ONE - a_c) * q_max_val
                + gamma_a * ((a_c - A0) + sp * (a_c - P0))
                - l_lo * g_l
            )
            v_hi = arb(val.upper())
            if best_c is None or v_hi > best_c:
                best_c = v_hi
        return best_c

    if mode == 'tilt' and omega_is_one:
        best_corner: Any = None
        for a_c in (al, ah):
            one_m_a = ONE - a_c
            for q_c in (ql, qh):
                p_c = a_c + one_m_a * q_c
                base = (
                    one_m_a * (param_a - q_c * lz_a)
                    + gamma_a * ((a_c - A0) + sp * (p_c - P0))
                    - l_lo * g_l
                )
                f1 = base + l_hi * w_coeff_a
                f2 = base + l_hi * ALPHA * p_c * w_coeff_a
                c_hi = arb(f1.max(f2).upper())
                if best_corner is None or c_hi > best_corner:
                    best_corner = c_hi
        return best_corner

    if mode == 'ent':
        sk_ub = arb((param_a * h_q_hi).upper())
    else:
        if z_sign == 0:
            sk_ub = arb(param_a.upper())
        elif z_sign > 0:
            sk_ub = arb((param_a - ql * lz_a).upper())
        else:
            sk_ub = arb((param_a - qh * lz_a).upper())
        if sk_ub > h_q_hi:
            sk_ub = h_q_hi
    inner_ub = h_q_hi - om_lo * (h_q_hi - sk_ub)
    vk_ub = (ONE - al) * inner_ub
    wk_ub = c_om_hi * w_coeff_a
    tot = vk_ub + l_hi * wk_ub + tilt_ub - l_lo * g_l
    return arb(tot.upper())


def certify_unconditional_h1(
    chk: Checker,
    label: str,
    l_frac: Fraction,
    sp_frac: Fraction,
    target_frac: Fraction,
    ks: list[int],
    f_table: dict[int, list[tuple[Fraction, Any]]],
) -> None:
    """Certify clause (c) continuously over (a, q) in [0, 1]^2 and l in [0, 1/g_L]."""
    l_val = arb(l_frac.numerator) / arb(l_frac.denominator)
    g_l = arb(2) * (ONE - ONE / l_val)
    sp = arb(sp_frac.numerator) / arb(sp_frac.denominator)
    target_per_l = (arb(target_frac.numerator) / arb(target_frac.denominator)) / l_val
    l_max = ONE / g_l

    witnesses, signs_ok = build_candidate_table(ks, f_table)
    is_ent = np.array([w[1] == 'ent' for w in witnesses], dtype=bool)
    p_flt = np.array([w[6] for w in witnesses], dtype=np.float64)
    lz_flt = np.array([w[7] for w in witnesses], dtype=np.float64)
    wc_flt = np.array([w[8] for w in witnesses], dtype=np.float64)

    a_flt = float(ALPHA.mid())
    p0_flt = float(P0.mid())
    sp_flt = float(sp_frac)
    as_g = np.linspace(0.0, 1.0, 161)
    qs_g = np.linspace(0.0, 1.0, 161)
    aa_g, qq_g = np.meshgrid(as_g, qs_g, indexing='ij')
    ridge_a: list[float] = []
    ridge_q: list[float] = []
    for p_ridge in (p0_flt, 0.5 * p0_flt):
        for a in np.linspace(0.0, p_ridge, 201):
            ridge_a.append(float(a))
            ridge_q.append(max(0.0, min(1.0, (p_ridge - float(a)) / (1.0 - float(a)))))
    af_a = np.concatenate([aa_g.ravel(), np.array(ridge_a, dtype=np.float64)])
    qf_a = np.concatenate([qq_g.ravel(), np.array(ridge_q, dtype=np.float64)])
    pf_a = af_a + (1.0 - af_a) * qf_a
    cf_a = np.maximum(1.0, a_flt * pf_a)
    omf_a = np.minimum(1.0, 2.0 * a_flt * pf_a)
    q_clip = np.clip(qf_a, 1e-15, 1.0 - 1e-15)
    hq_a = np.where(
        (qf_a <= 1e-15) | (qf_a >= 1.0 - 1e-15),
        0.0,
        -(q_clip * np.log2(q_clip) + (1.0 - q_clip) * np.log2(1.0 - q_clip)),
    )

    v_f = np.zeros((len(af_a), len(ks)), dtype=np.float64)
    w_f = np.zeros((len(af_a), len(ks)), dtype=np.float64)
    for ik, k in enumerate(ks):
        if k == 1:
            sk = hq_a
            wc = 0.0
        elif k == 10**9:
            sk = 0.5 * hq_a
            wc = 1.0
        else:
            sk = ((k + 1) / (2.0 * k)) * hq_a
            for z, fb in f_table[k]:
                sk = np.minimum(sk, float(fb.mid()) - qf_a * math.log2(float(z)))
            wc = 1.0 - 1.0 / k
        v_f[:, ik] = (1.0 - af_a) * (hq_a - omf_a * (hq_a - sk))
        w_f[:, ik] = cf_a * omf_a * wc
    z_f = (af_a - 0.4) + sp_flt * (pf_a - p0_flt)

    def suggest_gamma(l_mid: float) -> Fraction:
        psi = np.min(v_f + l_mid * w_f, axis=1)
        res = minimize_scalar(
            lambda g: float(np.max(psi + g * z_f)),
            bounds=(0.0, 5.0),
            method='bounded',
            options={'xatol': 1e-4},
        )
        return Fraction(max(0, round(float(res.x) * 2000)), 2000)

    def rank_witnesses_2d(a_mid: float, q_mid: float, l_mid: float) -> list[int]:
        p_mid = a_mid + (1.0 - a_mid) * q_mid
        c_mid = max(1.0, a_flt * p_mid)
        om_mid = min(1.0, 2.0 * a_flt * p_mid)
        hm = h2f(q_mid)
        sk = np.where(is_ent, p_flt * hm, np.minimum(hm, p_flt - q_mid * lz_flt))
        vals = (1.0 - a_mid) * (
            hm - om_mid * (hm - sk)
        ) + l_mid * c_mid * om_mid * wc_flt
        top = np.argpartition(vals, 3)[:3]
        top = top[np.argsort(vals[top])]
        return [int(idx) for idx in top]

    def verify_2d_for_l(
        l_lo: Any, l_hi: Any, gamma_q: Fraction
    ) -> tuple[bool, int, float, float]:
        gamma_a = arb(gamma_q.numerator) / arb(gamma_q.denominator)
        l_mid_f = float(((l_lo + l_hi) * HALF).mid())
        n0 = 8
        stack: list[tuple[Any, Any, Any, Any, int]] = []
        for ia in range(n0):
            al_i, ah_i = arb(ia) / arb(n0), arb(ia + 1) / arb(n0)
            for iq in range(n0):
                ql_i, qh_i = arb(iq) / arb(n0), arb(iq + 1) / arb(n0)
                stack.append((al_i, ah_i, ql_i, qh_i, 0))
        boxes_checked = 0
        worst_ub = -1e9
        while stack:
            al, ah, ql, qh, depth = stack.pop()
            boxes_checked += 1
            p_lo = al + (ONE - al) * ql
            p_hi = ah + (ONE - ah) * qh
            c_hi = ONE.max(ALPHA * p_hi)
            two_alpha_p_lo = arb(2) * ALPHA * p_lo
            omega_is_one = bool(two_alpha_p_lo >= ONE)
            om_lo = ONE if omega_is_one else ONE.min(two_alpha_p_lo)
            om_hi = ONE if omega_is_one else ONE.min(arb(2) * ALPHA * p_hi)
            c_om_hi = c_hi * om_hi
            h_q_hi = h2_upper(ql, qh)

            z_max = (al - A0) + sp * (p_lo - P0)
            for a_c, q_c in ((al, qh), (ah, ql), (ah, qh)):
                zc = (a_c - A0) + sp * ((a_c + (ONE - a_c) * q_c) - P0)
                z_max = z_max.max(zc)
            tilt_ub = gamma_a * z_max

            a_mid_f = float(((al + ah) * HALF).mid())
            q_mid_f = float(((ql + qh) * HALF).mid())
            top_idx = rank_witnesses_2d(a_mid_f, q_mid_f, l_mid_f)

            certified = False
            best_ub = arb(100)
            for w_idx in top_idx:
                ub = eval_witness_2d_arb(
                    witnesses[w_idx],
                    al,
                    ah,
                    ql,
                    qh,
                    h_q_hi,
                    om_lo,
                    c_om_hi,
                    l_lo,
                    l_hi,
                    g_l,
                    gamma_a,
                    sp,
                    tilt_ub,
                    omega_is_one,
                )
                if ub < best_ub:
                    best_ub = ub
                if ub < target_per_l:
                    certified = True
                    sig_hi = float((l_val * ub).upper())
                    if sig_hi > worst_ub:
                        worst_ub = sig_hi
                    break
            if certified:
                continue
            if depth >= 11:
                p_mid_f = a_mid_f + (1.0 - a_mid_f) * q_mid_f
                z_mid_f = (a_mid_f - 0.4) + sp_flt * (p_mid_f - p0_flt)
                return False, boxes_checked, float((l_val * best_ub).upper()), z_mid_f
            am = (al + ah) * HALF
            qm = (ql + qh) * HALF
            stack.append((al, am, ql, qm, depth + 1))
            stack.append((al, am, qm, qh, depth + 1))
            stack.append((am, ah, ql, qm, depth + 1))
            stack.append((am, ah, qm, qh, depth + 1))
        return True, boxes_checked, worst_ub, 0.0

    l_pts = [ZERO]
    cur = Fraction(0)
    l_max_f = float(l_max.upper()) + 1e-6
    while float(cur) < l_max_f:
        step = Fraction(1, 64) if (0.20 <= float(cur) <= 0.42) else Fraction(1, 32)
        cur = cur + step
        l_pts.append(arb(cur.numerator) / arb(cur.denominator))
    cover_ok = bool(l_pts[-1] > l_max)

    l_stack: list[tuple[Any, Any, int]] = [
        (l_pts[i], l_pts[i + 1], 0) for i in range(len(l_pts) - 1)
    ]
    all_ok = signs_ok and cover_ok
    global_max_sigma = -1e9
    max_gamma_used = Fraction(0)
    while l_stack and all_ok:
        l_lo, l_hi, l_depth = l_stack.pop()
        l_mid = float(((l_lo + l_hi) * HALF).mid())
        gamma_q = suggest_gamma(l_mid)
        ok, _, worst_s, fail_z = verify_2d_for_l(l_lo, l_hi, gamma_q)
        if not ok and float((l_hi - l_lo).mid()) <= 0.006:
            g_lo = max(Fraction(0), gamma_q - Fraction(1, 5))
            g_hi = gamma_q + Fraction(1, 5)
            g_cur = gamma_q
            for _ in range(9):
                if fail_z > 0:
                    g_hi = g_cur
                elif fail_z < 0:
                    g_lo = g_cur
                else:
                    break
                g_cur = (g_lo + g_hi) / 2
                ok, _, worst_s, fail_z = verify_2d_for_l(l_lo, l_hi, g_cur)
                if ok:
                    gamma_q = g_cur
                    break
        if ok:
            if gamma_q < 0:
                all_ok = False
            if worst_s > global_max_sigma:
                global_max_sigma = worst_s
            if gamma_q > max_gamma_used:
                max_gamma_used = gamma_q
        elif l_depth >= 12:
            all_ok = False
        else:
            l_mid_a = (l_lo + l_hi) * HALF
            l_stack.append((l_lo, l_mid_a, l_depth + 1))
            l_stack.append((l_mid_a, l_hi, l_depth + 1))

    chk.check(
        f'{label}: continuous 133-bit arb certifies sigma < {target_frac} (max gamma = {max_gamma_used})',
        all_ok and global_max_sigma < float(target_frac),
    )


def check_corollary_constants(chk: Checker) -> None:
    """Certify clause (d) s*, saving, and window-maximum growth constants in arb."""

    def h2_arb(x: Any) -> Any:
        return -(x * x.log() + (ONE - x) * (ONE - x).log()) / LN2

    s_star = (arb(3) / arb(5)) * h2_arb((P0 - A0) / (arb(3) / arb(5)))
    inv_sig = arb(10000) / arb(5719)
    inv_s = ONE / s_star
    saving = s_star - arb(5719) / arb(10000)
    ok = bool(
        arb('0.5768506779') < s_star < arb('0.5768506780')
        and saving > arb('0.00495')
        and arb('1.74855744') < inv_sig < arb('1.74855745')
        and arb('1.73355087') < inv_s < arb('1.73355088')
        and inv_sig > inv_s
    )
    chk.check(
        'clause (d) constants s*, saving > 0.00495, and 10000/5719 > 1/s* verified in arb',
        ok,
    )


def main() -> int:
    """Run all L13611 checks and return the process exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    chk = Checker()
    check_generalized_lifting(chk)
    check_corollary_constants(chk)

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

    ks_1 = [1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 24, 10**9]
    tilts_1 = [Fraction(t, 40) for t in range(8, 81)]
    f1_table: dict[int, list[tuple[Fraction, Any]]] = {}
    for k in ks_1:
        if k in (1, 10**9):
            continue
        lst: list[tuple[Fraction, Any]] = []
        for z in tilts_1:
            za = arb(z.numerator) / arb(z.denominator)
            a_k1 = (ONE + za * za) ** k + (arb(2) * za) ** k
            f_k1 = (a_k1.log() / LN2) / arb(2 * k)
            lst.append((z, f_k1))
        f1_table[k] = lst
    certify_unconditional_h1(
        chk,
        'clause (c) b = 1 closed-form',
        Fraction(139, 100),
        Fraction(-7, 10),
        Fraction(5728, 10000),
        ks_1,
        f1_table,
    )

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

    certify_unconditional_h1(
        chk,
        'clause (c) b = 16 exact table',
        Fraction(7, 5),
        Fraction(-18, 25),
        Fraction(5719, 10000),
        ks_16,
        f16_table,
    )
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
