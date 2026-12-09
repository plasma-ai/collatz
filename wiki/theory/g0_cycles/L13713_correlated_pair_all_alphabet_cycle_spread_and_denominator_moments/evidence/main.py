#!/usr/bin/env python3
"""Exact integer, Fraction, 150-dps mpmath.iv, and Arb verification suite for L13713.

Verifies:
  1. Clause (a) Lemma 1 signed-autocorrelation block Holder test on {0,3,4,7}
     at h = 6 (50 random laws) and non-circular y_0 Wu-Wang (2.8464) / L13505(b)
     (2.8419) gate inequalities.
  2. Clause (b) 4-witness Gaussian PSD arbitrary-kernel obstruction > 806516/10^6 > 25/31.
  3. Clause (c) exact rational moment identities (311/194, propagated d_3^fin..d_6^fin,
     3503/2159, 237804/118745), Weyl-saddle endpoint inequalities, and 8-vertex
     Robert-Sargos Lemma 4 box.
  4. Clause (d) properly scaled e_q <= (31/6 + 53/2^24)/65535 < 79/10^6,
     64 distinct symmetric sums, 10-step/5-step/3-step lag separations > 1/1000,
     live Z/2^22 Fourier and polynomial supporting-plane gains, full finite
     bootstraps (2.68179, 2.68170, conditional 2.70), and 8-unit scalar barrier.
  5. Optional (--all-heavy): full B=2048 clamped-carry matrix transfer and
     9,797,952-digit half-GCD CF cylinder through 2^16777216.
"""

from __future__ import annotations

import itertools
import math
import random
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]
import numpy as np
from flint import arb, ctx, fmpz, fmpz_poly  # type: ignore[import-untyped]
from scipy.sparse import csr_matrix  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

mp: Any = _mp


def arb_q(x: Any) -> Any:
    """Convert exact rational x to a flint arb ball."""
    q = Fraction(x)
    return arb(q.numerator) / q.denominator


def lg2(x: Any) -> Any:
    """Return base-2 logarithm of x as a flint arb ball."""
    return arb(x).log() / arb(2).log()


def floor_arb(x: Any) -> int | None:
    """Return unique integer floor of arb ball x, or None if ambiguous."""
    z = x.floor().unique_fmpz()
    return None if z is None else int(z)


def fold2(x: Fraction) -> Fraction:
    """Normalize positive Fraction x into [1, 2) by a power of 2."""
    k = x.numerator.bit_length() - x.denominator.bit_length()
    return x / Fraction(2) ** (k - int(x < Fraction(2) ** k))


def moment_radii(seeds: dict[int, Fraction]) -> list[Fraction]:
    """Propagate explicit finite-moment radii d_h^fin via the Weyl/vdC recurrence."""
    fam: list[tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]] = []
    for a_v, b_v in [
        (Fraction(1, 2), Fraction(-1)),
        (Fraction(2, 7), Fraction(-5, 7)),
        (Fraction(11, 30), Fraction(-5, 6)),
    ]:
        c_v, d_v = Fraction(-1, 2), Fraction(0)
        for _ in range(5):
            fam.append(((a_v, b_v), (c_v, d_v)))
            v_n, w_n = -a_v / (1 + a_v), (a_v - b_v) / (1 + a_v)
            a_v, b_v, c_v, d_v = (
                -v_n / 2,
                -w_n / 2,
                c_v * (1 + v_n) / 2,
                (d_v + c_v * (w_n - 1)) / 2,
            )
    ds = [Fraction(0), Fraction(1)]
    for h_i in range(2, 22):
        old = ds[-1]
        ds.append(
            max(
                [seeds.get(h_i, Fraction(0))]
                + [
                    min(
                        old - 2 * (p_l * old + q_l)
                        if p_l < 0
                        else (old - 2 * q_l) / (1 + 2 * p_l)
                        for p_l, q_l in lines
                    )
                    for lines in fam
                ]
            )
        )
    return ds


def alphabet_sums(weights: list[int]) -> list[int]:
    """Return sorted subset sums of weights."""
    sums = {0}
    for w_i in weights:
        sums |= {s + w_i for s in sums}
    return sorted(sums)


def l_h_arb(h_i: int) -> Any:
    """Return log_2(4^h / C(2h, h)) as a flint arb ball."""
    return lg2(arb_q(Fraction(4**h_i, math.comb(2 * h_i, h_i))))


def small_gain(weights: list[int], h_i: int, half_v: list[int]) -> Any | None:
    """Compute rigorous arb lower bound on the symmetric block-Holder gain."""
    sites = alphabet_sums(weights)
    if len(sites) != 2 * len(half_v):
        return None
    d_max = sites[-1]
    if any(sites[i] + sites[-1 - i] != d_max for i in range(len(half_v))):
        return None
    a_w = half_v + half_v[::-1]
    f_c = [0] * (d_max + 1)
    for idx_s, val in zip(sites, a_w, strict=True):
        f_c[idx_s] = val
    poly_p = fmpz_poly(f_c) ** (2 * h_i - 1)
    g_vals = [int(poly_p[(h_i - 1) * d_max + i]) for i in sites]
    mass = sum(a_w)
    low = 2 * h_i * mass * min(g_vals) - (2 * h_i - 1) * sum(
        v * b for v, b in zip(a_w, g_vals, strict=True)
    )
    if low <= 0:
        return None
    return len(weights) * l_h_arb(h_i) + lg2(arb_q(Fraction(low, mass ** (2 * h_i))))


