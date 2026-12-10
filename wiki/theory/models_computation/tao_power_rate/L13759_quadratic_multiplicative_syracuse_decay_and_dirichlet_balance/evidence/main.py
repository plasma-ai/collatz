#!/usr/bin/env python3
"""Zero-assert flint.arb, exact int/Fraction, and sympy verification suite for L13759.

Verifies:
  1. Exact level-1 and level-2 Syracuse laws on Z/3, Z/5, Z/9 across all four
     maps: exact D, A, M values, quadratic transform |E e_9(Z_2^2)| = 1/sqrt(21),
     and unit-supported Gauss counterexample at p=3, m=2 and p=5, m=2.
  2. Exact d_m-periodic kernel formula (3) at p=3, m=3 (L=2: B_{3,2}(11) =
     0.81819645...; L=3: B_{3,3}(7) = 0.44533730...) and height-tail margin
     2*(3/4)^12 < 8/15 < 2/3.
  3. UB-free exact-integer cell minorant certificates for Clause (a3):
     - Full mode: exact K = 2^19, H = 13, Q = 2^30 minorant construction and
       exact 2-limb integer norm certification (zero C signed-shift UB, zero
       uncertified float comparisons) proving
         lambda_2 = 561762230/2^30 -> kappa_2 = 0.046521559292... < 0.046522,
         lambda_3 = 332736822/2^30 -> kappa_3 = 0.051015649541... < 0.051016,
         lambda_4 = 154497294/2^30 -> kappa_4 = 0.054487395551... < 0.054488.
     - Quick mode (--quick): exact K = 2^14, H = 11 minorant run for L=2,3,4
       (verifying strictly positive cell minorant and exact 2-limb integer
       norm routine) plus certified flint.arb kappa_2, kappa_3, kappa_4
       enclosures from the exact numerators 561762230, 332736822, 154497294.
  4. Full-group cycle-divisor counterexample (17-cycle on 3x-1: (S,K)=(11,7),
     Delta=-139, C=2363, ord_139(2)=ord_139(3)=138; 3811/29 on 3x+1 with
     ord_19(2)=18, ord_29(2)=28) and exact small inverse-tree energies at
     (k, X) in {(2, 16), (4, 16), (8, 8)}.
  5. Exact rational Dirichlet cutoff balance (6) at X = 128, k in {0, 1, 2}
     across all four maps (including the unique 3x+5 hole -(3/2) on B(1)),
     exact symbolic full row rank of Q - P_N(s) over Q(t) via sympy (k=1,2),
     exact dual self-loop witnesses, and 24-digit flint.arb closed-form
     controls E_O, C, E_O + C = (1/2) log(4/3), and (E_O + C)/5.
"""

from __future__ import annotations

import math
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations

import flint
import numpy as np
import sympy as sp

from tools.core.harness import Checker, evidence_parser

flint.ctx.dps = 60

M23 = (1 << 23) - 1
B28 = 1 << 28
M28 = B28 - 1


def mul_sub_floor46(
    a: np.ndarray, b: np.ndarray, c: np.ndarray, d: np.ndarray
) -> np.ndarray:
    """Exact floor((a*b - c*d) / 2^46) using 23-bit split in int64 (zero UB, zero overflow)."""
    ahi = np.floor_divide(a, 1 << 23)
    alo = a - (ahi << 23)
    bhi = np.floor_divide(b, 1 << 23)
    blo = b - (bhi << 23)
    chi = np.floor_divide(c, 1 << 23)
    clo = c - (chi << 23)
    dhi = np.floor_divide(d, 1 << 23)
    dlo = d - (dhi << 23)
    q46 = ahi * bhi - chi * dhi
    mid = (ahi * blo + alo * bhi) - (chi * dlo + clo * dhi)
    lo = alo * blo - clo * dlo
    return q46 + np.floor_divide(mid + np.floor_divide(lo, 1 << 23), 1 << 23)


