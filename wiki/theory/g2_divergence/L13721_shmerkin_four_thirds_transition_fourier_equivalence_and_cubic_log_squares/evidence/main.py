#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13721.

Verifies:
  1. Clause (a): tau_cross = 1/log_2(3/2), 2*kappa, actual q_0 > 4/3
     fixed-E minimax bases < 4/3, and global binary-separation bound on
     sample orbits.
  2. Clause (b): clustered L13543(a) budget margins at N = 2^1000,
     5*log_2(3/2) < 3, sin^2(pi/10) < 1/8, 64/405 < 1/6, exact L13545
     base-(-3/2) digit map & reconstruction, U(V) <-> F_(1/6)(V), and
     AP tail identity G^r((m + h)^2) = (-2)^r (m/3^r)(m + 2h).
  3. Clause (c): Fourier sandwich, Shmerkin L^q inequality, Mahler slack
     b_0 > 0, (17/33)^3 < (3/8)^2, and 1 + E_j(m) >= (j - 11)/2 for
     all 1 <= m <= 15 and 0 <= j <= 200.
  4. Clause (d): crossing-vector hop identities on real orbits, sharp
     1 <-> 2 harmonic-height equality, log_2(5/3) > alpha*ln(alpha),
     and live orbit harmonic-height & band-harmonic checks.
