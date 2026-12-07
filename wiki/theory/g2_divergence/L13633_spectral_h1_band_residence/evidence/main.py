"""Executable zero-float and continuous 256-bit arb certification for L13633.

Verifies:
  1. Fundamental constants and Corollary 1.1 (10000/5711 > 7/4).
  2. Complete 420-record audit of assets/spectral_h1_certificate_summary.json
     in 256-bit flint.arb (+10^-8 slack).
  3. Live zero-float Base-2 spectral certifications + continuous 256-bit arb
     proofs:
     - --quick: live d = 7 exact Python integer checks + full live 1D
       continuous arb proof of clause (c.3) (a_0 = 89/200 -> 4773/10000).
     - full mode: all 420 Base-2 spectral pairs (d in {7, 8, 9, 10}) live +
       all five continuous 256-bit arb proofs (2D clause (b) + four 1D
       clause (c) cases).
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import flint
import numpy as np
from scipy.optimize import minimize_scalar

from tools import Checker, evidence_parser

flint.ctx.dps = 80
arb = flint.arb
ZERO = arb(0)
ONE = arb(1)
HALF = arb(1) / arb(2)
LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
P0 = ONE / ALPHA
A0 = arb(2) / arb(5)
UNIT = 10**12
ASYMP_SLACK_UNITS = 10**4

KS_FIN = [2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20, 24, 32, 48]
ZS_FRAC = [
    Fraction(1, 5),
    Fraction(3, 10),
    Fraction(2, 5),
    Fraction(9, 20),
    Fraction(1, 2),
    Fraction(13, 25),
    Fraction(27, 50),
    Fraction(14, 25),
    Fraction(29, 50),
    Fraction(3, 5),
    Fraction(31, 50),
    Fraction(16, 25),
    Fraction(13, 20),
    Fraction(33, 50),
    Fraction(67, 100),
    Fraction(17, 25),
    Fraction(69, 100),
    Fraction(7, 10),
    Fraction(18, 25),
    Fraction(37, 50),
    Fraction(19, 25),
    Fraction(39, 50),
    Fraction(4, 5),
    Fraction(21, 25),
    Fraction(9, 10),
    Fraction(1, 1),
    Fraction(6, 5),
    Fraction(3, 2),
]
PEAK_D10 = {
    (3, Fraction(1, 2)),
    (3, Fraction(13, 25)),
    (4, Fraction(1, 2)),
    (4, Fraction(13, 25)),
    (5, Fraction(1, 2)),
    (5, Fraction(27, 50)),
    (6, Fraction(1, 2)),
    (6, Fraction(27, 50)),
    (8, Fraction(29, 50)),
    (8, Fraction(3, 5)),
    (10, Fraction(3, 5)),
    (10, Fraction(31, 50)),
    (10, Fraction(16, 25)),
    (12, Fraction(16, 25)),
    (12, Fraction(13, 20)),
    (12, Fraction(33, 50)),
    (14, Fraction(33, 50)),
    (14, Fraction(67, 100)),
    (14, Fraction(17, 25)),
    (16, Fraction(17, 25)),
    (16, Fraction(69, 100)),
    (16, Fraction(7, 10)),
    (18, Fraction(17, 25)),
    (18, Fraction(7, 10)),
    (20, Fraction(7, 10)),
    (20, Fraction(18, 25)),
    (24, Fraction(18, 25)),
}


def arb_ceil_int(x: flint.arb) -> int:
    """Return a certified integer ceiling >= sup(x)."""
    k = math.ceil(float(x.upper()))
    while arb(k) < x:
        k += 1
    while arb(k - 1) >= x:
        k -= 1
    return k


def h2_arb_pt(x: flint.arb) -> flint.arb:
    """Exact binary entropy H_2(x) in 256-bit arb."""
    if x in (ZERO, ONE):
        return ZERO
    return -(x * x.log() + (ONE - x) * (ONE - x).log()) / LN2


def h2_upper(ql: flint.arb, qh: flint.arb) -> flint.arb:
    """Certified upper bound on max_{q in [ql, qh]} H_2(q)."""
    if ql <= HALF and qh >= HALF:
        return ONE
    return arb(h2_arb_pt(ql).max(h2_arb_pt(qh)).upper())


def h2_float(x: float) -> float:
    """Float64 binary entropy for untrusted witness ranking."""
    if x <= 1e-15 or x >= 1.0 - 1e-15:
        return 0.0
    return -x * math.log2(x) - (1.0 - x) * math.log2(1.0 - x)


def certify_base2_spectral(
    d_max: int, z_frac: Fraction, k: int
) -> tuple[int, int, int, bool]:
    """Zero-float exact Python integer Base-2 spectral certification via L13630 clause (c)."""
    z = float(z_frac)
    z2 = z * z
    w_mat = np.ones((1, 1), dtype=np.float64)
    da = np.zeros((1, 1), dtype=np.int64)
    dp1 = da
    dm1 = da
    qe: list[np.ndarray] = []
    ie2: list[np.ndarray] = []
    io1: list[np.ndarray] = []
    io2: list[np.ndarray] = []
    for d in range(4, d_max + 1):
        mod_w = 1 << d
        mod_lift = 1 << (d + 1)
        p_ord = 1 << (d - 1)
        w_mat = (
            np.ones((p_ord, mod_w), dtype=np.float64)
            if d == 4
            else np.tile(w_mat, (2, 2))
        )
        p3 = [pow(3, e, mod_lift) for e in range(p_ord)]
        inv3 = pow(3, -1, mod_lift)
        se = np.array(
            [((p3[e] - 1) // 2) % mod_w for e in range(p_ord)], dtype=np.int64
        )[:, None]
        so = np.array(
            [((1 - ((p3[e] * inv3) % mod_lift)) // 2) % mod_w for e in range(p_ord)],
            dtype=np.int64,
        )[:, None]
        da = np.arange(p_ord, dtype=np.int64)[:, None]
        dp1 = (da + 1) % p_ord
        dm1 = (da - 1) % p_ord
        we = np.arange(0, mod_w, 2, dtype=np.int64)
        wo = np.arange(1, mod_w, 2, dtype=np.int64)
        half = mod_w >> 1
        qe = [(we >> 1) + c * half for c in (0, 1)]
        qo = [(wo >> 1) + c * half for c in (0, 1)]
        ie2 = [(3 * qe[c][None, :] - se) % mod_w for c in (0, 1)]
        io1 = [(3 * qo[c][None, :] + 2) % mod_w for c in (0, 1)]
        io2 = [(qo[c][None, :] + so) % mod_w for c in (0, 1)]
        iters = 70 if d <= 6 else (55 if d <= 8 else (45 if d == 9 else 35))
        for _ in range(iters):
            m0 = np.empty_like(w_mat)
            m1 = np.empty_like(w_mat)
            m0[:, 0::2] = w_mat[:, qe[0]] + z2 * w_mat[da, ie2[0]]
            m0[:, 1::2] = z * (w_mat[dp1, io1[0]] + w_mat[dm1, io2[0]])
            m1[:, 0::2] = w_mat[:, qe[1]] + z2 * w_mat[da, ie2[1]]
            m1[:, 1::2] = z * (w_mat[dp1, io1[1]] + w_mat[dm1, io2[1]])
            mx = np.maximum(m0, m1)
            mn = np.minimum(m0, m1)
            tw = mx * ((1.0 + np.where(mx > 0, mn / mx, 0.0) ** k) ** (1.0 / k))
            w_mat = tw / np.max(tw)

    v_scale = 10**6
    v_int = np.maximum(1, np.rint(v_scale * (w_mat / np.max(w_mat))).astype(np.int64))
    max_v = int(np.max(v_int))
    u = z_frac.numerator
    v = z_frac.denominator
    u2, v2, uv = u * u, v * v, u * v
    guard_ok = (
        int(np.min(v_int)) >= 1
        and max_v <= v_scale
        and max_v * max(v2 + u2, 2 * uv) < (1 << 62)
    )

    a0 = np.empty_like(v_int)
    a1 = np.empty_like(v_int)
    a0[:, 0::2] = v2 * v_int[:, qe[0]] + u2 * v_int[da, ie2[0]]
    a0[:, 1::2] = uv * (v_int[dp1, io1[0]] + v_int[dm1, io2[0]])
    a1[:, 0::2] = v2 * v_int[:, qe[1]] + u2 * v_int[da, ie2[1]]
    a1[:, 1::2] = uv * (v_int[dp1, io1[1]] + v_int[dm1, io2[1]])

    q_r = 10**6
    mx_f = np.maximum(a0, a1).astype(np.float64)
    mn_f = np.minimum(a0, a1).astype(np.float64)
    est = float(
        np.max(
            (mx_f * ((1.0 + (mn_f / mx_f) ** k) ** (1.0 / k)))
            / v_int.astype(np.float64)
        )
    )
    p_r = math.ceil(q_r * est) + 5
    a0_list = a0.ravel().tolist()
    a1_list = a1.ravel().tolist()
    v_list = v_int.ravel().tolist()
    q_r_k = q_r**k
    while True:
        if all(
            q_r_k * (ai**k + bi**k) <= (p_r * vi) ** k
            for ai, bi, vi in zip(a0_list, a1_list, v_list, strict=True)
        ):
            break
        p_r += max(5, p_r // 100000)

    lam_root = arb(p_r) / (arb(v2) * arb(q_r))
    f_arb = lam_root.log() / (arb(2) * LN2)
    f_units = arb_ceil_int(f_arb * arb(UNIT)) + ASYMP_SLACK_UNITS
    guard_ok = guard_ok and bool(arb(f_units) / arb(UNIT) > f_arb)
    return f_units, p_r, q_r, guard_ok


def build_candidate_table(
    ks: list[int],
    f_table: dict[int, list[tuple[Fraction, flint.arb]]],
) -> list[
    tuple[int, str, flint.arb, flint.arb | None, int, flint.arb, float, float, float]
]:
    """Build combined entropy and tilted spectral witness table."""
    witnesses: list[
        tuple[
            int, str, flint.arb, flint.arb | None, int, flint.arb, float, float, float
        ]
    ] = []
    for k in ks:
        if k == 1:
            witnesses.append((1, 'ent', ONE, None, 0, ZERO, 1.0, 0.0, 0.0))
        elif k == 10**9:
            witnesses.append((k, 'ent', HALF, None, 0, ONE, 0.5, 0.0, 1.0))
        else:
            ent_mult_a = arb(k + 1) / arb(2 * k)
            w_coeff_a = ONE - ONE / arb(k)
            witnesses.append(
                (
                    k,
                    'ent',
                    ent_mult_a,
                    None,
                    0,
                    w_coeff_a,
                    (k + 1) / (2.0 * k),
                    0.0,
                    1.0 - 1.0 / k,
                )
            )
            for z, f_ball in f_table[k]:
                if z == Fraction(1, 1):
                    lz_a = ZERO
                    z_sign = 0
                    lz_f = 0.0
                else:
                    lz_a = (arb(z.numerator) / arb(z.denominator)).log() / LN2
                    z_sign = 1 if z > 1 else -1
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
                        1.0 - 1.0 / k,
                    )
                )
    return witnesses


def eval_witness_2d_arb(
    w: tuple[
        int, str, flint.arb, flint.arb | None, int, flint.arb, float, float, float
    ],
    al: flint.arb,
    ah: flint.arb,
    ql: flint.arb,
    qh: flint.arb,
    h_q_hi: flint.arb,
    om_lo: flint.arb,
    c_om_hi: flint.arb,
    l_lo: flint.arb,
    l_hi: flint.arb,
    g_l: flint.arb,
    gamma_a: flint.arb,
    sp: flint.arb,
    tilt_ub: flint.arb,
    omega_is_one: bool,
) -> flint.arb:
    """Certified 256-bit arb upper bound on psi_l(a, p) + gamma*Z(a, p) - l*g_L."""
    k, mode, param_a, lz_a, z_sign, w_coeff_a, _, _, _ = w
    if k == 1:
        lam = gamma_a * sp
        two_lam = arb(2) ** lam
        q_star = two_lam / (ONE + two_lam)
        if q_star > qh:
            q_max_val = h2_arb_pt(qh) + lam * qh
        elif q_star < ql:
            q_max_val = h2_arb_pt(ql) + lam * ql
        else:
            q_max_val = (ONE + two_lam).log() / LN2
        best_c: flint.arb | None = None
        for a_c in (al, ah):
            val = (
                (ONE - a_c) * q_max_val
                + gamma_a * ((a_c - A0) + sp * (a_c - P0))
                - l_lo * g_l
            )
            v_hi = arb(val.upper())
            best_c = v_hi if best_c is None else best_c.max(v_hi)
        return best_c if best_c is not None else arb(100)

    if mode == 'tilt' and omega_is_one and lz_a is not None:
        best_corner: flint.arb | None = None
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
                best_corner = c_hi if best_corner is None else best_corner.max(c_hi)
        return best_corner if best_corner is not None else arb(100)

    if mode == 'ent' or lz_a is None:
        sk_ub = arb((param_a * h_q_hi).upper())
    else:
        if z_sign == 0:
            sk_ub = arb(param_a.upper())
        elif z_sign > 0:
            sk_ub = arb((param_a - ql * lz_a).upper())
        else:
            sk_ub = arb((param_a - qh * lz_a).upper())
        sk_ub = arb(sk_ub.min(h_q_hi).upper())

    inner_ub = h_q_hi - om_lo * (h_q_hi - sk_ub)
    vk_ub = (ONE - al) * inner_ub
    wk_ub = c_om_hi * w_coeff_a
    return arb((vk_ub + l_hi * wk_ub + tilt_ub - l_lo * g_l).upper())


def certify_unconditional_2d(
    l_frac: Fraction,
    sp_frac: Fraction,
    target_frac: Fraction,
    ks: list[int],
    f_table: dict[int, list[tuple[Fraction, flint.arb]]],
) -> tuple[bool, float]:
    """Continuous 256-bit arb 2D certification of clause (b) (5711/10000)."""
    l_arb = arb(l_frac.numerator) / arb(l_frac.denominator)
    g_l = arb(2) * (ONE - ONE / l_arb)
    sp = arb(sp_frac.numerator) / arb(sp_frac.denominator)
    target_arb = arb(target_frac.numerator) / arb(target_frac.denominator)
    target_per_l = target_arb / l_arb
    l_max = ONE / g_l

    witnesses = build_candidate_table(ks, f_table)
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
            sk, wc = hq_a, 0.0
        elif k == 10**9:
            sk, wc = 0.5 * hq_a, 1.0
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
        hm = h2_float(q_mid)
        sk = np.where(is_ent, p_flt * hm, np.minimum(hm, p_flt - q_mid * lz_flt))
        vals = (1.0 - a_mid) * (
            hm - om_mid * (hm - sk)
        ) + l_mid * c_mid * om_mid * wc_flt
        top = np.argpartition(vals, 4)[:4]
        top = top[np.argsort(vals[top])]
        return [int(idx) for idx in top]

    def verify_2d_for_l(
        l_lo: flint.arb, l_hi: flint.arb, gamma_q: Fraction
    ) -> tuple[bool, flint.arb, float]:
        gamma_a = arb(gamma_q.numerator) / arb(gamma_q.denominator)
        l_mid_f = float(((l_lo + l_hi) * HALF).mid())
        n0 = 8
        stack = [
            (
                arb(ia) / arb(n0),
                arb(ia + 1) / arb(n0),
                arb(iq) / arb(n0),
                arb(iq + 1) / arb(n0),
                0,
            )
            for ia in range(n0)
            for iq in range(n0)
        ]
        worst_a = arb(-100)
        while stack:
            al, ah, ql, qh, depth = stack.pop()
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
            certified = False
            best_ub = arb(100)
            for w_idx in rank_witnesses_2d(a_mid_f, q_mid_f, l_mid_f):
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
                    worst_a = worst_a.max(arb((l_arb * ub).upper()))
                    break
            if certified:
                continue
            if depth >= 11:
                p_mid_f = a_mid_f + (1.0 - a_mid_f) * q_mid_f
                return (
                    False,
                    arb((l_arb * best_ub).upper()),
                    (a_mid_f - 0.4) + sp_flt * (p_mid_f - p0_flt),
                )
            am = (al + ah) * HALF
            qm = (ql + qh) * HALF
            stack.extend(
                [
                    (al, am, ql, qm, depth + 1),
                    (al, am, qm, qh, depth + 1),
                    (am, ah, ql, qm, depth + 1),
                    (am, ah, qm, qh, depth + 1),
                ]
            )
        return True, worst_a, 0.0

    l_pts = [ZERO]
    cur = Fraction(0)
    l_max_f = float(l_max.upper()) + 1e-6
    while float(cur) < l_max_f:
        cur = cur + (Fraction(1, 64) if 0.20 <= float(cur) <= 0.36 else Fraction(1, 32))
        l_pts.append(arb(cur.numerator) / arb(cur.denominator))

    l_stack = [(l_pts[i], l_pts[i + 1], 0) for i in range(len(l_pts) - 1)]
    global_max = arb(-100)
    while l_stack:
        l_lo, l_hi, l_depth = l_stack.pop()
        gamma_q = suggest_gamma(float(((l_lo + l_hi) * HALF).mid()))
        ok, worst_a, fail_z = verify_2d_for_l(l_lo, l_hi, gamma_q)
        if not ok and float((l_hi - l_lo).mid()) <= 0.008:
            g_lo = max(Fraction(0), gamma_q - Fraction(1, 5))
            g_hi = gamma_q + Fraction(1, 5)
            g_cur = gamma_q
            for _ in range(10):
                if fail_z > 0:
                    g_hi = g_cur
                elif fail_z < 0:
                    g_lo = g_cur
                else:
                    break
                g_cur = (g_lo + g_hi) / 2
                ok, worst_a, fail_z = verify_2d_for_l(l_lo, l_hi, g_cur)
                if ok:
                    gamma_q = g_cur
                    break
        if ok:
            global_max = global_max.max(worst_a)
        elif l_depth < 12:
            lm = (l_lo + l_hi) * HALF
            l_stack.append((l_lo, lm, l_depth + 1))
            l_stack.append((lm, l_hi, l_depth + 1))
        else:
            return False, float(worst_a.upper())
    return bool(l_pts[-1] > l_max and global_max < target_arb), float(
        global_max.upper()
    )


def certify_height_1d(
    a0_frac: Fraction,
    l_frac: Fraction,
    target_frac: Fraction,
    ks: list[int],
    f_table: dict[int, list[tuple[Fraction, flint.arb]]],
) -> tuple[bool, float]:
    """Continuous 256-bit arb 1D certification of clause (c) at given (a_0, L, target)."""
    l_arb = arb(l_frac.numerator) / arb(l_frac.denominator)
    g_l = arb(2) * (ONE - ONE / l_arb)
    a0 = arb(a0_frac.numerator) / arb(a0_frac.denominator)
    target_arb = arb(target_frac.numerator) / arb(target_frac.denominator)
    target_per_l = target_arb / l_arb
    l_max = ONE / g_l

    witnesses = build_candidate_table(ks, f_table)
    is_ent = np.array([w[1] == 'ent' for w in witnesses], dtype=bool)
    p_flt = np.array([w[6] for w in witnesses], dtype=np.float64)
    lz_flt = np.array([w[7] for w in witnesses], dtype=np.float64)
    wc_flt = np.array([w[8] for w in witnesses], dtype=np.float64)

    p0_f = float(P0.mid())
    a0_f = float(a0_frac)
    as_f = np.linspace(0.0, p0_f, 301)
    v_f = np.zeros((len(as_f), len(ks)))
    w_f = np.zeros((len(as_f), len(ks)))
    for ia, a in enumerate(as_f):
        q = max(0.0, (p0_f - a) / (1.0 - a))
        hq = h2_float(q)
        for ik, k in enumerate(ks):
            if k == 1:
                v_f[ia, ik], w_f[ia, ik] = (1.0 - a) * hq, 0.0
            elif k == 10**9:
                v_f[ia, ik], w_f[ia, ik] = 0.5 * (1.0 - a) * hq, 1.0
            else:
                sk = min(
                    (k + 1) / (2.0 * k) * hq,
                    min(
                        float(fb.mid()) - q * math.log2(float(z))
                        for z, fb in f_table[k]
                    ),
                )
                v_f[ia, ik], w_f[ia, ik] = (1.0 - a) * sk, 1.0 - 1.0 / k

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
        hm = h2_float(q_mid)
        sk = np.where(is_ent, p_flt * hm, np.minimum(hm, p_flt - q_mid * lz_flt))
        vals = (1.0 - a_mid) * sk + l_mid * wc_flt
        top = np.argpartition(vals, 4)[:4]
        top = top[np.argsort(vals[top])]
        return [int(idx) for idx in top]

    p0_top = arb(647) / arb(1024)

    def verify_1d_for_l(
        l_lo: flint.arb, l_hi: flint.arb, gamma_q: Fraction
    ) -> tuple[bool, flint.arb, float]:
        gamma_a = arb(gamma_q.numerator) / arb(gamma_q.denominator)
        l_mid_f = float(((l_lo + l_hi) * HALF).mid())
        n0 = 32
        stack = [
            (p0_top * arb(i) / arb(n0), p0_top * arb(i + 1) / arb(n0), 0)
            for i in range(n0)
        ]
        worst_a = arb(-100)
        while stack:
            al, ah, dep = stack.pop()
            q_hi_pt = arb(((P0 - al) / (ONE - al)).upper()).min(ONE)
            q_lo_pt = arb(((P0 - ah) / (ONE - ah)).lower()).max(ZERO)
            h_q_hi = h2_upper(q_lo_pt, q_hi_pt)
            one_minus_a_hi = ONE - al
            tilt_ub = gamma_a * (ah - a0)
            a_mid_f = float(((al + ah) * HALF).mid())
            certified = False
            best_ub = arb(100)
            for w_idx in rank_witnesses_1d(a_mid_f, l_mid_f):
                _k, mode, param_a, lz_a, _z_sign, w_coeff_a, _, _, _ = witnesses[w_idx]
                if mode == 'tilt' and lz_a is not None:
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
                    ub = arb(
                        (
                            one_minus_a_hi * sk_ub
                            + l_hi * w_coeff_a
                            + tilt_ub
                            - l_lo * g_l
                        ).upper()
                    )
                if ub < best_ub:
                    best_ub = ub
                if ub < target_per_l:
                    certified = True
                    worst_a = worst_a.max(arb((l_arb * ub).upper()))
                    break
            if certified:
                continue
            if dep >= 14:
                return False, arb((l_arb * best_ub).upper()), a_mid_f - a0_f
            am = (al + ah) * HALF
            stack.append((al, am, dep + 1))
            stack.append((am, ah, dep + 1))
        return True, worst_a, 0.0

    l_pts = [ZERO]
    cur = Fraction(0)
    l_max_f = float(l_max.upper()) + 1e-6
    while float(cur) < l_max_f:
        cur = cur + Fraction(1, 32)
        l_pts.append(arb(cur.numerator) / arb(cur.denominator))

    l_stack = [(l_pts[i], l_pts[i + 1], 0) for i in range(len(l_pts) - 1)]
    global_max = arb(-100)
    while l_stack:
        l_lo, l_hi, dep = l_stack.pop()
        gq = suggest_gamma(float(((l_lo + l_hi) * HALF).mid()))
        ok, wa, fail_z = verify_1d_for_l(l_lo, l_hi, gq)
        if not ok and float((l_hi - l_lo).mid()) <= 0.008:
            g_lo = max(Fraction(0), gq - Fraction(1, 5))
            g_hi = gq + Fraction(1, 5)
            g_cur = gq
            for _ in range(10):
                if fail_z > 0:
                    g_hi = g_cur
                elif fail_z < 0:
                    g_lo = g_cur
                else:
                    break
                g_cur = (g_lo + g_hi) / 2
                ok, wa, fail_z = verify_1d_for_l(l_lo, l_hi, g_cur)
                if ok:
                    gq = g_cur
                    break
        if ok:
            global_max = global_max.max(wa)
        elif dep < 14:
            lm = (l_lo + l_hi) * HALF
            l_stack.append((l_lo, lm, dep + 1))
            l_stack.append((lm, l_hi, dep + 1))
        else:
            return False, float(wa.upper())
    return bool(p0_top > P0 and l_pts[-1] > l_max and global_max < target_arb), float(
        global_max.upper()
    )


def main() -> int:
    """Run all L13633 verification checks."""
    parser = evidence_parser('Verify L13633: spectral H1 band-residence bounds.')
    args = parser.parse_args()
    chk = Checker()

    # Check 1: fundamental constants and Corollary 1.1
    q_25 = (P0 - A0) / (ONE - A0)
    s_star = (ONE - A0) * h2_arb_pt(q_25)
    wmax_a = arb(10000) / arb(5711)
    chk.check(
        'Fundamental constants and window-max exponent 10000/5711 > 7/4',
        bool(arb('1.584962500721') < ALPHA < arb('1.584962500722'))
        and bool(arb('0.630929753571') < P0 < arb('0.630929753572'))
        and bool(arb('0.576850677961') < s_star < arb('0.576850677962'))
        and bool(wmax_a > arb(7) / arb(4))
        and bool(arb('1.7510068289') < wmax_a < arb('1.7510068290')),
    )

    # Check 2: audit all 420 retained spectral records in 256-bit arb
    asset_path = (
        Path(__file__).resolve().parent
        / 'assets'
        / 'spectral_h1_certificate_summary.json'
    )
    summary = json.loads(asset_path.read_text(encoding='utf-8'))
    records = summary['spectral_menu']['records']
    counts = summary['spectral_menu']['counts']
    f_table_asset: dict[int, list[tuple[Fraction, flint.arb]]] = {k: [] for k in KS_FIN}
    rec_ok = len(records) == 420 and counts == {'7': 105, '8': 180, '9': 108, '10': 27}
    for rec in records:
        k = int(rec['k'])
        zf = Fraction(rec['z'])
        v2 = zf.denominator * zf.denominator
        lam_a = arb(int(rec['p_R'])) / (arb(v2) * arb(int(rec['q_R'])))
        f_a = lam_a.log() / (arb(2) * LN2)
        recomputed = arb_ceil_int(f_a * arb(UNIT)) + ASYMP_SLACK_UNITS
        if recomputed != int(rec['F_bar_units_1e12']):
            rec_ok = False
        f_table_asset[k].append((zf, arb(int(rec['F_bar_units_1e12'])) / arb(UNIT)))
    chk.check('Retained 420-pair spectral asset passes 256-bit arb audit', rec_ok)

    ks = [1, *KS_FIN, 10**9]
    if args.quick:
        # Live zero-float d = 7 spot certifications + live continuous 1D arb proof of clause (c.3)
        stored_map = {
            (int(r['k']), str(r['z'])): int(r['F_bar_units_1e12']) for r in records
        }
        spot_ok = True
        for k_val, zf in (
            (2, Fraction(1, 5)),
            (4, Fraction(2, 5)),
            (8, Fraction(1, 1)),
        ):
            f_u, _p, _q, g_ok = certify_base2_spectral(7, zf, k_val)
            ref_u = stored_map[(k_val, f'{zf.numerator}/{zf.denominator}')]
            if not (g_ok and abs(f_u - ref_u) <= 10**5):
                spot_ok = False
        chk.check(
            'Live zero-float d=7 Base-2 certifications match retained asset', spot_ok
        )

        ok_c3, ub_c3 = certify_height_1d(
            Fraction(89, 200),
            Fraction(89, 50),
            Fraction(4773, 10000),
            ks,
            f_table_asset,
        )
        chk.check(
            f'Live continuous 256-bit arb proof of clause (c.3) a_0=89/200 ({ub_c3:.8f} < 4773/10000)',
            ok_c3,
        )
        t1 = summary['theorem1']
        t2 = summary['theorem2']
        chk.check(
            'Retained theorem1/theorem2 summary targets satisfied strictly',
            float(t1['certified_upper_float']) < 5711 / 10000
            and float(t2[0]['certified_upper_float']) < 557 / 1000
            and float(t2[1]['certified_upper_float']) < 4999 / 10000
            and float(t2[2]['certified_upper_float']) < 1249 / 2500
            and float(t2[3]['certified_upper_float']) < 4773 / 10000,
        )
    else:
        # Full mode: recompute all 420 spectral pairs live + all 5 continuous 256-bit arb proofs
        f_table_live: dict[int, list[tuple[Fraction, flint.arb]]] = {
            k: [] for k in KS_FIN
        }
        all_guards = True
        for k in KS_FIN:
            c_k = (2.0 ** (1.0 - 1.0 / k)) - 1.0
            zc_k = c_k / (1.0 + math.sqrt(max(0.0, 1.0 - c_k * c_k)))
            for zf in ZS_FRAC:
                zf_flt = float(zf)
                if (k, zf) in PEAK_D10:
                    d_use = 10
                elif (k in (2, 3, 4, 5, 6) and 0.44 <= zf_flt <= 0.62) or (
                    k in (6, 8, 10, 12, 14, 16, 18, 20, 24, 32, 48)
                    and abs(zf_flt - zc_k) <= 0.08
                    and 0.48 <= zf_flt <= 0.85
                ):
                    d_use = 9
                elif 0.45 <= zf_flt <= 0.85:
                    d_use = 8
                else:
                    d_use = 7
                f_u, _p, _q, g_ok = certify_base2_spectral(d_use, zf, k)
                all_guards = all_guards and g_ok
                f_table_live[k].append((zf, arb(f_u) / arb(UNIT)))
        chk.check(
            'Full 420-pair Base-2 spectral certification (d in {7, 8, 9, 10})',
            all_guards,
        )

        ok_b, ub_b = certify_unconditional_2d(
            Fraction(703, 500),
            Fraction(-183, 250),
            Fraction(5711, 10000),
            ks,
            f_table_live,
        )
        chk.check(f'Clause (b) continuous 2D arb proof ({ub_b:.8f} < 5711/10000)', ok_b)

        cases_c = (
            (
                'Clause (c.1) a_0=2/5',
                Fraction(2, 5),
                Fraction(187, 100),
                Fraction(557, 1000),
            ),
            (
                'Clause (c.2) a_0=541/1250',
                Fraction(541, 1250),
                Fraction(363, 200),
                Fraction(4999, 10000),
            ),
            (
                'Clause (c.2) a_0=433/1000',
                Fraction(433, 1000),
                Fraction(363, 200),
                Fraction(1249, 2500),
            ),
            (
                'Clause (c.3) a_0=89/200',
                Fraction(89, 200),
                Fraction(89, 50),
                Fraction(4773, 10000),
            ),
        )
        for label, a0_f, l_f, tgt_f in cases_c:
            ok_c, ub_c = certify_height_1d(a0_f, l_f, tgt_f, ks, f_table_live)
            chk.check(f'{label} continuous 1D arb proof ({ub_c:.8f} < {tgt_f})', ok_c)

    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