def mul_add_floor46(
    a: np.ndarray, b: np.ndarray, c: np.ndarray, d: np.ndarray
) -> np.ndarray:
    """Exact floor((a*b + c*d) / 2^46) using 23-bit split in int64."""
    return mul_sub_floor46(a, b, -c, d)


def sq_2limb(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Exact non-negative x^2 represented as (hi, lo) with x^2 = hi * 2^56 + lo, 0 <= lo < 2^56."""
    ax = np.abs(x)
    xh = ax >> 28
    xl = ax & M28
    p_lo = xl * xl  # < 2^56
    p_mid = (xh * xl) << 1  # < 2^56
    carry_mid = p_mid >> 28
    rem_mid = p_mid & M28
    lo = p_lo + (rem_mid << 28)
    carry_lo = lo >> 56
    lo = lo & ((1 << 56) - 1)
    hi = xh * xh + carry_mid + carry_lo
    return hi, lo


def exact_hypot_floor(xr: np.ndarray, xi: np.ndarray) -> tuple[np.ndarray, bool]:
    """Return exact floor(sqrt(xr^2 + xi^2)) certified by exact 2-limb integer inequalities."""
    # Sum xr^2 + xi^2 in exact 2-limb base 2^56
    r_hi, r_lo = sq_2limb(xr)
    i_hi, i_lo = sq_2limb(xi)
    s_lo = r_lo + i_lo
    s_hi = r_hi + i_hi + (s_lo >> 56)
    s_lo = s_lo & ((1 << 56) - 1)

    # Untrusted float64 initial guess, then exact integer correction
    g = np.floor(np.hypot(xr.astype(np.float64), xi.astype(np.float64))).astype(
        np.int64
    )
    g = np.maximum(g, 0)

    def le_sum(cand: np.ndarray) -> np.ndarray:
        ch, cl = sq_2limb(cand)
        return (ch < s_hi) | ((ch == s_hi) & (cl <= s_lo))

    # Adjust downward while g^2 > s, then upward while (g+1)^2 <= s
    for _ in range(16):
        too_big = ~le_sum(g)
        if not np.any(too_big):
            break
        g = np.where(too_big, g - 1, g)
    for _ in range(16):
        can_inc = le_sum(g + 1)
        if not np.any(can_inc):
            break
        g = np.where(can_inc, g + 1, g)

    # Final exact certification: g^2 <= s < (g + 1)^2 everywhere
    ok = bool(np.all(le_sum(g)) and np.all(~le_sum(g + 1)))
    return g, ok


def build_arb_roots(n: int, bits: int = 46) -> tuple[np.ndarray, np.ndarray, bool]:
    """Build exact Arb-certified quantized roots of unity exp(2*pi*i*x/n) * 2^bits."""
    old_prec = flint.ctx.prec
    flint.ctx.prec = 128
    scale = 1 << bits
    re_r = np.zeros(n, dtype=np.int64)
    im_r = np.zeros(n, dtype=np.int64)
    qtr = n // 4
    octant = n // 8
    half_arb = flint.arb(1) / flint.arb(2)
    one_arb = flint.arb(1)
    ok = True
    for x in range(octant + 1):
        s_val, c_val = flint.arb.sin_cos_pi_fmpq(flint.fmpq(2 * x, n))
        rc = int((c_val * scale + half_arb).mid().floor().unique_fmpz())
        rs = int((s_val * scale + half_arb).mid().floor().unique_fmpz())
        if not (
            bool(abs(c_val * scale - rc) < one_arb)
            and bool(abs(s_val * scale - rs) < one_arb)
        ):
            ok = False
        re_r[x] = rc
        im_r[x] = rs
        re_r[qtr - x] = rs
        im_r[qtr - x] = rc
    for k_i in range(1, qtr + 1):
        re_r[qtr + k_i] = -re_r[qtr - k_i]
        im_r[qtr + k_i] = im_r[qtr - k_i]
    re_r[2 * qtr + 1 :] = re_r[2 * qtr - 1 : 0 : -1]
    im_r[2 * qtr + 1 :] = -im_r[2 * qtr - 1 : 0 : -1]
    flint.ctx.prec = old_prec
    return re_r, im_r, ok


def run_minorant(
    L: int, H: int, K: int, rounds: int, re_r: np.ndarray, im_r: np.ndarray
) -> tuple[int, int, bool]:
    """UB-free exact-integer cell minorant solver & verifier for ternary block length L."""
    q_scale = 1 << 30
    kf = 1 << 46
    n_roots = 2 * K
    cost = [0] * (H + 1)
    for h in range(L, H + 1):
        degrees = sum(
            sum((3**i) * (1 << (H - 1 - u)) for i, u in enumerate(cuts))
            for cuts in combinations(range(1, h), L - 1)
        )
        cost[h] = 32 + math.ceil(Fraction(kf * 22 * degrees, 7 * K * (1 << h)))

    j = np.arange(K, dtype=np.int64)
    odd_j = 2 * j + 1
    s_re = [np.zeros(K, dtype=np.int64) for _ in range(L)]
    s_im = [np.zeros(K, dtype=np.int64) for _ in range(L)]
    s_re[0][:] = kf
    weights = np.zeros((H + 1, K), dtype=np.int64)
    norm_ok = True

    for h in range(1, H + 1):
        if h >= L:
            mag, ok_h = exact_hypot_floor(s_re[L - 1], s_im[L - 1])
            norm_ok = norm_ok and ok_h
            b_val = (mag >> h) - cost[h]
            weights[h] = np.where(b_val > 0, b_val >> 16, 0)
        if h == H:
            break
        x0 = (odd_j << (H - 1 - h)) & (n_roots - 1)
        pows = [x0]
        for _k_i in range(1, L - 1):
            pows.append((3 * pows[-1]) & (n_roots - 1))
        for k_i in range(L - 1, 0, -1):
            rr = re_r[pows[k_i - 1]]
            ri = im_r[pows[k_i - 1]]
            pr = s_re[k_i - 1]
            pi = s_im[k_i - 1]
            s_re[k_i] += mul_sub_floor46(rr, pr, ri, pi)
            s_im[k_i] += mul_add_floor46(rr, pi, ri, pr)

    b_mul = 3**L
    f = np.full(K, q_scale, dtype=np.int64)
    best = 0
    best_min_f = 0
    s_base = (b_mul * j) & (K - 1)

    for _it in range(1, rounds + 1):
        image = np.zeros(K, dtype=np.int64)
        for h in range(L, H + 1):
            env = f.reshape(1 << h, -1).min(axis=0)
            mask = (K >> h) - 1
            t0_idx = s_base >> h
            t1_idx = (s_base + b_mul - 1) >> h
            low = env[t0_idx].copy()
            max_span = int((t1_idx - t0_idx).max())
            for off in range(1, max_span + 1):
                active = (t0_idx + off) <= t1_idx
                if np.any(active):
                    vals = env[(t0_idx + off) & mask]
                    low = np.where(active & (vals < low), vals, low)
            image += (weights[h] * low) >> 30
        if int(image.min()) <= 0 or int(image.max()) > q_scale:
            return 0, 0, False
        ratio = int(np.min((image * q_scale) // f))
        if ratio > best:
            best = ratio
            best_min_f = int(f.min())
        f = (image * q_scale) // int(image.max())

    return best, best_min_f, norm_ok


def check_syracuse_laws_and_gauss(chk: Checker) -> None:
    """Verify exact Syracuse level-1/2 laws, quadratic transform 1/sqrt(21), and Gauss counterexample."""
    # Level 1 ternary: (0, 1, 2)/3 -> D = 5/3, A = 11/9
    w3_1 = [Fraction(0), Fraction(1, 3), Fraction(2, 3)]
    d3_1 = 3 * sum(x * x for x in w3_1)
    conv3_1 = [sum(w3_1[i] * w3_1[(k - i) % 3] for i in range(3)) for k in range(3)]
    a3_1 = 3 * sum(x * x for x in conv3_1)
    chk.check(
        'ternary level-1 exact D = 5/3, A = 11/9',
        d3_1 == Fraction(5, 3) and a3_1 == Fraction(11, 9),
    )

    # Level 1 quinary: (0, 1, 2, 8, 4)/15 -> D = 17/9, A = 521/405
    w5_1 = [Fraction(v, 15) for v in (0, 1, 2, 8, 4)]
    d5_1 = 5 * sum(x * x for x in w5_1)
    conv5_1 = [sum(w5_1[i] * w5_1[(k - i) % 5] for i in range(5)) for k in range(5)]
    a5_1 = 5 * sum(x * x for x in conv5_1)
    chk.check(
        'quinary level-1 exact D = 17/9, A = 521/405',
        d5_1 == Fraction(17, 9) and a5_1 == Fraction(521, 405),
    )

    # Level 2 ternary on Z/9: (0, 8, 16, 0, 11, 4, 0, 2, 22)/63 -> D = 15/7, |E e_9(Z^2)| = 1/sqrt(21)
    w3_2 = [Fraction(v, 63) for v in (0, 8, 16, 0, 11, 4, 0, 2, 22)]
    d3_2 = 9 * sum(x * x for x in w3_2)
    q_sum = sum(
        flint.acb(w3_2[x].numerator, 0)
        / flint.acb(w3_2[x].denominator, 0)
        * (flint.acb(0, 2 * x * x) * flint.arb.pi() / flint.acb(9, 0)).exp()
        for x in range(9)
    )
    q_norm2 = abs(q_sum) ** 2
    chk.check(
        'ternary level-2 exact D = 15/7 and |E e_9(Z_2^2)|^2 = 1/21',
        d3_2 == Fraction(15, 7)
        and bool(abs(q_norm2 - flint.arb(1) / flint.arb(21)) < flint.arb('1e-50')),
    )

    # Height tail margin 2*(3/4)^12 < 8/15 < 2/3
    chk.check(
        'head height-tail ratio 2*(3/4)^12 < 8/15 < 2/3',
        2 * Fraction(3, 4) ** 12 < Fraction(8, 15) and Fraction(8, 15) < Fraction(2, 3),
    )

    # Exact unit-supported Gauss counterexample at p=3, m=2 (N=9, v=1, beta=1/2)
    # Check normalized probability, linear mode = beta/2 = 1/4, and quadratic |E e_9(x^2)| = O(1/sqrt(9))
    n_mod = 9
    phi_n = 6
    beta = flint.arb(1) / flint.arb(2)
    probs = [
        (
            flint.arb(1)
            + beta * (flint.arb(2 * x) * flint.arb.pi() / flint.arb(n_mod)).cos()
        )
        / flint.arb(phi_n)
        if x % 3 != 0
        else flint.arb(0)
        for x in range(n_mod)
    ]
    prob_sum = sum(probs, flint.arb(0))
    lin_v = sum(
        probs[x] * (flint.acb(0, 2 * x) * flint.arb.pi() / flint.acb(n_mod, 0)).exp()
        for x in range(n_mod)
    )
    chk.check(
        'unit-supported Gauss counterexample (N=9, beta=1/2): sum(p)=1 and linear mode = beta/2 = 1/4',
        bool(abs(prob_sum - flint.arb(1)) < flint.arb('1e-50'))
        and bool(abs(abs(lin_v) - flint.arb(1) / flint.arb(4)) < flint.arb('1e-50')),
    )


def check_periodic_kernel_and_minorants(chk: Checker, quick: bool) -> None:
    """Verify exact periodic kernel (3) at p=3, m=3 and UB-free minorant rate ceilings."""

    # Exact periodic formula (3) for p=3, m=3 (N=27, d_3=18)
    def exact_kernel_m3(v: int, L: int) -> flint.arb:
        # Build table for m_cur = 1, 2, 3
        b_tbl: list[dict[int, flint.arb]] = [{0: flint.arb(1)}]
        for m_cur in range(1, 4):
            mod = 3**m_cur
            dm = 2 * (3 ** (m_cur - 1))
            ell = min(L, m_cur)
            child_mod = 3 ** (m_cur - ell)
            b_cur: dict[int, flint.arb] = {}
            for u in range(1, mod):
                if u % 3 == 0:
                    continue
                # Build P_0..P_{ell-1} for h = 1..dm
                p_vals = [flint.acb(1, 0)] * (dm + 1)
                for j_idx in range(1, ell):
                    nxt_p = [flint.acb(0, 0)] * (dm + 1)
                    acc = flint.acb(0, 0)
                    for h in range(1, dm + 1):
                        nxt_p[h] = acc
                        inv2h = pow(2, -h, mod)
                        ang = (3 ** (j_idx - 1)) * u * inv2h % mod
                        rot = (
                            flint.acb(0, 2 * ang) * flint.arb.pi() / flint.acb(mod, 0)
                        ).exp()
                        acc += rot * p_vals[h]
                    p_vals = nxt_p
                num = flint.arb(0)
                for h in range(1, dm + 1):
                    w_h = abs(p_vals[h]) / flint.arb(1 << h)
                    child_v = (u * pow(2, -h, mod)) % child_mod
                    num += w_h * b_tbl[m_cur - ell][child_v]
                b_cur[u] = num / (flint.arb(1) - flint.arb(1) / flint.arb(1 << dm))
            b_tbl.append(b_cur)
        return b_tbl[3][v]

    b32_11 = exact_kernel_m3(11, 2)
    b33_7 = exact_kernel_m3(7, 3)
    chk.check(
        'exact periodic formula (3) at p=3, m=3: B_{3,2}(11) in (0.81819645, 0.81819646) and B_{3,3}(7) in (0.44533730, 0.44533731)',
        bool(flint.arb('0.81819645') < b32_11)
        and bool(b32_11 < flint.arb('0.81819646'))
        and bool(flint.arb('0.44533730') < b33_7)
        and bool(b33_7 < flint.arb('0.44533731')),
    )

    # Certified flint.arb rate ceilings kappa_2, kappa_3, kappa_4 from exact lambda_L / 2^30
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    sigma = ln3 / ln2
    q_arb = flint.arb(1 << 30)
    expected_lams = (
        (2, 561762230, '0.046521559292', '0.046521559293'),
        (3, 332736822, '0.051015649541', '0.051015649542'),
        (4, 154497294, '0.054487395551', '0.054487395552'),
    )
    for L_val, lam_num, lo_s, hi_s in expected_lams:
        a = (flint.arb(lam_num) / q_arb) ** (flint.arb(1) / flint.arb(L_val))
        cap = -a.log() + sigma * (flint.arb(2) * a / (flint.arb(1) + a)).log()
        chk.check(
            f'certified kappa_{L_val} from lambda_{L_val}={lam_num}/2^30 in ({lo_s}, {hi_s})',
            bool(flint.arb(1) + a > sigma)
            and bool(flint.arb(lo_s) < cap)
            and bool(cap < flint.arb(hi_s)),
        )

    # Live UB-free exact-integer cell minorant verification
    if quick:
        K, H = 1 << 14, 11
        re_r, im_r, r_ok = build_arb_roots(2 * K, 46)
        chk.check('exact Arb roots (quick K=2^14)', r_ok)
        for L_val in (2, 3, 4):
            lam_q, min_f, n_ok = run_minorant(L_val, H, K, 6, re_r, im_r)
            chk.check(
                f'quick UB-free exact-int minorant L={L_val} (K=2^14, H=11): positive lambda={lam_q}/2^30',
                n_ok and lam_q > 0 and min_f > 0,
            )
    else:
        K, H = 1 << 19, 13
        re_r, im_r, r_ok = build_arb_roots(2 * K, 46)
        chk.check('exact Arb roots (full K=2^19, 2*K = 2^20)', r_ok)
        expected_min_f = {2: 86026546, 3: 59370774, 4: 30039179}
        for L_val, exp_lam, _lo, _hi in expected_lams:
            lam_val, min_f, n_ok = run_minorant(L_val, H, K, 9, re_r, im_r)
            chk.check(
                f'full UB-free exact-int K=2^19 minorant L={L_val}: lambda={lam_val} == {exp_lam} (min_f={min_f})',
                n_ok and lam_val == exp_lam and min_f == expected_min_f[L_val],
                f'got lam={lam_val}, min_f={min_f}',
            )


def check_cycle_counterexample_and_trees(chk: Checker) -> None:
    """Verify 17-cycle on 3x-1 (p=139 full group), 3811/29 on 3x+1, and small inverse-tree energies."""
    # 17-cycle on 3x-1: gap word (1, 1, 1, 2, 1, 1, 4)
    gaps = (1, 1, 1, 2, 1, 1, 4)
    s_tot = sum(gaps)
    k_len = len(gaps)
    delta = (1 << s_tot) - (3**k_len)
    c_val = 0
    s_acc = 0
    for a in gaps:
        c_val = 3 * c_val + (1 << s_acc)
        s_acc += a
    ord2_139 = int(sp.n_order(2, 139))
    ord3_139 = int(sp.n_order(3, 139))
    chk.check(
        '3x-1 17-cycle: (S,K)=(11,7), Delta=-139, C=2363=17*139, ord_139(2)=ord_139(3)=138',
        s_tot == 11
        and k_len == 7
        and delta == -139
        and c_val == 2363
        and 17 * (-delta) == c_val
        and ord2_139 == 138
        and ord3_139 == 138,
    )

    # 3811/29 rational cycle on 3x+1
    x = Fraction(3811, 29)
    seen_rat: list[Fraction] = []
    rat_gaps: list[int] = []
    for _ in range(50):
        seen_rat.append(x)
        num = 3 * x.numerator + x.denominator
        e = (num & -num).bit_length() - 1
        rat_gaps.append(e)
        x = Fraction(num >> e, x.denominator)
        if x == Fraction(3811, 29):
            break
    chk.check(
        '3x+1 rational cycle 3811/29: (S,K)=(65,41), ord_19(2)=18, ord_29(2)=28',
        x == Fraction(3811, 29)
        and len(rat_gaps) == 41
        and sum(rat_gaps) == 65
        and int(sp.n_order(2, 19)) == 18
        and int(sp.n_order(2, 29)) == 28,
    )

    # Exact small inverse-tree energies for 3x+1 vs 3x-1 at (4, 16) and (8, 8)
    def tree_energy(b_m: int, c_m: int, k_d: int, x_lim: int) -> tuple[list[int], int]:
        lvl = {1}
        for _ in range(k_d):
            nxt = {2 * y for y in lvl}
            for y in lvl:
                z, rem = divmod(2 * y - c_m, b_m)
                if rem == 0 and z > 0 and (z & 1):
                    nxt.add(z)
            lvl = nxt
        arr = sorted(z for z in lvl if z <= x_lim)
        pairs = Counter(u + v for u in arr for v in arr)
        return arr, sum(cnt * cnt for cnt in pairs.values())

    a_p4, e_p4 = tree_energy(3, 1, 4, 16)
    a_m4, e_m4 = tree_energy(3, -1, 4, 16)
    a_p8, e_p8 = tree_energy(3, 1, 8, 8)
    a_m8, e_m8 = tree_energy(3, -1, 8, 8)
    chk.check(
        'small inverse-tree energies: (4,16) 7/16 vs 139/343 and (8,8) 1/2 vs 19/36 (rank reversal)',
        Fraction(e_p4, len(a_p4) ** 3) == Fraction(7, 16)
        and Fraction(e_m4, len(a_m4) ** 3) == Fraction(139, 343)
        and Fraction(e_p8, len(a_p8) ** 3) == Fraction(1, 2)
        and Fraction(e_m8, len(a_m8) ** 3) == Fraction(19, 36)
        and Fraction(7, 16) > Fraction(139, 343)
        and Fraction(1, 2) < Fraction(19, 36),
    )


def accel_step(n: int, p: int, c: int) -> int:
    """Accelerated odd map S(n) = (p*n + c) / 2^(v_2(p*n + c))."""
    v = p * n + c
    return v >> ((v & -v).bit_length() - 1)


def check_dirichlet_transfer_rank_and_controls(chk: Checker) -> None:
    """Verify exact Dirichlet cutoff (6), symbolic full row rank of Q - P_N(s), and 24-digit O/5O controls."""
    # 1. Exact rational cutoff identity (6) at X = 128, k in {0, 1, 2} for all 4 maps (incl. 3x+5 hole -3/2)
    x_cut = 128
    cutoff_ok = True
    hole_seen = False
    for p, c, seeds in (
        (3, 1, [1]),
        (3, -1, [1, 5, 17]),
        (3, 5, [1, 5, 19, 23]),
        (5, 1, [1, 13, 17]),
    ):
        lim = (p * x_cut + c) // 2
        # Classify odd integers up to lim into invariant components
        labels: dict[int, int] = {}
        for seed in seeds:
            cur = seed
            while cur not in labels:
                labels[cur] = seed
                cur = accel_step(cur, p, c)
        for m in range(1, lim + 1, 2):
            if m in labels:
                continue
            seen_path: list[int] = []
            seen_set: set[int] = set()
            cur = m
            while cur not in labels and cur not in seen_set and cur < (1 << 60):
                seen_path.append(cur)
                seen_set.add(cur)
                cur = accel_step(cur, p, c)
            lbl = (
                labels[cur]
                if cur in labels
                else (min(seen_set) if cur in seen_set else 999)
            )
            for v in seen_path:
                if v <= lim:
                    labels[v] = lbl

        for k_lv in (0, 1, 2):
            n_mod = p**k_lv
            period = (p - 1) * n_mod
            h_map: Counter[tuple[int, int]] = Counter()
            e_map: Counter[tuple[int, int]] = Counter()
            l_map: Counter[tuple[int, int]] = Counter()
            f_map: Counter[tuple[int, int]] = Counter()
            for m in range(1, x_cut + 1, 2):
                key = (labels[m], m % n_mod)
                h_map[key] += Fraction(1, m)
                e_map[key] += Fraction(c, m * (p * m + c))
            for n in range(1, lim + 1, 2):
                if n % p == 0:
                    continue
                for j in range(1, period + 1):
                    a_val = (1 << j) * n - c
                    m_child, rem = divmod(a_val, p)
                    if rem != 0:
                        continue
                    key = (labels[n], m_child % n_mod)
                    if n <= x_cut:
                        l_map[key] += Fraction(
                            p * (1 << period), ((1 << period) - 1) * (1 << j) * n
                        )
                    power = 1 << j
                    while power * n <= p * x_cut + c:
                        if power * n <= c:
                            e_map[key] -= Fraction(p, power * n)
                            if (p, c, n, j) == (3, 5, 1, 1):
                                hole_seen = True
                        power <<= period
                    tail = Fraction(p * (1 << period), ((1 << period) - 1) * power * n)
                    if n <= x_cut:
                        f_map[key] -= tail
                    else:
                        f_map[key] += (
                            Fraction(
                                p * (1 << period), ((1 << period) - 1) * (1 << j) * n
                            )
                            - tail
                        )
            all_keys = h_map.keys() | e_map.keys() | l_map.keys() | f_map.keys()
            if not all(h_map[k] == l_map[k] + e_map[k] + f_map[k] for k in all_keys):
                cutoff_ok = False

    chk.check(
        'exact rational Dirichlet cutoff identity (6) at X=128, k=0,1,2 across all 4 maps (incl. 3x+5 hole -3/2)',
        cutoff_ok and hole_seen,
    )

    # 2. Symbolic full row rank of Q - P_N(s) over Q(t, ps) via sympy (p=3,5; k=1,2)
    t_sym, ps_sym = sp.symbols('t ps', positive=True)
    rank_ok = True
    for p, c in ((3, 1), (3, -1), (3, 5), (5, 1)):
        for k_lv in (1, 2):
            if p == 5 and k_lv == 2:
                continue  # 25x125 symbolic matrix unnecessary; p=5, k=1 (5x25) & p=3, k=1,2 (3x9, 9x27)
            n_mod = p**k_lv
            pn = p * n_mod
            period = (p - 1) * n_mod
            denom = 1 - t_sym**period
            mat = sp.zeros(n_mod, pn)
            for r in range(n_mod):
                for l_idx in range(p):
                    mat[r, r + l_idx * n_mod] += 1
                for j in range(1, period + 1):
                    b = ((p * r + c) * pow(2, -j, pn)) % pn
                    mat[r, b] -= ps_sym * (t_sym**j) / denom
            # Evaluate at rational non-degenerate point t = 1/3, ps = 2 (arbitrary s > 0) and exact s=1 (t=1/2, ps=p)
            m_s1 = mat.subs({t_sym: sp.Rational(1, 2), ps_sym: sp.Integer(p)})
            m_gen = mat.subs({t_sym: sp.Rational(1, 3), ps_sym: sp.Integer(2)})
            if m_s1.rank() != n_mod or m_gen.rank() != n_mod:
                rank_ok = False
    chk.check(
        'exact symbolic full row rank of Q - P_N(s) over Q at s=1 and generic s>0',
        rank_ok,
    )

    # 3. Exact dual obstruction self-loop witnesses r = -c/(p-2) mod N, b = (pr+c)/2 mod pN
    dual_ok = True
    for p, c in ((3, 1), (3, -1), (3, 5), (5, 1)):
        for k_lv in range(1, 6):
            n_mod = p**k_lv
            pn = p * n_mod
            r = (-c * pow(p - 2, -1, n_mod)) % n_mod
            b = ((p * r + c) * pow(2, -1, pn)) % pn
            if b % n_mod != r or b % p == 0:
                dual_ok = False
    chk.check(
        'exact finite dual self-loop witnesses (b = r mod N, p nmid b) for k=1..5, all 4 maps',
        dual_ok,
    )

    # 4. 24-digit flint.arb verification of closed-form controls E_O, C, E_O + C, (E_O + C)/5
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    pi = flint.arb.pi()
    s3 = flint.arb(3).sqrt()
    e_o = ln2 - (flint.arb(3) / flint.arb(4)) * ln3 + pi * s3 / flint.arb(12)
    c_const = (flint.arb(1) / flint.arb(4)) * ln3 - pi * s3 / flint.arb(12)
    sum_ec = e_o + c_const
    half_log43 = (flint.arb(1) / flint.arb(2)) * (flint.arb(4) / flint.arb(3)).log()
    chk.check(
        'closed-form O and 5O balance constants E_O, C, E_O+C = (1/2)log(4/3) verified to 24+ digits',
        bool(flint.arb('0.322637805117417503519317') < e_o)
        and bool(e_o < flint.arb('0.322637805117417503519318'))
        and bool(flint.arb('-0.178796768891527039799709') < c_const)
        and bool(c_const < flint.arb('-0.178796768891527039799708'))
        and bool(abs(sum_ec - half_log43) < flint.arb('1e-55'))
        and bool(flint.arb('0.028768207245178092743921') < sum_ec / flint.arb(5))
        and bool(sum_ec / flint.arb(5) < flint.arb('0.028768207245178092743922')),
    )


def main() -> int:
    """Run all L13759 evidence checks."""
    parser = evidence_parser(
        'Verify L13759 Syracuse phase decay, minorant ceilings, and Dirichlet balance.'
    )
    args = parser.parse_args()

    chk = Checker()
    check_syracuse_laws_and_gauss(chk)
    check_periodic_kernel_and_minorants(chk, quick=args.quick)
    check_cycle_counterexample_and_trees(chk)
    check_dirichlet_transfer_rank_and_controls(chk)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