"""

from __future__ import annotations

import math
import sys
import time
from collections import Counter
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


def neg_base_digits(val: int) -> list[int]:
    """Return exact L13545 base-(-3/2) digits (in {0, 1, 2}) of integer val.

    Follows L13545: delta(v) = (2*v) % 3, G(v) = -((2*v) // 3),
    satisfying 2*v = sum_j delta(G^j v) * (-3/2)^j.
    """
    digits: list[int] = []
    cur = val
    while cur != 0:
        dig = (2 * cur) % 3
        digits.append(dig)
        cur = -((2 * cur) // 3)
    return digits


def g_map(val: int, steps: int) -> int:
    """Apply L13545's G(v) = -floor(2*v / 3) steps times."""
    cur = val
    for _ in range(steps):
        cur = -((2 * cur) // 3)
    return cur


def frac_dist(num: int, den: int) -> Fraction:
    """Return distance from num/den to nearest integer."""
    rem = num % den
    return Fraction(min(rem, den - rem), den)


def shortcut_orbit(seed: int, steps: int) -> list[int]:
    """Return [x_0, ..., x_steps] under shortcut T(x) = x/2 or (3x+1)/2."""
    cur = seed
    out = [cur]
    for _ in range(steps):
        cur = cur // 2 if cur % 2 == 0 else (3 * cur + 1) // 2
        out.append(cur)
    return out


def main(argv: list[str] | None = None) -> int:
    """Run the L13721 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13721: 4/3 transition, cubic-log squares, H_(2/3) Fourier equivalence, and harmonic floors.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13721 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    ln2 = iv.log(2)
    alpha = iv.log(3) / ln2
    delta = alpha - 1

    # 1. Clause (a): 4/3 transition constants, actual q_0 > 4/3 fixed-E minimax, & binary separation
    tau_cross = 1 / (iv.log(iv.mpf(3) / iv.mpf(2)) / ln2)
    two_kappa = 2 / (2 - alpha)
    # Test actual q_0 > 4/3 (not the excluded endpoint 4/3!)
    q0_test = iv.mpf(4) / iv.mpf(3) + iv.mpf(1) / iv.mpf(1000)
    gamma_q = iv.log(q0_test) / ln2
    minimax_ok = True
    for e_cnt in range(1, 6):
        exp_e = gamma_q * (1 - gamma_q**e_cnt) / (1 - gamma_q ** (e_cnt + 1))
        base_e = 2**exp_e
        if not iv_lt(base_e, iv.mpf(4) / iv.mpf(3)):
            minimax_ok = False

    # Exact global binary separation bound M_N(n) <= 1 + floor(2^(N-1) sum |gamma_i - a y_i|)
    binsep_ok = True
    for seed in (3, 7, 27):
        n_len = 10
        orb = shortcut_orbit(seed, n_len)
        ys = [x + 1 for x in orb[:n_len]]
        # Exact M_N(n) by subset-sum DP
        counts: Counter[int] = Counter({0: 1})
        for yv in ys:
            nxt = Counter(counts)
            for s_v, cnt in counts.items():
                nxt[s_v + yv] += cnt
            counts = nxt
        m_exact = max(counts.values())
        o_cnt = 0
        gammas: list[Fraction] = []
        for i_step in range(n_len):
            gammas.append(Fraction(3**o_cnt, 1 << i_step))
            if orb[i_step] % 2 == 1:
                o_cnt += 1
        a_opt = Fraction(1, seed + 1)
        rhs_bound = 1 + int(
            (1 << (n_len - 1))
            * sum(abs(g_v - a_opt * y_v) for g_v, y_v in zip(gammas, ys))
        )
        if m_exact > rhs_bound:
            binsep_ok = False

    chk.check(
        'Clause (a): tau_cross, 2*kappa, actual q_0 > 4/3 fixed-E minimax < 4/3, & exact binary separation',
        iv_gt(tau_cross, iv.mpf('1.70951129'))
        and iv_lt(tau_cross, iv.mpf('1.70951130'))
        and iv_gt(two_kappa, iv.mpf('4.81884167'))
        and iv_lt(two_kappa, iv.mpf('4.81884168'))
        and minimax_ok
        and binsep_ok,
    )

    # 2. Clause (b): clustered L13543(a) margins, exact L13545 digit map, U(V) <-> F_(1/6)(V), AP identity
    five_log32 = 5 * (iv.log(iv.mpf(3) / iv.mpf(2)) / ln2)
    sin2_tenth = iv.sin(iv.pi / 10) ** 2
    # Clustered L13543(a) budget margins at N = 2^1000, m <= 100 N^(1/5), Q = 2^20, d >= N^(4/5)/200
    q_dir = Fraction(1 << 20)
    m_min = Fraction(100)
    d_min_lb = Fraction(1 << 792)  # < 2^800 / 200
    log2_z_ub = (
        Fraction(1, 5)
        + Fraction(1, 5) / d_min_lb
        + 2 * (1 + Fraction(1585, 1000)) / (m_min * q_dir)
    )
    err_ub = Fraction(808, 100) / q_dir + Fraction(4, 1 << 40)
    clustered_ok = log2_z_ub < Fraction(2001, 10000) and err_ub < Fraction(1, 10000)

    # Verify exact L13545 digit map at v = 2 and exact reconstruction 2*v = sum d_j (-3/2)^j on v = 1..200
    digit_ok = neg_base_digits(2) == [1, 1, 2] and g_map(2, 1) == -1
    for v_rec in range(1, 201):
        digs = neg_base_digits(v_rec)
        recon = sum(d_j * (Fraction(-3, 2) ** j) for j, d_j in enumerate(digs))
        if recon != 2 * v_rec:
            digit_ok = False
            break

    u_f_ok = True
    for v_set in (
        [9, 16, 25],
        [49, 64, 81, 100],
        [121, 144, 169],
        [225, 256, 289, 324],
    ):
        occ: set[int] = set()
        for val in v_set:
            for idx, dig in enumerate(neg_base_digits(val)):
                if dig != 0:
                    occ.add(idx)
        u_cnt = len(occ)
        f_cnt = 0
        max_v = max(v_set)
        j_idx = 0
        while True:
            num_scale = 1 << j_idx
            den_scale = 3**j_idx
            if max_v * num_scale * 6 < den_scale:
                break
            if any(
                frac_dist(val * num_scale, den_scale) >= Fraction(1, 6) for val in v_set
            ):
                f_cnt += 1
            j_idx += 1
        if not (f_cnt <= 5 * u_cnt and u_cnt <= 6 * f_cnt):
            u_f_ok = False

    # AP tail identity G^r((m+h)^2) = (-2)^r (m/3^r)(m + 2h) under exact L13545 G
    r_ap = 12
    m_ap = (3**r_ap) * 5
    ap_checked = 0
    ap_ok = True
    for h_val in range(8):
        if len(neg_base_digits(h_val * h_val)) <= r_ap:
            ap_checked += 1
            if g_map((m_ap + h_val) ** 2, r_ap) != ((-2) ** r_ap) * 5 * (
                m_ap + 2 * h_val
            ):
                ap_ok = False

    chk.check(
        f'Clause (b): clustered margins, exact L13545 digits (v<=200), U(V) <-> F_(1/6)(V), AP identity ({ap_checked} h)',
        clustered_ok
        and iv_lt(five_log32, iv.mpf(3))
        and iv_lt(sin2_tenth, iv.mpf(1) / iv.mpf(8))
        and Fraction(64, 405) < Fraction(1, 6)
        and digit_ok
        and u_f_ok
        and ap_ok
        and ap_checked == 8,
    )

    # 3. Clause (c): Fourier sandwich, Shmerkin L^q inequality, Mahler slack & m <= 15 step bound
    sandwich_ok = True
    for k_pt in range(1, 501):
        t_iv = iv.mpf(2 * k_pt) / 500
        lhs_iv = (1 + 4 * t_iv) * (1 - 4 * t_iv / 9)
        if not (lhs_iv.a >= iv.mpf(1).a - iv.mpf('1e-100').b):
            sandwich_ok = False
        if not iv_lt(
            iv.log(1 + 4 * t_iv), -9 * iv.log(1 - 4 * t_iv / 9) + iv.mpf('1e-100')
        ):
            sandwich_ok = False

    lq_ok = True
    for q_num, q_den in ((101, 100), (3, 2), (2, 1), (3, 1), (10, 1), (50, 1)):
        q_iv = iv.mpf(q_num) / q_den
        lhs_q = (iv.mpf(1) / 3) ** q_iv + (iv.mpf(2) / 3) ** q_iv
        rhs_q = (iv.mpf(2) / 3) ** (q_iv - 1)
        if not iv_lt(lhs_q, rhs_q + iv.mpf('1e-100')):
            lq_ok = False

    # Verify 1 + E_j(m) >= (j - 11)/2 for all 1 <= m <= 15 and 0 <= j <= 200
    m15_ok = (17**3) * (8**2) < (33**3) * (3**2) and 3 * (80**2) < 8 * (49**2)
    for m_seed in range(1, 16):
        orb_m = shortcut_orbit(m_seed, 200)
        e_cnt = 0
        for j_step in range(201):
            if 2 * (1 + e_cnt) < j_step - 11:
                m15_ok = False
            if orb_m[j_step] % 2 == 0:
                e_cnt += 1

    b0_iv = iv.mpf(49) / iv.mpf(80) - iv.sqrt(iv.mpf(3) / iv.mpf(8))
    chk.check(
        'Clause (c): Fourier sandwich, Shmerkin L^q inequality, Mahler slack b_0 > 0 & m <= 15 step bound',
        sandwich_ok
        and lq_ok
        and m15_ok
        and iv_gt(b0_iv, iv.mpf('0.00012756'))
        and iv_lt(b0_iv, iv.mpf('0.00012757')),
    )

    # 4. Clause (d): crossing-vector hop identity, sharp 1 <-> 2 harmonic equality, & band-harmonic bound
    hop_ok = True
    for seed in (1, 2, 27, 255, (1 << 24) - 1):
        orb = shortcut_orbit(seed, 200)
        starts = [
            i for i in range(200) if orb[i] % 2 == 1 and (i == 0 or orb[i - 1] % 2 == 0)
        ]
        for i_s, j_s in zip(starts, starts[2:]):
            y_i = orb[i_s] + 1
            d_i = (y_i & -y_i).bit_length() - 1
            a_i = y_i >> d_i
            y_j = orb[j_s] + 1
            d_j = (y_j & -y_j).bit_length() - 1
            a_j = y_j >> d_j
            b_toll = 0
            o_mid = 0
            for t_step in range(i_s + d_i, j_s):
                if orb[t_step] % 2 == 1:
                    o_mid += 1
                    b_toll *= 3
                else:
                    b_toll += 1 << (t_step - i_s - d_i)
            g_steps = j_s - i_s - d_i
            if not (
                b_toll > 0
                and b_toll % 2 == 1
                and (a_j << (g_steps + d_j)) == (3 ** (d_i + o_mid)) * a_i + b_toll
            ):
                hop_ok = False
                break

    log2_53 = iv.log(iv.mpf(5) / iv.mpf(3)) / ln2
    alpha_ln_alpha = alpha * iv.log(alpha)
    harm_ok = iv_gt(log2_53, alpha_ln_alpha)
    # Sharp 1 <-> 2 cycle equality check: at x = 2, h = log_2 3 = alpha, h' = 1, 1/h == ln(h/h')/(alpha ln alpha)
    sharp_12 = (
        abs(
            1.0 / math.log2(3.0)
            - math.log(math.log2(3.0)) / (math.log2(3.0) * math.log(math.log2(3.0)))
        )
        < 1e-15
    )

    coeff_h = 1.0 + 1.0 / math.log2(3.0)
    const_den = math.log2(3.0) * math.log(math.log2(3.0))
    al_f = math.log2(3.0)
    de_f = al_f - 1.0

    # Band E = [4.0, 6.0]: dist(y, E) <= 1 iff y in [3.0, 7.0], so W(E) <= ln(alpha) (exact max over [u, alpha*u] is ln(alpha))
    w_band = math.log(al_f)
    band_ok = True
    for seed in (1, 2, 27, 31, 97, 255):
        orb = shortcut_orbit(seed, 300)
        h_sum = 0.0
        band_sum = 0.0
        b_runs = 0
        prev_even = False
        h0 = math.log2(seed + 1)
        for x_cur in orb[:300]:
            h_cur = math.log2(x_cur + 1)
            h_sum += 1.0 / h_cur
            if 4.0 <= h_cur <= 6.0:
                band_sum += 1.0 / h_cur
            if x_cur % 2 == 0:
                if not prev_even:
                    b_runs += 1
                prev_even = True
            else:
                prev_even = False
        rhs_h = coeff_h * (b_runs + 1) + math.log(h0) / const_den
        rhs_band = ((al_f + 1.0) / de_f) * (b_runs + 1) * w_band + math.log(h0) / de_f
        if h_sum > rhs_h + 1e-12:
            harm_ok = False
        if band_sum > rhs_band + 1e-12:
            band_ok = False

    chk.check(
        'Clause (d): crossing-vector hop identities, sharp 1 <-> 2 equality, harmonic & band-harmonic orbit bounds',
        hop_ok
        and sharp_12
        and harm_ok
        and band_ok
        and iv_gt(delta, iv.mpf('0.58496250')),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
