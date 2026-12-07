"""Executable zero-float certification for L13632: beta = 9219/10000.

Verifies:
  1. Fundamental constants (256-bit flint.arb) and exact rational corollary
     inequalities (10000/9219 > 13/12, 12/13 > 9219/10000, 781/9219 > 1/12,
     609961/92190000 > 1/152).
  2. Retained summary asset (assets/spectral_certificate_summary.json):
     re-derives every stored Base-3 and Base-2 sample rate from (p_R, q_R)
     in 256-bit arb with +10^-8 slack, and checks nu < 9219/10000.
  3. Live zero-float spectral certifications:
     - --quick: live d = 8 Base-2 (k=2, z=13/10) and d = 5 Base-3
       (k=2, y=21/50), (k=3, y=21/50) certifications.
     - full mode: all 273 Base-2 (d = 8, 9) + all 11 Base-3 (d = 5, 6)
       certifications + complete 2810 x 4000 exact integer dual certificate.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import flint
import numpy as np

from tools import Checker, evidence_parser

flint.ctx.prec = 256
UNIT = 10**12
L_HORIZON = Fraction(44, 25)
G_L = Fraction(2) * (Fraction(1) - Fraction(1) / L_HORIZON)  # 19/22
P0 = Fraction(63092, 100000)  # 15773/25000
RESERVE_E = Fraction(1, 10**6)
ASYMP_SLACK_UNITS = 10**4  # +10^-8 slack
TARGET_BETA = Fraction(9219, 10000)
TARGET_ETA = Fraction(1) - TARGET_BETA

ALPHA_LO_U = 1584962500721
ALPHA_UP_U = 1584962500722
ALPHA_LOW = Fraction(ALPHA_LO_U, UNIT)
ALPHA_UP = Fraction(ALPHA_UP_U, UNIT)

FINITE_ORDERS = (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 48)
BASE2_TILTS = (
    Fraction(1, 2),
    Fraction(3, 4),
    Fraction(1, 1),
    Fraction(6, 5),
    Fraction(5, 4),
    Fraction(13, 10),
    Fraction(33, 25),
    Fraction(27, 20),
    Fraction(69, 50),
    Fraction(7, 5),
    Fraction(29, 20),
    Fraction(3, 2),
    Fraction(8, 5),
    Fraction(17, 10),
    Fraction(7, 4),
    Fraction(9, 5),
    Fraction(19, 10),
    Fraction(2, 1),
    Fraction(11, 5),
    Fraction(5, 2),
    Fraction(3, 1),
)
BASE2_D9_UPGRADES = {
    (k, z)
    for k in (4, 5, 6, 8, 12, 16, 24, 32)
    for z in (
        Fraction(33, 25),
        Fraction(27, 20),
        Fraction(69, 50),
        Fraction(7, 5),
        Fraction(17, 10),
        Fraction(9, 5),
        Fraction(19, 10),
        Fraction(2, 1),
    )
}
BASE3_SPECS = (
    (2, Fraction(17, 50), 6),
    (2, Fraction(9, 25), 6),
    (2, Fraction(19, 50), 6),
    (2, Fraction(21, 50), 5),
    (3, Fraction(9, 25), 6),
    (3, Fraction(3, 8), 6),
    (3, Fraction(39, 100), 6),
    (3, Fraction(21, 50), 5),
    (4, Fraction(2, 5), 6),
    (4, Fraction(41, 100), 6),
    (4, Fraction(21, 50), 6),
)


def arb_ceil_int(x: flint.arb) -> int:
    """Return a certified integer ceiling >= sup(x)."""
    n = math.floor(float(x.upper()))
    while not (flint.arb(n) >= x):
        n += 1
    return n


def arb_floor_int(x: flint.arb) -> int:
    """Return a certified integer floor <= inf(x)."""
    n = math.ceil(float(x.lower()))
    while not (flint.arb(n) <= x):
        n -= 1
    return n


def ceil_div(a: int, b: int) -> int:
    """Exact integer ceiling division for b > 0."""
    return -((-a) // b)


def floor_frac(f: Fraction) -> int:
    """Exact integer floor of a rational number."""
    return f.numerator // f.denominator


def cube_2limb_int64(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Compute exact (hi, lo) with x^3 == hi * 2^24 + lo for 0 <= x < 2^24."""
    mask = (1 << 24) - 1
    x2 = x * x
    q = x2 >> 24
    r = x2 & mask
    rx = r * x
    hi = q * x + (rx >> 24)
    lo = rx & mask
    return hi, lo