def verify_lag_geometry(s_val: Fraction, conditional: bool = False) -> bool:
    """Verify primary/secondary return times, lag separations > 1/1000, and weights."""
    p_a, w_a = lg2(3) - 1, lg2(arb_q(s_val / 2))
    eps = arb_q(Fraction(1, 1000))
    if conditional:
        first, last = -4, 3
        w_exp = [2187, 1944, 1728, 2304, 2048]
        sec = [
            (Fraction(2, 100), Fraction(74, 1000), 2),
            (Fraction(945, 10000), Fraction(1689, 10000), 2),
        ]
    else:
        first, last = -4, 5
        w_exp = [19683, 17496, 15552, 20736, 18432, 16384]
        sec = [
            (Fraction(1, 64), Fraction(9, 128), 4),
            (Fraction(11, 128), Fraction(21, 128), 2),
        ]
    for j in range(1, last - first + 1):
        for n in range(-10, 11):
            if not bool(abs(j * p_a - n) > w_a + p_a - 1 + eps):
                return False
    for a_f, b_f, end_s in sec:
        for j in range(first - end_s, last + 1):
            for n in range(-11, 12):
                if not bool(
                    w_a + j * p_a + n < arb_q(a_f) - eps
                    or 1 - p_a + j * p_a + n > arb_q(b_f) + eps
                ):
                    return False
        for j in range(end_s + 1):
            lo, hi = arb_q(a_f) + j * p_a, arb_q(b_f) + j * p_a
            n_fl = floor_arb(lo)
            if n_fl is None:
                return False
            if not bool(
                hi < n_fl + 1
                and (hi - n_fl < w_a - eps if j % 2 == 0 else lo - n_fl > w_a + eps)
            ):
                return False
    for i_s, (a_f, b_f, m_s) in enumerate(sec):
        for j_s, (c_f, d_f, n_s) in enumerate(sec):
            for s_lag in range(-n_s, m_s + 1):
                if i_s == j_s and s_lag == 0:
                    continue
                for k_i in range(-7, 8):
                    if not bool(
                        arb_q(b_f) + s_lag * p_a + k_i < arb_q(c_f) - eps
                        or arb_q(a_f) + s_lag * p_a + k_i > arb_q(d_f) + eps
                    ):
                        return False
    a_c, b_c = Fraction(4, 3), s_val / 2
    cuts = sorted(
        {a_c, b_c}
        | {
            z_v
            for j in range(first, last + 1)
            for v in (Fraction(1), b_c, Fraction(4, 3))
            if a_c < (z_v := fold2(v * Fraction(2, 3) ** j)) < b_c
        }
    )
    for lo_c, hi_c in itertools.pairwise(cuts):
        x_v = fold2((lo_c + hi_c) / 2 * Fraction(3, 2) ** first)
        e_acc, wt = 0, []
        for j in range(last - first + 1):
            if x_v < b_c:
                wt.append(3 ** (last - first - j) * (1 << e_acc))
            e_acc += 1 + int(x_v >= Fraction(4, 3))
            x_v = fold2(3 * x_v)
        if wt != w_exp:
            return False
    return True