def fourth_power_3limb_int64(
    x: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Compute exact (hi, mid, lo) with x^4 == hi*2^42 + mid*2^21 + lo for 0 <= x < 2^21."""
    mask21 = (1 << 21) - 1
    x2 = x * x
    q = x2 >> 21
    r = x2 & mask21
    rr = r * r
    lo = rr & mask21
    mid_raw = 2 * q * r + (rr >> 21)
    mid = mid_raw & mask21
    hi = q * q + (mid_raw >> 21)
    return hi, mid, lo


def certify_base2_spectral(
    d_max: int, z_frac: Fraction, k: int
) -> tuple[int, int, int, bool]:
    """Zero-float exact integer Base-2 spectral certification via L13630 clause (c)."""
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
        iters = 70 if d <= 6 else (50 if d <= 8 else 40)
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

    ln2 = flint.arb(2).log()
    lam_root = flint.arb(p_r) / (flint.arb(v2) * flint.arb(q_r))
    f_arb = lam_root.log() / (2 * ln2)
    f_units = arb_ceil_int(f_arb * UNIT) + ASYMP_SLACK_UNITS
    return f_units, p_r, q_r, guard_ok


def certify_base3_spectral(
    d_max: int, y_frac: Fraction, k: int
) -> tuple[int, int, int, bool]:
    """Zero-FFT factored exact integer Base-3 spectral certification via L13631 clause (c)."""
    y = float(y_frac)
    w_mat = np.ones((1, 1), dtype=np.float64)
    for d in range(3, d_max + 1):
        mod_w = 3**d
        mod_lift = 3 ** (d + 1)
        p_ord = 2 * (3**d)
        w_mat = (
            np.ones((p_ord, mod_w), dtype=np.float64)
            if d == 3
            else np.tile(w_mat, (3, 3))
        )
        yp = math.exp(p_ord * math.log(y)) if p_ord * math.log(y) > -700 else 0.0
        wt = np.zeros(p_ord, dtype=np.float64)
        wt[0] = (
            (1.0 - y)
            * (
                math.exp((p_ord - 1) * math.log(y))
                if (p_ord - 1) * math.log(y) > -700
                else 0.0
            )
            / (1.0 - yp)
        )
        for e in range(1, p_ord):
            lv = (e - 1) * math.log(y)
            if lv > -700:
                wt[e] = (1.0 - y) * math.exp(lv) / (1.0 - yp)
        pow2 = np.array([pow(2, e, mod_lift) for e in range(p_ord)], dtype=np.int64)
        f_wt = np.fft.rfft(wt)
        qs = np.arange(p_ord // 2 + 1, dtype=np.float64)
        agp = [gp for gp in range(p_ord) if wt[gp] > 1e-13]
        da = np.arange(p_ord, dtype=np.int64)[:, None]
        wa = np.arange(mod_w, dtype=np.int64)[None, :]
        p2d = pow2[:, None]
        tables: list[list[tuple[np.ndarray, np.ndarray]]] = [[] for _ in range(3)]
        phases: list[np.ndarray] = []
        for gp in agp:
            phases.append(wt[gp] * np.exp(2j * math.pi * qs * gp / p_ord))
            p2gp = int(pow2[gp])
            for c_val in range(3):
                num = (p2d - 1 + p2gp * (wa + c_val * mod_w)) % mod_lift
                tables[c_val].append(((num % 3) == 0, (num // 3) % mod_w))
        iters = 60 if d <= 4 else (45 if d == 5 else 26)
        for _ in range(iters):
            ms: list[np.ndarray] = []
            for c_val in range(3):
                f_acc = np.zeros((p_ord // 2 + 1, mod_w), dtype=np.complex128)
                for gi, (mask, w_new) in enumerate(tables[c_val]):
                    f_acc += phases[gi][:, None] * np.fft.rfft(
                        np.where(mask, w_mat[da, w_new], 0.0), axis=0
                    )
                ms.append(
                    np.maximum(
                        np.fft.irfft(f_wt[:, None] * f_acc, n=p_ord, axis=0), 0.0
                    )
                )
            mx = np.maximum(np.maximum(ms[0], ms[1]), ms[2])
            s_pow = np.zeros_like(mx)
            for m_arr in ms:
                s_pow += np.where(mx > 0, (m_arr / mx) ** k, 0.0)
            tw = mx * (s_pow ** (1.0 / k))
            w_mat = tw / np.max(tw)

    mod_w = 3**d_max
    mod_lift = 3 ** (d_max + 1)
    p_ord = 2 * (3**d_max)
    v_scale = 2 * 10**6
    v_int = np.maximum(1, np.rint(v_scale * (w_mat / np.max(w_mat))).astype(np.int64))
    max_v = int(np.max(v_int))

    k_cut = 16 if y <= 0.395 else 18
    w_1 = 14 * 10**5
    w_p = w_1 * w_1
    y_arb = flint.arb(y_frac.numerator) / flint.arb(y_frac.denominator)
    denom_arb = 1 - (y_arb**p_ord)
    w_bar = [0] + [
        arb_ceil_int(w_1 * ((1 - y_arb) * (y_arb ** (e - 1))) / denom_arb)
        for e in range(1, k_cut + 1)
    ]
    sum_wbar = sum(w_bar)
    s_head_arb = (1 - (y_arb**k_cut)) / denom_arb
    tail_mass_arb = 1 - s_head_arb * s_head_arb
    tail_int = arb_ceil_int(w_p * tail_mass_arb * max_v)
    guard_ok = (
        int(np.min(v_int)) >= 1
        and max_v <= v_scale
        and k_cut < p_ord
        and bool(denom_arb > 0)
        and bool(tail_mass_arb > 0)
        and sum_wbar * sum_wbar * max_v + tail_int + w_p < (1 << 62)
    )

    pow2 = np.array([pow(2, e, mod_lift) for e in range(p_ord)], dtype=np.int64)
    da = np.arange(p_ord, dtype=np.int64)[:, None]
    wa = np.arange(mod_w, dtype=np.int64)[None, :]
    p2d = pow2[:, None]

    us: list[np.ndarray] = []
    for c_val in range(3):
        s_c = np.zeros((p_ord, mod_w), dtype=np.int64)
        for gp in range(1, k_cut + 1):
            p2gp = int(pow2[gp])
            num = (p2d - 1 + p2gp * (wa + c_val * mod_w)) % mod_lift
            mask = (num % 3) == 0
            w_new = (num // 3) % mod_w
            b_arr = np.where(mask, v_int[da, w_new], 0)
            s_c += w_bar[gp] * np.roll(b_arr, -gp, axis=0)
        acc = np.zeros((p_ord, mod_w), dtype=np.int64)
        for g in range(1, k_cut + 1):
            acc += w_bar[g] * np.roll(s_c, g, axis=0)
        us.append((acc + tail_int + (w_p - 1)) // w_p)

    max_u = max(int(np.max(u_arr)) for u_arr in us)
    q_r = 10**8
    if k == 2:
        guard_ok = guard_ok and (3 * max_u * max_u < (1 << 62))
        lhs = us[0] * us[0] + us[1] * us[1] + us[2] * us[2]
        est = float(
            np.max((np.sqrt(lhs.astype(np.float64)) + 1.0) / v_int.astype(np.float64))
        )
        p_r = math.ceil(q_r * est) + 200
        while True:
            guard_ok = guard_ok and (p_r * max_v < (1 << 62))
            c_lo = (p_r * v_int) // q_r
            guard_ok = guard_ok and (int(np.max(c_lo)) ** 2 < (1 << 62))
            if bool(np.all(lhs <= c_lo * c_lo)):
                break
            p_r += max(500, p_r // 10000)
    elif k == 3:
        guard_ok = guard_ok and (max_u < (1 << 24))
        h0, l0 = cube_2limb_int64(us[0])
        h1, l1 = cube_2limb_int64(us[1])
        h2, l2 = cube_2limb_int64(us[2])
        mask24 = (1 << 24) - 1
        lsum = l0 + l1 + l2
        hsum = h0 + h1 + h2 + (lsum >> 24)
        lsum = lsum & mask24
        lhs_f = hsum.astype(np.float64) * float(1 << 24) + lsum.astype(np.float64)
        est = float(np.max(((lhs_f ** (1.0 / 3.0)) + 1.0) / v_int.astype(np.float64)))
        p_r = math.ceil(q_r * est) + 200
        while True:
            guard_ok = guard_ok and (p_r * max_v < (1 << 62))
            c_lo = (p_r * v_int) // q_r
            guard_ok = guard_ok and (int(np.max(c_lo)) < (1 << 24))
            hc, lc = cube_2limb_int64(c_lo)
            if bool(np.all((hsum < hc) | ((hsum == hc) & (lsum <= lc)))):
                break
            p_r += max(500, p_r // 10000)
    else:
        guard_ok = guard_ok and (max_u < (1 << 21))
        h0, m0, l0 = fourth_power_3limb_int64(us[0])
        h1, m1, l1 = fourth_power_3limb_int64(us[1])
        h2, m2, l2 = fourth_power_3limb_int64(us[2])
        mask21 = (1 << 21) - 1
        lsum = l0 + l1 + l2
        msum = m0 + m1 + m2 + (lsum >> 21)
        lsum = lsum & mask21
        hsum = h0 + h1 + h2 + (msum >> 21)
        msum = msum & mask21
        lhs_f = (
            hsum.astype(np.float64) * float(1 << 42)
            + msum.astype(np.float64) * float(1 << 21)
            + lsum.astype(np.float64)
        )
        est = float(np.max(((lhs_f**0.25) + 1.0) / v_int.astype(np.float64)))
        p_r = math.ceil(q_r * est) + 200
        while True:
            guard_ok = guard_ok and (p_r * max_v < (1 << 62))
            c_lo = (p_r * v_int) // q_r
            guard_ok = guard_ok and (int(np.max(c_lo)) < (1 << 21))
            hc, mc, lc = fourth_power_3limb_int64(c_lo)
            if bool(
                np.all(
                    (hsum < hc)
                    | ((hsum == hc) & ((msum < mc) | ((msum == mc) & (lsum <= lc))))
                )
            ):
                break
            p_r += max(500, p_r // 10000)

    ln2 = flint.arb(2).log()
    lam_root = flint.arb(p_r) / flint.arb(q_r)
    f3_arb = (y_arb / (1 - y_arb)).log() / ln2 + lam_root.log() / (2 * ln2)
    f3_units = arb_ceil_int(f3_arb * UNIT) + ASYMP_SLACK_UNITS
    return f3_units, p_r, q_r, guard_ok


def check_constants_and_corollaries(chk: Checker) -> None:
    """Certify fundamental constants and all exact rational corollary inequalities."""
    ln2 = flint.arb(2).log()
    alpha = flint.arb(3).log() / ln2
    a_lo = flint.arb(ALPHA_LOW.numerator) / flint.arb(ALPHA_LOW.denominator)
    a_up = flint.arb(ALPHA_UP.numerator) / flint.arb(ALPHA_UP.denominator)
    p0_arb = flint.arb(P0.numerator) / flint.arb(P0.denominator)
    rho0 = Fraction(1) - L_HORIZON * (Fraction(1) - ALPHA_UP * P0)
    arr_test = np.array([-10, -3, -1, 0, 1, 3, 10], dtype=np.int64)

    chk.check('256-bit arb enclosure of log2 3', bool(a_lo < alpha < a_up))
    chk.check(
        'p_0, rho_0, split 8/25, and 1/g_L < 6/5',
        bool(a_up * p0_arb < 1)
        and Fraction(9, 10) < rho0 < Fraction(1)
        and bool(2 * a_lo * (flint.arb(8) / flint.arb(25)) > 1)
        and bool(a_up * (flint.arb(8) / flint.arb(25)) < 1)
        and Fraction(1) / G_L < Fraction(6, 5),
    )
    chk.check(
        'NumPy signed floor division semantics',
        bool(
            np.array_equal(
                arr_test // 3, np.array([-4, -1, -1, 0, 0, 1, 3], dtype=np.int64)
            )
        ),
    )

    # Exact rational corollary inequalities + 10-digit downward truncation checks
    wmax = Fraction(1) / TARGET_BETA  # 10000/9219
    slope = TARGET_ETA / TARGET_BETA  # 781/9219
    flat_exp = (TARGET_ETA * TARGET_ETA) / TARGET_BETA  # 609961/92190000
    wmax_a = flint.arb(wmax.numerator) / flint.arb(wmax.denominator)
    slope_a = flint.arb(slope.numerator) / flint.arb(slope.denominator)
    flat_a = flint.arb(flat_exp.numerator) / flint.arb(flat_exp.denominator)
    chk.check(
        'Corollaries: 10000/9219 > 13/12, 12/13 > 9219/10000, 781/9219 > 1/12, eta > 0.0771, L13496 > 1/152',
        wmax == Fraction(10000, 9219)
        and wmax > Fraction(13, 12)
        and Fraction(12, 13) > TARGET_BETA
        and slope == Fraction(781, 9219)
        and slope > Fraction(1, 12)
        and Fraction(771, 10000) < TARGET_ETA
        and flat_exp == Fraction(609961, 92190000)
        and flat_exp > Fraction(1, 152)
        and bool(flint.arb('1.0847163466') < wmax_a < flint.arb('1.0847163467'))
        and bool(flint.arb('0.0847163466') < slope_a < flint.arb('0.0847163467'))
        and bool(flint.arb('0.0066163466') < flat_a < flint.arb('0.0066163467')),
    )


def check_retained_summary_asset(chk: Checker) -> dict[str, object]:
    """Audit assets/spectral_certificate_summary.json in 256-bit flint.arb."""
    asset_path = (
        Path(__file__).resolve().parent / 'assets' / 'spectral_certificate_summary.json'
    )
    data = json.loads(asset_path.read_text(encoding='utf-8'))
    ln2 = flint.arb(2).log()

    # Check exact nu arithmetic from R_bar_units
    r_bar = Fraction(int(data['R_bar_units']), UNIT)
    nu = L_HORIZON * (r_bar + RESERVE_E)
    chk.check(
        'Retained R_bar and exact nu < 9219/10000',
        r_bar == Fraction(523769205109, 10**12)
        and nu == Fraction(5761472256199, 6250000000000)
        and str(nu) == data['nu_exact']
        and nu < TARGET_BETA
        and int(data['multiplier_intervals']) == 2810
        and int(data['cells']) == 4000
        and int(data['max_int64_intermediate']) < (1 << 62),
    )

    # Re-derive every stored Base-3 rate from (p_R, q_R) in 256-bit arb
    b3_ok = len(data['base3_rates']) == len(BASE3_SPECS)
    for row in data['base3_rates']:
        yf = Fraction(row['y'])
        y_a = flint.arb(yf.numerator) / flint.arb(yf.denominator)
        lam_a = flint.arb(int(row['p_R'])) / flint.arb(int(row['q_R']))
        f3_a = (y_a / (1 - y_a)).log() / ln2 + lam_a.log() / (2 * ln2)
        recomputed = arb_ceil_int(f3_a * UNIT) + ASYMP_SLACK_UNITS
        if recomputed != int(row['base3_rate_units']):
            b3_ok = False
    chk.check(
        'Retained 11 Base-3 rates match 256-bit arb conversion from (p_R, q_R)', b3_ok
    )

    # Re-derive every stored Base-2 sample rate from (p_R, q_R) in 256-bit arb
    b2_ok = True
    for key, row in data['base2_sample_rates'].items():
        _k_str, z_str = key.split('_', 1)
        zf = Fraction(z_str)
        v2 = zf.denominator * zf.denominator
        lam_a = flint.arb(int(row['p_R'])) / (
            flint.arb(v2) * flint.arb(int(row['q_R']))
        )
        f2_a = lam_a.log() / (2 * ln2)
        recomputed = arb_ceil_int(f2_a * UNIT) + ASYMP_SLACK_UNITS
        if recomputed != int(row['F_bar_units']):
            b2_ok = False
    chk.check(
        'Retained 3 Base-2 sample rates match 256-bit arb conversion from (p_R, q_R)',
        b2_ok,
    )
    return data


def run_dual_certification_exact(
    b2_rates: dict[int, list[tuple[Fraction, int, int]]],
    b3_rates: dict[int, list[tuple[Fraction, int, int]]],
) -> tuple[int, int, bool]:
    """Run the full 2810 x 4000 exact 64-bit integer Lagrangian dual certificate."""
    n_cells = 4000
    split_idx = 1280  # 8/25
    ln2 = flint.arb(2).log()
    h_up = [0] * (n_cells + 1)
    for i in range(1, n_cells):
        p_a = flint.arb(i) / flint.arb(n_cells)
        h_a = (-p_a * p_a.log() - (1 - p_a) * (1 - p_a).log()) / ln2
        h_up[i] = arb_ceil_int(h_a * UNIT)

    h_cell_up = np.empty(n_cells, dtype=np.int64)
    for i in range(n_cells):
        if i + 1 <= n_cells // 2:
            h_cell_up[i] = h_up[i + 1]
        elif i >= n_cells // 2:
            h_cell_up[i] = h_up[i]
        else:
            h_cell_up[i] = UNIT

    om_lo = np.empty(split_idx, dtype=np.int64)
    om_up = np.empty(split_idx, dtype=np.int64)
    for i in range(split_idx):
        om_lo[i] = min(UNIT, (2 * ALPHA_LO_U * i) // n_cells)
        om_up[i] = min(UNIT, ceil_div(2 * ALPHA_UP_U * (i + 1), n_cells))
    h_low = h_cell_up[:split_idx]
    h_half_low = np.array(
        [
            int(h_low[i]) - (int(h_low[i]) * int(om_lo[i])) // (2 * UNIT)
            for i in range(split_idx)
        ],
        dtype=np.int64,
    )

    idx_a = np.arange(split_idx, n_cells, dtype=np.int64)
    idx_b = idx_a + 1
    c_bar_a = np.maximum(UNIT, (ALPHA_UP_U * idx_a + (n_cells - 1)) // n_cells)
    c_bar_b = np.maximum(UNIT, (ALPHA_UP_U * idx_b + (n_cells - 1)) // n_cells)
    h_hi = h_cell_up[split_idx:]
    h_hi_half = (h_hi + 1) // 2

    branches: list[tuple[int, int, int]] = []
    for k, items in b2_rates.items():
        for _z, f_up_u, log2z_lo_u in items:
            branches.append((k, f_up_u, -log2z_lo_u))
    for k, items in b3_rates.items():
        for _y, f3_up_u, neg_log2y_up_u in items:
            branches.append((k, neg_log2y_up_u, f3_up_u))

    by_k: dict[int, tuple[np.ndarray, np.ndarray]] = {}
    for k in FINITE_ORDERS:
        b_k = [(c_u, s_u) for kk, c_u, s_u in branches if kk == k]
        if b_k:
            by_k[k] = (
                np.array([x[0] for x in b_k], dtype=np.int64)[:, None],
                np.array([x[1] for x in b_k], dtype=np.int64)[:, None],
            )

    intervals: list[tuple[Fraction, Fraction]] = []
    zones = (
        (Fraction(0), Fraction(36, 100), 500),
        (Fraction(36, 100), Fraction(44, 100), 5000),
        (Fraction(44, 100), Fraction(48, 100), 40000),
        (Fraction(48, 100), Fraction(54, 100), 5000),
        (Fraction(54, 100), Fraction(6, 5), 500),
    )
    for z_lo, z_hi, denom in zones:
        i0 = int(z_lo * denom)
        i1 = int(z_hi * denom)
        for i in range(i0, i1):
            intervals.append((Fraction(i, denom), Fraction(i + 1, denom)))

    contiguity_ok = (
        len(intervals) == 2810
        and intervals[0][0] == Fraction(0)
        and intervals[-1][1] == Fraction(6, 5)
        and all(
            intervals[j][1] == intervals[j + 1][0] for j in range(len(intervals) - 1)
        )
    )

    ps_coarse = np.linspace(0.0, 1.0, 1001)
    h_f = np.array(
        [
            0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)
            for p in ps_coarse
        ]
    )
    om_f = np.minimum(1.0, 2.0 * float(ALPHA_UP) * ps_coarse)
    cp_f = np.maximum(1.0, float(ALPHA_UP) * ps_coarse)
    sk_f_dict: dict[int, np.ndarray] = {}
    for k in FINITE_ORDERS:
        sk = ((k + 1.0) / (2.0 * k)) * h_f
        if k in by_k:
            c_arr, s_arr = by_k[k]
            vals = (c_arr / UNIT) + (s_arr / UNIT) * ps_coarse[None, :]
            sk = np.minimum(sk, np.min(vals, axis=0))
        sk_f_dict[k] = sk

    def pick_mu_heuristic(l_hi_f: float) -> int:
        psi = np.minimum(
            h_f, (1.0 - om_f) * h_f + om_f * (0.5 * h_f) + l_hi_f * cp_f * om_f
        )
        for k, sk in sk_f_dict.items():
            psi = np.minimum(
                psi,
                (1.0 - om_f) * h_f + om_f * sk + l_hi_f * cp_f * om_f * (1.0 - 1.0 / k),
            )
        hull: list[tuple[float, float]] = []
        for x, y in zip(ps_coarse, psi, strict=True):
            while len(hull) >= 2:
                x1, y1 = hull[-2]
                x2, y2 = hull[-1]
                if (x2 - x1) * (y - y1) - (y2 - y1) * (x - x1) >= 0.0:
                    hull.pop()
                else:
                    break
            hull.append((float(x), float(y)))
        p0_f = float(P0)
        slope = 0.0
        for idx_h in range(len(hull) - 1):
            x1, y1 = hull[idx_h]
            x2, y2 = hull[idx_h + 1]
            if x1 <= p0_f <= x2:
                slope = (y2 - y1) / (x2 - x1) if x2 > x1 else 0.0
                break
        return max(0, round(-slope * 100000))

    max_obs_int64 = 0
    idx_b_low = np.arange(1, split_idx + 1, dtype=np.int64)
    guard_ok = contiguity_ok

    def eval_interval(
        l_lo: Fraction, l_hi: Fraction, mu_num: int, w_pack: tuple
    ) -> int:
        nonlocal max_obs_int64, guard_ok
        lc_a, lc_b, l_om_low, w_by_k = w_pack
        mu_frac = Fraction(mu_num, 100000)
        mu_u = mu_num * (UNIT // 100000)

        mu_b_low = (mu_u * idx_b_low + (n_cells - 1)) // n_cells
        sup_low = int(
            np.max(np.minimum(h_low + mu_b_low, h_half_low + l_om_low + mu_b_low))
        )

        mu_b_hi = (mu_u * idx_b + (n_cells - 1)) // n_cells
        mu_a_hi = (mu_u * idx_a + (n_cells - 1)) // n_cells
        best_hi = np.minimum(
            h_hi + mu_b_hi, h_hi_half + np.maximum(lc_a + mu_a_hi, lc_b + mu_b_hi)
        )

        for k, (c_arr, s_arr) in by_k.items():
            w_a, w_b = w_by_k[k]
            eff_s = mu_u + s_arr
            prod_max = int(np.max(np.abs(eff_s))) * n_cells
            guard_ok = guard_ok and (prod_max + n_cells < (1 << 62))
            max_obs_int64 = max(max_obs_int64, prod_max)
            term_a = -((-(eff_s * idx_a[None, :])) // n_cells)
            term_b = -((-(eff_s * idx_b[None, :])) // n_cells)
            cand_k = np.min(
                np.maximum(c_arr + term_a + w_a, c_arr + term_b + w_b), axis=0
            )
            best_hi = np.minimum(best_hi, cand_k)

        sup_all = max(sup_low, int(np.max(best_hi)))
        return sup_all - floor_frac((mu_frac * P0 + l_lo * G_L) * UNIT)

    worst_r = -(10**18)
    prev_mu: int | None = None
    refine_floor = 523_680_000_000
    for l_lo, l_hi in intervals:
        lp_num, lp_den = l_hi.numerator, l_hi.denominator
        guard_ok = guard_ok and (lp_num * int(c_bar_b[-1]) + lp_den < (1 << 62))
        lc_a = (lp_num * c_bar_a + (lp_den - 1)) // lp_den
        lc_b = (lp_num * c_bar_b + (lp_den - 1)) // lp_den
        max_obs_int64 = max(max_obs_int64, int(lp_num * int(c_bar_b[-1])))
        l_om_low = (lp_num * om_up + (lp_den - 1)) // lp_den
        w_by_k: dict[int, tuple[np.ndarray, np.ndarray]] = {}
        for k in by_k:
            guard_ok = guard_ok and ((k - 1) * int(lc_b[-1]) + (k - 1) < (1 << 62))
            w_by_k[k] = (
                (((k - 1) * lc_a + (k - 1)) // k)[None, :],
                (((k - 1) * lc_b + (k - 1)) // k)[None, :],
            )
        w_pack = (lc_a, lc_b, l_om_low, w_by_k)

        if (
            prev_mu is not None
            and l_lo >= Fraction(42, 100)
            and l_hi <= Fraction(49, 100)
        ):
            mu0 = prev_mu
        else:
            mu0 = pick_mu_heuristic(float(l_hi))
        best_val = eval_interval(l_lo, l_hi, mu0, w_pack)
        best_mu = mu0
        if best_val > max(refine_floor, worst_r - 80_000_000):
            for step in (4000, 800, 160, 32, 8, 2, 1):
                improved = True
                while improved:
                    improved = False
                    for cand_mu in (best_mu - step, best_mu + step):
                        if cand_mu < 0 or cand_mu > 200000:
                            continue
                        val = eval_interval(l_lo, l_hi, cand_mu, w_pack)
                        if val < best_val:
                            best_val = val
                            best_mu = cand_mu
                            improved = True
        prev_mu = best_mu
        worst_r = max(worst_r, best_val)
    return worst_r, max_obs_int64, guard_ok


def main() -> int:
    """Run all L13632 verification checks."""
    parser = evidence_parser('Verify L13632: unconditional beta = 9219/10000.')
    args = parser.parse_args()
    chk = Checker()
    check_constants_and_corollaries(chk)
    summary = check_retained_summary_asset(chk)

    if args.quick:
        # Live zero-float spot checks matching retained Base-2 (d=8) and Base-3 (d=5) rates
        f2_u, _p2, _q2, g2 = certify_base2_spectral(8, Fraction(13, 10), 2)
        b2_samples = summary['base2_sample_rates']
        if isinstance(b2_samples, dict):
            stored_b2 = int(b2_samples['2_13/10']['F_bar_units'])
            chk.check(
                f'Live d=8 Base-2 (k=2, z=13/10): {f2_u} matches retained {stored_b2}',
                g2 and abs(f2_u - stored_b2) <= 10**5,
            )
        else:
            chk.check('Retained base2_sample_rates is dict', False)

        b3_rows = summary['base3_rates']
        if isinstance(b3_rows, list):
            stored_b3 = {
                (int(r['k']), str(r['y'])): int(r['base3_rate_units']) for r in b3_rows
            }
            for k_val in (2, 3):
                f3_u, _p3, _q3, g3 = certify_base3_spectral(5, Fraction(21, 50), k_val)
                ref_u = stored_b3[(k_val, '21/50')]
                chk.check(
                    f'Live d=5 Base-3 (k={k_val}, y=21/50): {f3_u} matches retained {ref_u}',
                    g3 and abs(f3_u - ref_u) <= 10**6,
                )
        else:
            chk.check('Retained base3_rates is list', False)
    else:
        ln2 = flint.arb(2).log()
        b2_rates: dict[int, list[tuple[Fraction, int, int]]] = {}
        b2_guard = True
        for k in FINITE_ORDERS:
            b2_rates[k] = []
            for z in BASE2_TILTS:
                d_lvl = 9 if (k, z) in BASE2_D9_UPGRADES else 8
                f_up_u, _p, _q, g_ok = certify_base2_spectral(d_lvl, z, k)
                b2_guard = b2_guard and g_ok
                z_a = flint.arb(z.numerator) / flint.arb(z.denominator)
                b2_rates[k].append((z, f_up_u, arb_floor_int((z_a.log() / ln2) * UNIT)))
        chk.check('Full 273-pair Base-2 spectral certification (d = 8, 9)', b2_guard)

        b3_rates: dict[int, list[tuple[Fraction, int, int]]] = {}
        b3_guard = True
        for k, y, d_lvl in BASE3_SPECS:
            f3_up_u, _p, _q, g_ok = certify_base3_spectral(d_lvl, y, k)
            b3_guard = b3_guard and g_ok
            y_a = flint.arb(y.numerator) / flint.arb(y.denominator)
            b3_rates.setdefault(k, []).append(
                (y, f3_up_u, arb_ceil_int((-(y_a.log() / ln2)) * UNIT))
            )
        chk.check(
            'Full 11-pair Base-3 zero-FFT spectral certification (d = 5, 6)', b3_guard
        )

        worst_r, max_int64, dual_ok = run_dual_certification_exact(b2_rates, b3_rates)
        nu_live = L_HORIZON * (Fraction(worst_r, UNIT) + RESERVE_E)
        chk.check(
            f'Full 2810x4000 dual certification: R_bar={worst_r}/10^12, nu={float(nu_live):.10f} < 9219/10000',
            dual_ok and max_int64 < (1 << 62) and nu_live < TARGET_BETA,
        )

    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