def verify_fourier_six_gains() -> bool:
    """Live Z/2^22 Fourier supporting-plane certification for 10-step gains (h=20,21)."""
    weights = [19683, 17496, 15552, 20736, 18432, 16384]
    sites = alphabet_sums(weights)
    d_max = sum(weights)
    if len(sites) != 64 or sites[-1] != d_max:
        return False
    v_trials = [
        [
            42875,
            37740,
            66544,
            56021,
            67794,
            55875,
            38286,
            1609,
            10829,
            39577,
            0,
            57694,
            10324,
            38620,
            39041,
            15101,
            3699,
            38818,
            38012,
            9183,
            1899,
            8571,
            23770,
            15450,
            23484,
            23770,
            44127,
            53317,
            16378,
            55044,
            23566,
            42982,
        ],
        [
            45612,
            40438,
            65803,
            55032,
            67455,
            54893,
            40567,
            1936,
            12509,
            42427,
            0,
            65444,
            11795,
            41261,
            41832,
            10386,
            4881,
            42216,
            40577,
            10579,
            2340,
            9828,
            21372,
            10429,
            20841,
            21414,
            40614,
            51950,
            11220,
            54198,
            20984,
            39167,
        ],
    ]
    n_grid, j_step, q_scale = 2**22, 2048, 2**27

    def trig(rr: int, step: int) -> tuple[np.ndarray, np.ndarray] | None:
        c_list, s_list = [], []
        for i in range(rr):
            ang = arb.pi() * (i * step) / n_grid
            for val, tab in (
                (q_scale * ang.cos(), c_list),
                (q_scale * ang.sin(), s_list),
            ):
                k_val = floor_arb(val.mid() + arb_q(Fraction(1, 2)))
                if k_val is None or not bool(abs(val - k_val) < 1):
                    return None
                tab.append(k_val)
        return np.array(c_list), np.array(s_list)

    t1 = trig(j_step, 1)
    t2 = trig(2 * n_grid // j_step, j_step)
    if t1 is None or t2 is None:
        return False
    c_sm, s_sm = t1
    c_bg, s_bg = t2

    def cosint(n_arr: np.ndarray) -> np.ndarray:
        j_idx = (n_arr % (2 * n_grid)) // j_step
        i_idx = n_arr % j_step
        return (c_sm[i_idx] * c_bg[j_idx] - s_sm[i_idx] * s_bg[j_idx]) // q_scale

    k_arr = np.arange(n_grid // 2 + 1, dtype=np.int64)
    keep = np.full(k_arr.shape, q_scale, dtype=np.int64)
    for w_i in weights:
        keep = keep * np.abs(cosint(k_arr * w_i)) // q_scale
    k_arr = k_arr[keep > q_scale // 2]
    cols = np.column_stack([cosint(k_arr * (2 * x - d_max)) for x in sites[:32]])
    mult = np.where((k_arr == 0) | (2 * k_arr == n_grid), 1, 2)
    for h_i, v_tr, goal in zip((20, 21), v_trials, (54417, 59306), strict=True):
        if h_i * d_max >= n_grid or sum(v_tr) != 10**6:
            return False
        t_v = (cols @ np.array(v_tr)) // 10**6
        coef = [
            int(q_v) * int(x_v) ** (2 * h_i - 1)
            for q_v, x_v in zip(mult, t_v, strict=True)
        ]
        err = 6 * sum(map(abs, coef))
        g_min = (
            min(
                sum(z * int(y) for z, y in zip(coef, col, strict=True))
                for col in cols.T
            )
            - err
        )
        low = 2 * h_i * g_min - (2 * h_i - 1) * sum(
            z * int(y) for z, y in zip(coef, t_v, strict=True)
        )
        if low <= 0 or not bool(
            6 * l_h_arb(h_i) + lg2(arb_q(Fraction(low, n_grid * q_scale ** (2 * h_i))))
            > arb_q(Fraction(goal, 10**5))
        ):
            return False
    return True


def verify_bootstraps_and_barrier() -> bool:
    """Live-verify all 4 finite bootstraps and the zero-import S=2.70 8-unit barrier."""
    for s_v, cond in (
        (Fraction(26817, 10000), False),
        (Fraction(268179, 100000), False),
        (Fraction(27, 10), True),
    ):
        if not verify_lag_geometry(s_v, cond):
            return False

    theta_a, p_a = lg2(3), lg2(3) - 1

    def run_finite(
        s_v: Fraction,
        h_cut: int,
        seed: Fraction,
        conditional: bool,
        want_millionths: int,
    ) -> bool:
        w_a = lg2(arb_q(s_v / 2))
        y_cur = arb_q(Fraction(157, 100))
        seeds = {2: seed}
        if conditional:
            seeds[6] = Fraction(29389 if h_cut == 2**23 else 29381, 10000)
        ds = moment_radii(seeds)
        for h_i in [1, 6, 18, 19] if conditional else [1, 14, 20, 21]:
            g1 = g2 = g3 = arb(0)
            cells, n1, n2, n3 = 60, 2, 3, 0
            b2, b3 = Fraction(9, 64), Fraction(0)
            if conditional and h_i >= 18:
                v_p, t_p = {
                    18: (
                        [
                            56448199,
                            18668904,
                            49078196,
                            60125746,
                            48775305,
                            19709433,
                            19461368,
                            13045689,
                            19348003,
                            45333525,
                            42144286,
                            48274762,
                            44770461,
                            18885622,
                            14093463,
                            18707950,
                        ],
                        251099,
                    ),
                    19: (
                        [
                            57994242,
                            19213499,
                            49933384,
                            63548728,
                            49581525,
                            20439842,
                            19100076,
                            10898025,
                            18927817,
                            44981359,
                            40198939,
                            49101859,
                            44248754,
                            18379702,
                            12196545,
                            18126616,
                        ],
                        251617,
                    ),
                }[h_i]
                g1_opt = small_gain([2187, 1944, 1728, 2304, 2048], h_i, v_p)
                g2_opt = small_gain([8, 9], h_i, [t_p, 500000 - t_p])
                if g1_opt is None or g2_opt is None:
                    return False
                g1, g2 = g1_opt, g2_opt
                if not bool(g1 > arb_q(Fraction(44522 if h_i == 18 else 48662, 10**5))):
                    return False
                cells, n1, n2, b2 = 100, 10, 8, Fraction(1284, 10000)
            if not conditional and h_i >= 20:
                cells, n1, n2, n3 = 200, 16, 10, 10
                b2, b3 = Fraction(7, 128), Fraction(10, 128)
                a_v, v_p, t_p = {
                    20: (54417, [34456024, 33326693, 33237545, 33197466], 252269),
                    21: (59306, [34773436, 33244345, 33127286, 33072661], 253059),
                }[h_i]
                g1 = arb_q(Fraction(a_v, 10**5))
                g2_opt = small_gain([81, 72, 64], h_i, v_p)
                g3_opt = small_gain([8, 9], h_i, [t_p, 500000 - t_p])
                if g2_opt is None or g3_opt is None:
                    return False
                g2, g3 = g2_opt, g3_opt
                if not (
                    bool(g2 > arb_q(Fraction(5592 if h_i == 20 else 7936, 10**6)))
                    and bool(g3 > arb_q(Fraction(1895 if h_i == 20 else 2688, 10**6)))
                ):
                    return False
            b_val = (
                w_a * l_h_arb(h_i)
                - (w_a + p_a - 1) * g1
                - arb_q(b2) * g2
                - arb_q(b3) * g3
            ) / theta_a
            err = (
                (100 + 2 * lg2(h_cut)) * h_i
                + 1010
                + 15 * lg2(h_cut + 1)
                + 2 * h_i * lg2(cells * h_cut)
                + l_h_arb(h_i) * (2 + w_a / theta_a * (lg2(8 * h_i) + 2))
                + lg2(32 * h_i)
                + n1 * g1
                + n2 * g2
                + n3 * g3
            ) / h_cut
            e_q = arb_q(
                Fraction(79, 10**6)
                if conditional or h_cut == 2**24
                else Fraction(1, 10000)
            )
            if not bool(y_cur - 1 > b_val * (y_cur + e_q) + err):
                return False
            y_cur = max(y_cur, (arb_q(ds[h_i]) - err) / b_val - e_q)
        if not bool(y_cur > arb_q(Fraction(31, 6) + Fraction(53, h_cut))):
            return False
        return floor_arb(y_cur * 10**6) == want_millionths

    boot_ok = (
        run_finite(Fraction(26817, 10000), 2**23, Fraction(109, 68), False, 5170795)
        and run_finite(
            Fraction(268179, 100000), 2**24, Fraction(311, 194), False, 5170785
        )
        and run_finite(Fraction(27, 10), 2**23, Fraction(109, 68), True, 5166722)
        and run_finite(Fraction(27, 10), 2**24, Fraction(109, 68), True, 5166685)
    )
    if not boot_ok:
        return False

    # Zero-import 8-unit scalar barrier at S = 2.70, y = 5.1 against 109/68 recurrence
    s_b, y_b = Fraction(27, 10), Fraction(51, 10)
    lo0, hi0 = 3 * s_b / 8, s_b / 2
    cuts = sorted(
        {lo0, hi0}
        | {
            x_v
            for j in range(26)
            for a_c in (Fraction(1), hi0, lo0, Fraction(4, 3))
            if lo0 < (x_v := fold2(a_c * Fraction(2, 3) ** j)) < hi0
        }
    )
    d_old = [min(x_v, y_b - 1) for x_v in moment_radii({2: Fraction(109, 68)})[:21]]
    for h_i in range(1, 21):
        v_p = 250 + 7 * max(h_i - 3, 0)
        p_poly = fmpz_poly([v_p, 0, 0, 500 - v_p, 500 - v_p, 0, 0, v_p]) ** (2 * h_i)
        pair = [(j - 7 * h_i, int(z_v)) for j, z_v in enumerate(p_poly) if z_v]
        single = [(j, math.comb(2 * h_i, h_i + j)) for j in range(-h_i, h_i + 1)]
        total = arb(0)
        for lo_c, hi_c in itertools.pairwise(cuts):
            x_v = (lo_c + hi_c) / 2
            visits, ms, free = [], [], []
            for j in range(26):
                if lo0 <= x_v < hi0:
                    visits.append(j)
                ms.append(1 + int(x_v >= Fraction(4, 3)))
                free.append(x_v < hi0)
                x_v = fold2(3 * x_v)
            end_v = visits[8]
            j_idx = ss = pp = 0
            hist = {0: 1}
            while j_idx < end_v:
                t_s = 1 + int(j_idx + 1 < end_v and free[j_idx] and free[j_idx + 1])
                ker = pair if t_s == 2 else single if free[j_idx] else [(0, 1)]
                mod = 1 << sum(ms[j_idx : j_idx + t_s])
                by: list[list[tuple[int, int]]] = [[] for _ in range(mod)]
                for delta, a_val in ker:
                    by[delta % mod].append((delta, a_val))
                nxt_h: dict[int, int] = {}
                for r_key, n_val in hist.items():
                    w_val = (3**t_s) * r_key
                    for delta, a_val in by[-w_val % mod]:
                        u_val = (w_val + delta) // mod
                        nxt_h[u_val] = nxt_h.get(u_val, 0) + n_val * a_val
                hist = nxt_h
                pp += int(t_s == 2)
                ss += int(t_s == 1 and free[j_idx])
                j_idx += t_s
            total += lg2(arb_q(hi_c / lo_c)) * (
                2 * h_i * (ss + pp * lg2(1000)) - lg2(sum(hist.values()))
            )
        target = max(
            [d_old[h_i]]
            + [
                ((j_i - h_i) * d_old[i_i] + (h_i - i_i) * d_old[j_i]) / (j_i - i_i)
                for i_i in range(1, h_i)
                for j_i in range(h_i + 1, 21)
            ]
        )
        if not bool(
            arb_q(y_b) * total / (8 * lg2(3)) - arb_q(target)
            > arb_q(Fraction(1662, 100000))
        ):
            return False
    return d_old[20] == y_b - 1


def replay_heavy_b2048_and_cf24() -> tuple[bool, bool]:
    """Replay B=2048 clamped-carry spread rates (Clause a) and 2^24 CF cylinder (Clause d1)."""

    def coeff(poly_f: Any, idx: int) -> int:
        return int(poly_f[idx]) if 0 <= idx < len(poly_f) else 0

    def kernels(h_i: int) -> list[tuple[list[int], Any]]:
        singles, pairs, v_p = {
            6: (
                [-50, 320, 748],
                [-63, -62, 290, 282, -45, 259, 651, 225, 102, 748, 735, 104, 450],
                267140,
            ),
            10: (
                [73, 516, 843],
                [
                    -38,
                    -44,
                    34,
                    65,
                    -25,
                    115,
                    295,
                    102,
                    43,
                    436,
                    414,
                    59,
                    379,
                    737,
                    299,
                    141,
                    748,
                    741,
                    149,
                    465,
                ],
                311539,
            ),
        }[h_i]
        out = []
        for t_s, side in enumerate((singles, pairs), 1):
            g_arr = [*side, 1000, *side[::-1]]
            z_poly = fmpz_poly(g_arr) ** 2

            def w_fn(d_v: int, _z: Any = z_poly, _n: int = len(g_arr)) -> int:
                return coeff(_z, _n - 1 + d_v)

            m_h = h_i // 2
            if t_s == 1:
                ds = set(range(-m_h, m_h + 1))
                b_v = Fraction(
                    sum(math.comb(h_i, j) * w_fn(j - m_h) for j in range(h_i + 1)),
                    2**h_i,
                )
            else:
                ds = {
                    3 * i + 4 * j
                    for i in range(-m_h, m_h + 1)
                    for j in range(-m_h, m_h + 1)
                }
                sites = [0, 3, 4, 7]
                a_m = [v_p, 500000 - v_p, 500000 - v_p, v_p]
                p_poly = fmpz_poly([v_p, 0, 0, a_m[1], a_m[2], 0, 0, v_p]) ** (h_i - 1)
                g_v = [
                    Fraction(
                        sum(
                            int(n) * w_fn(i + s - 7 * m_h) for i, n in enumerate(p_poly)
                        ),
                        10 ** (6 * (h_i - 1)),
                    )
                    for s in sites
                ]
                e_v = sum(x * y for x, y in zip(a_m, g_v, strict=True)) / 10**6
                b_v = min(g_v) ** h_i / e_v ** (h_i - 1)
            d_m = max(ds)
            f_arr = [w_fn(j) ** 2 if j in ds else 0 for j in range(-d_m, d_m + 1)]
            out.append((f_arr, lg2(arb_q(Fraction(sum(f_arr)) / b_v**2))))
        return out

    def rate(s_v: Fraction, h_i: int, b_len: int, r_rad: int = 11) -> Any | None:
        raw = [([1], arb(0)), *kernels(h_i)]
        mats: dict[tuple[int, int], tuple[Any, int]] = {}
        precision, bits = 23, 25
        for idx, (f_arr, _) in enumerate(raw):
            t_s = 2 if idx == 2 else 1
            z_p = fmpz_poly(f_arr) ** 4
            norm = sum(f_arr) ** 4
            center = 2 * (len(f_arr) - 1)
            vals = [
                (int(z_p[j]) * (1 << precision) + norm - 1) // norm
                for j in range(2 * center + 1)
            ]
            for m_w in range(t_s, 2 * t_s + 1):
                mat = np.zeros((2 * r_rad + 1, 2 * r_rad + 1), dtype=np.int64)
                for c_in in range(-r_rad, r_rad + 1):
                    for j, val in enumerate(vals):
                        k_v = (1 << m_w) * c_in + j - center
                        if k_v % (3**t_s) == 0:
                            k_v //= 3**t_s
                            mat[
                                (k_v if abs(k_v) <= r_rad else 0) + r_rad, c_in + r_rad
                            ] += val
                mats[idx, m_w] = (
                    csr_matrix(mat.astype(float)),
                    int(mat.sum(axis=1).max()),
                )
        nodes = {j: fold2(Fraction(2, 3) ** j) for j in range(-1, b_len + 2)}
        ends = {j: fold2(s_v * Fraction(2, 3) ** j / 2) for j in nodes}
        cuts = sorted({*nodes.values(), *ends.values(), Fraction(1), Fraction(2)})
        ind = {x: i for i, x in enumerate(cuts)}
        i_grid = np.arange(len(cuts) - 1)

        def arc(x: Fraction, y: Fraction) -> np.ndarray:
            return (i_grid - ind[x]) % len(i_grid) < (ind[y] - ind[x]) % len(i_grid)

        free = {j: arc(nodes[j], ends[j]) for j in range(-1, b_len + 1)}
        wrap = {
            j: 1 + arc(nodes[j + 1], nodes[j]).astype(int) for j in range(-1, b_len)
        }
        a_m = np.zeros((2 * r_rad + 1, len(i_grid)))
        a_m[r_rad] = 1 << bits
        ex = np.full(len(i_grid), -bits, dtype=int)
        count = np.zeros((len(raw), len(i_grid)), dtype=int)
        for j in reversed(range(b_len)):
            prev = (j > 0) & free[j] & free[j - 1]
            nxt = (j + 1 < b_len) & free[j] & free[j + 1]
            if bool(np.any(prev & nxt)):
                return None
            typ = np.where(prev, 2, np.where(nxt, -1, free[j].astype(int)))
            m_w = wrap[j] + np.where(prev, wrap[j - 1], 0)
            for (idx, p_w), (op, m_max) in mats.items():
                ids = np.flatnonzero((typ == idx) & (m_w == p_w))
                if not len(ids):
                    continue
                if m_max * int(a_m[:, ids].max()) >= (1 << 53):
                    return None
                yy = op @ a_m[:, ids]
                sh = np.maximum(0, np.frexp(yy.max(axis=0))[1] - bits)
                a_m[:, ids] = np.ceil(np.ldexp(yy, -sh))
                ex[ids] += sh - precision
                count[idx, ids] += 1
        ans = arb(0)
        for k_c, (x_l, y_r) in enumerate(itertools.pairwise(cuts)):
            m_sum = int(a_m[:, k_c].sum())
            if not (0 < m_sum < (1 << 53)):
                return None
            v_val = (lg2(m_sum) + int(ex[k_c])) / 4 + sum(
                int(count[idx, k_c]) * r_i[1] for idx, r_i in enumerate(raw)
            )
            ans += lg2(arb_q(y_r / x_l)) * v_val
        return 4 * ans / (3 * b_len * lg2(3))

    b2048_ok = True
    for s_v, want in (
        (Fraction(1779, 625), [667253620, 777576802]),
        (Fraction(28419, 10000), [664273579, 774178316]),
    ):
        r_vals = [rate(s_v, h_i, 2048) for h_i in (6, 10)]
        if any(r is None for r in r_vals):
            b2048_ok = False
        else:
            got = [floor_arb((r + arb_q(Fraction(1, 99999))) * 10**9) for r in r_vals]
            if got != want:
                b2048_ok = False

    def cv(a_i: Any, b_i: Any, b_bits: int) -> tuple[Any, Any, Any, Any, int, int]:
        cut = max(0, max(a_i.bit_length(), b_i.bit_length()) - 2 * b_bits - 192)
        if cut:
            a_i, b_i = a_i >> cut, b_i >> cut
        if b_bits < 128:
            p_c, p_p, q_c, q_p = map(fmpz, (1, 0, 0, 1))
            cnt = mx_q = 0
            while q_c.bit_length() <= b_bits:
                d_q, rem = divmod(a_i, b_i)
                a_i, b_i = b_i, rem
                p_c, p_p = d_q * p_c + p_p, p_c
                q_c, q_p = d_q * q_c + q_p, q_c
                cnt += 1
                mx_q = max(mx_q, int(d_q))
            return p_c, p_p, q_c, q_p, cnt, mx_q
        p_c, p_p, q_c, q_p, n1, m1 = cv(a_i, b_i, b_bits // 2)
        a_i, b_i = p_p * b_i - q_p * a_i, q_c * a_i - p_c * b_i
        if a_i < 0:
            a_i, b_i = -a_i, -b_i
        u_c, u_p, v_c, v_p, n2, m2 = cv(a_i, b_i, max(1, b_bits - q_c.bit_length() + 2))
        return (
            p_c * u_c + p_p * v_c,
            p_c * u_p + p_p * v_p,
            q_c * u_c + q_p * v_c,
            q_c * u_p + q_p * v_p,
            n1 + n2,
            max(m1, m2),
        )

    h_cf = 2**24
    ctx.prec = 2 * h_cf + 512
    t_lg3 = lg2(3)
    m_man, e_exp = t_lg3.mid().man_exp()
    p_f, p0_f, q_f, q0_f, n_cf, mx_cf = cv(m_man, fmpz(1) << (-int(e_exp)), h_cf + 8)
    cf24_ok = (
        abs(p_f * q0_f - p0_f * q_f) == 1
        and q_f > q0_f > 0
        and q_f > (fmpz(1) << h_cf)
        and bool((q_f * t_lg3 - p_f) * ((q_f + q0_f) * t_lg3 - p_f - p0_f) < 0)
        and (n_cf, mx_cf, q_f.bit_length()) == (9797952, 11043979, 16777276)
    )
    ctx.prec = 192
    return b2048_ok, cf24_ok


def main(argv: list[str] | None = None) -> int:
    """Run the L13713 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13713: correlated-pair all-alphabet cycle spread and denominator moments.'
    )
    parser.add_argument(
        '--all-heavy',
        action='store_true',
        help='Also replay the B=2048 clamped-carry transfer and 9,797,952-digit CF cylinder.',
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)
    all_heavy = bool(args.all_heavy)

    chk = Checker()
    t0 = time.time()
    mode_str = 'all-heavy' if all_heavy else ('quick' if quick else 'full')
    print(f'L13713 checks [{mode_str}]')

    ctx.prec = 192
    mp.mp.dps = 150
    iv: Any = mp.iv
    iv.dps = 150
    ln2 = iv.log(2)
    ln3 = iv.log(3)
    theta = ln3 / ln2

    # 1. Clause (a): Lemma 1 signed-autocorrelation block Holder test on {0,3,4,7} at h = 6
    pair_side = [-63, -62, 290, 282, -45, 259, 651, 225, 102, 748, 735, 104, 450]
    g_ker = [*pair_side, 1000, *pair_side[::-1]]
    z_ker = fmpz_poly(g_ker) ** 2
    mid_k = len(g_ker) - 1

    def w_pair(d_val: int) -> int:
        idx = mid_k + d_val
        return int(z_ker[idx]) if 0 <= idx < len(z_ker) else 0

    sites_a = (0, 3, 4, 7)
    v_6 = 267140
    sig_m = (v_6, 500000 - v_6, 500000 - v_6, v_6)
    p_sig5 = fmpz_poly([v_6, 0, 0, sig_m[1], sig_m[2], 0, 0, v_6]) ** 5
    g_pot = [
        Fraction(sum(int(n) * w_pair(i + s - 21) for i, n in enumerate(p_sig5)), 10**30)
        for s in sites_a
    ]
    e_sig = sum(m_i * g_i for m_i, g_i in zip(sig_m, g_pot, strict=True)) / 10**6
    b_bound = (min(g_pot) ** 6) / (e_sig**5)
    has_neg_w = min(w_pair(d) for d in range(-21, 22)) < 0
    rng = random.Random(20261208)
    lemma1_ok = has_neg_w and min(g_pot) > 0 and b_bound > 0
    b_bound_f = float(b_bound)
    for _ in range(50):
        raw_p = [rng.random() + 0.05 for _ in range(4)]
        tot_p = sum(raw_p)
        nu = [x / tot_p for x in raw_p]
        # Distribution of 3-sum X1 + X2 + X3 on {0, ..., 21}
        s3 = [0.0] * 22
        for i1, p1 in zip(sites_a, nu, strict=True):
            for i2, p2 in zip(sites_a, nu, strict=True):
                for i3, p3 in zip(sites_a, nu, strict=True):
                    s3[i1 + i2 + i3] += p1 * p2 * p3
        exp_w = sum(
            s3[a] * s3[b] * w_pair(a - b)
            for a in range(22)
            if s3[a] > 0.0
            for b in range(22)
            if s3[b] > 0.0
        )
        if exp_w < b_bound_f * (1.0 - 1e-12):
            lemma1_ok = False
    chk.check(
        'Clause (a) Lemma 1 signed-autocorrelation block Holder test on {0,3,4,7} at h=6 (50 random laws)',
        lemma1_ok,
    )

    # Certified B = 2048 gate checks using independent first-count lower bound y_0
    r6_ww = Fraction(667253621, 10**9)
    r10_ww = Fraction(777576803, 10**9)
    r6_l = Fraction(664273580, 10**9)
    r10_l = Fraction(774178317, 10**9)
    y0_ww = (iv.mpf(99999) / 100000) * ln3 / iv.log(iv.mpf(1779) / 1250)
    y0_l = (iv.mpf(99999) / 100000) * ln3 / iv.log(iv.mpf(28419) / 20000)
    m_ww = (1 - iv.mpf(r6_ww.numerator) / r6_ww.denominator) * y0_ww
    m_l = (1 - iv.mpf(r6_l.numerator) / r6_l.denominator) * y0_l
    gate_ww = (
        mp.mpf(m_ww.a) > mp.mpf('1.0358')
        and r10_ww + r6_ww / 3 < 1
        and Fraction(4, 1) / r10_ww > Fraction(51163051, 10**7)
    )
    gate_l = (
        mp.mpf(m_l.a) > mp.mpf('1.0498')
        and r10_l + r6_l / 3 < 1
        and Fraction(4, 1) / r10_l > Fraction(31, 6)
    )
    chk.check(
        'Clause (a) non-circular y_0 Wu-Wang (2.8464: (1-r_6)y_0 > 1.0358) and L13505(b) (2.8419: > 1.0498) gates',
        gate_ww and gate_l,
    )

    # 2. Clause (b): 4-witness Gaussian PSD arbitrary-kernel obstruction > 806516/10^6 > 25/31
    p_binom = [Fraction(math.comb(12, i), 1 << 12) for i in range(13)]
    t_scale = iv.log(iv.mpf(283) / 200) / ln3
    intervals = [
        (0, 36, 97, [880888, 597594, 304487, 110605, 25718, 2894]),
        (32, 64, 89, [919830, 710750, 450425, 222629, 77246, 14272]),
        (63, 88, 83, [931642, 748669, 508083, 278190, 111307, 24878]),
        (88, 100, 45, [946062, 798427, 594358, 380734, 198284, 69865]),
    ]
    cov = 0
    obs_ok = Fraction(806516, 10**6) > Fraction(25, 31)
    for lo_n, hi_n, k_a, v_half in intervals:
        if not (lo_n <= cov < hi_n):
            obs_ok = False
        cov = hi_n
        a_fr = Fraction(k_a, 100)
        v_full = [*reversed(v_half), 1000000, *v_half]
        g_vec = [
            v_full[i]
            * sum((a_fr ** ((i - j) ** 2)) * (v_full[j] ** 2) for j in range(13))
            for i in range(13)
        ]
        j_star_fr = (
            min(x / p_i for x, p_i in zip(g_vec, p_binom, strict=True)) ** 4
        ) / (sum(x * y for x, y in zip(v_full, g_vec, strict=True)) ** 3)
        j_iv = iv.mpf(j_star_fr.numerator) / iv.mpf(j_star_fr.denominator)
        a_iv = iv.mpf(k_a) / 100
        for n_end in (lo_n, hi_n):
            s_iv = iv.mpf(n_end) / 100
            loss = iv.mpf(0)
            if n_end > 0:
                q_iv = a_iv ** (1 / s_iv)
                z_iv = (
                    1
                    + 2 * sum(q_iv ** (j * j) for j in range(1, 41))
                    + 2 * (q_iv**1681) / (1 - q_iv**83)
                )
                loss = s_iv * (iv.log(z_iv) / ln2)
            lhs_iv = t_scale * (iv.log(j_iv) / ln2 - loss)
            rhs_iv = (iv.mpf(806516) / 10**6) * (2 - s_iv)
            if not (mp.mpf(lhs_iv.a) > mp.mpf(rhs_iv.b)):
                obs_ok = False
    chk.check(
        'Clause (b) zero-import arbitrary-kernel obstruction c_(12,r) > 806516/10^6 > 25/31 across [0, 1]',
        obs_ok and cov == 100,
    )

    # 3. Clause (c): exact rational moment fractions, d_3^fin..d_6^fin recurrence, Weyl-saddle, Robert-Sargos box
    d2_fin = Fraction(311, 194)
    d_prop = moment_radii({2: d2_fin})
    d2_asym = Fraction(3503, 2159)
    d3_asym = Fraction(42, 55) * (d2_asym + 1)
    frac_ok = (
        d2_fin == Fraction(109, 68) + Fraction(1, 6596)
        and d_prop[3:7]
        == [
            Fraction(19735, 10088),
            Fraction(248231, 110968),
            Fraction(3010855, 1220648),
            Fraction(25958577, 9765184),
        ]
        and d2_asym == Fraction(274, 169) + Fraction(441, 364871)
        and d3_asym == Fraction(237804, 118745)
        and d3_asym == Fraction(18606, 9295) + Fraction(18522, 20067905)
    )
    weyl_ok = (
        max(
            Fraction(11, 30) * Fraction(67, 50) - Fraction(5, 6),
            Fraction(61, 120) * Fraction(67, 50) - Fraction(25, 24),
        )
        < Fraction(-40, 117)
        and Fraction(11, 28) * Fraction(157, 117) - Fraction(73, 84)
        <= Fraction(-40, 117)
        and all(
            Fraction(2, 7) * (tau_v - 3 + 14 * ((11 - 2 * tau_v) / 84)) - Fraction(5, 7)
            <= -8 * ((11 - 2 * tau_v) / 84)
            for tau_v in (Fraction(39, 10), Fraction(4, 1))
        )
    )
    q_rs, r_rs, n_rs = Fraction(3, 16), Fraction(7, 32), Fraction(3, 10)
    rs_comb = Fraction(51, 64) + Fraction(17, 21)
    rs_box_ok = rs_comb == Fraction(2159, 1344) and (1 + 1 / rs_comb) == d2_asym
    for sigma in (Fraction(2159, 1344), Fraction(169, 105)):
        for rho in (Fraction(0, 1), Fraction(1, 32)):
            l_exp = 1 - rho
            j_exp = 2 - sigma - rho
            e_exp = -1 + 2 * rho
            for v_exp in (Fraction(0, 1), r_rs):
                m_exp = sigma + v_exp - 3 * l_exp
                u_bound = Fraction(25, 32)
                if not (
                    r_rs < j_exp
                    and q_rs <= n_rs
                    and 3 * n_rs < -e_exp
                    and r_rs + n_rs < j_exp + q_rs
                    and l_exp + q_rs + e_exp > 0
                    and e_exp + j_exp + 2 * q_rs + n_rs > 0
                    and m_exp < 0
                    and max(
                        l_exp + m_exp / 6 - v_exp / 9,
                        l_exp + m_exp / 5,
                        3 * l_exp / 4,
                        -m_exp / 3,
                    )
                    <= u_bound
                    and max(
                        rho / 2 + l_exp - (q_rs + r_rs) / 2,
                        rho / 2 + l_exp + (q_rs + e_exp) / 4,
                        (rho + l_exp + u_bound - q_rs) / 2,
                        (rho + l_exp + n_rs) / 2,
                    )
                    <= Fraction(51, 64)
                ):
                    rs_box_ok = False
    chk.check(
        'Clause (c) exact moment recurrences (d_2^fin..d_6^fin, 3503/2159, 237804/118745), Weyl-saddle, and Robert-Sargos box',
        frac_ok and weyl_ok and rs_box_ok,
    )

    # 4. Clause (d): properly scaled e_q, 64 distinct sums, H in [2^23, 2^24] first-count, bootstrap margins
    w6 = (19683, 17496, 15552, 20736, 18432, 16384)
    sym_sums = {
        sum(s * w for s, w in zip(signs, w6, strict=True))
        for signs in itertools.product((-1, 1), repeat=6)
    }
    eq_24 = (Fraction(31, 6) + Fraction(53, 1 << 24)) / 65535
    eq_23 = (Fraction(31, 6) + Fraction(53, 1 << 23)) / 65535
    boot_268179 = Fraction(5170785, 10**6) > Fraction(31, 6) + Fraction(53, 1 << 24)
    boot_268170 = Fraction(5170795, 10**6) > Fraction(31, 6) + Fraction(53, 1 << 23)
    h23 = 1 << 23
    w_318 = iv.log(iv.mpf(159) / 100) / ln2
    cf_const_ok = mp.mpf((iv.mpf(11043981) / (3 * ln2)).b) < (1 << 23)
    fc_23 = (
        iv.log(20 * h23) / ln2
        + 1
        + (w_318 / theta) * ((2 + iv.mpf(1) / 10000) * h23 + 28)
    )
    fc_deriv = 1 / (h23 * ln2) + (w_318 / theta) * (2 + iv.mpf(1) / 10000)
    chk.check(
        'Clause (d) 64 distinct sums, scaled e_q <= (31/6 + 53/2^24)/65535 < 79/10^6, [2^23,2^24] first-count, and bootstrap margins',
        len(sym_sums) == 64
        and sum(w6) == 108283
        and eq_24 < Fraction(79, 10**6)
        and eq_23 < Fraction(1, 10000)
        and boot_268179
        and boot_268170
        and cf_const_ok
        and mp.mpf(fc_23.b) < h23
        and mp.mpf(fc_deriv.b) < 1,
    )

    if not quick:
        chk.check(
            'Clause (d2) live Z/2^22 Fourier supporting-plane certification of 10-step primary gains (h=20,21)',
            verify_fourier_six_gains(),
        )
        chk.check(
            'Clause (d2)-(d3) live lag separations, polynomial gains, all 4 finite bootstraps, and 8-unit S=2.70 scalar barrier',
            verify_bootstraps_and_barrier(),
        )

    if all_heavy:
        b2048_ok, cf24_ok = replay_heavy_b2048_and_cf24()
        chk.check(
            'Clause (a) full B=2048 clamped-carry matrix transfer replay (2.8464 and 2.8419)',
            b2048_ok,
        )
        chk.check(
            'Clause (d1) full 9,797,952-digit half-GCD CF cylinder replay through 2^16777216',
            cf24_ok,
        )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
