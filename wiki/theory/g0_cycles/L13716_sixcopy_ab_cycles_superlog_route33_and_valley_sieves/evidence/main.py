#!/usr/bin/env python3
"""Exact integer, Fraction, and 150-dps mpmath.iv verification suite for L13716.

Verifies:
  1. Clause (a) single-congruence Holder floor d/(2-d), six-piece floor 3d/4,
     and exact spread <= 4 integer gate & exponent < 213/500.
  2. Clause (b) six-copy {110, 10} exponent arithmetic (< 5461/25000,
     0.899165686044 < 9/10, and 5461/6000).
  3. Clause (c) Route 33 climb/descent digits, v_3(f_i - f_j) <= 6, simplex
     covering binom(12 d^2 + 6 d - 1, 3 d - 1) <= (20 d)^(3 d), and balanced
     Sturmian rational cycle control.
  4. Clauses (d)-(e) exact rational valley h = 51/13, live Farey walk
     certifying the exact 99-digit Route 33 period floor and 29-digit {110, 10}
     period floor, and the 247T swap bound check.
"""

from __future__ import annotations

import math
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

mp: Any = _mp

def check_truncated(iv_val: Any, prefix_str: str) -> bool:
    """Return True iff iv_val lies strictly inside [prefix, prefix + 1 ULP]."""
    dot = prefix_str.index('.')
    digits = len(prefix_str) - dot - 1
    lo = mp.mpf(prefix_str)
    hi = lo + mp.mpf(10) ** (-digits)
    return bool(mp.mpf(iv_val.a) >= lo and mp.mpf(iv_val.b) <= hi)

def farey_min_denom(target_iv: Any, eta_bound: Fraction) -> int:
    """Certified lower bound on q for any positive p/q with 0 < p - q*target < eta_bound."""
    # Expand continued fraction of target_iv until upper convergent p/d has p - d*target < eta_bound
    lo = mp.mpf(target_iv.a)
    hi = mp.mpf(target_iv.b)
    # Use high-precision CF convergents p_k / q_k of midpoint, verified with interval [lo, hi]
    mid = (lo + hi) / 2
    p_prev, p_cur = 0, 1
    q_prev, q_cur = 1, 0
    rem = mid
    a_num, b_den = 0, 1  # lower neighbor a/b < target
    c_num, d_den = 1, 0  # upper neighbor c/d > target
    eta_mp = mp.mpf(eta_bound.numerator) / mp.mpf(eta_bound.denominator)
    for _ in range(400):
        a_k = int(mp.floor(rem))
        p_next = a_k * p_cur + p_prev
        q_next = a_k * q_cur + q_prev
        if mp.mpf(p_next) > mp.mpf(q_next) * hi:
            # upper convergent
            c_num, d_den = p_next, q_next
            if mp.mpf(c_num) - mp.mpf(d_den) * lo < eta_mp:
                break
        elif mp.mpf(p_next) < mp.mpf(q_next) * lo:
            a_num, b_den = p_next, q_next
        p_prev, p_cur = p_cur, p_next
        q_prev, q_cur = q_cur, q_next
        rem = mp.mpf(1) / (rem - a_k)
    # Walk semiconvergents between a/b and c/d: while (a+c) - (b+d)*hi > 0 and (a+c) - (b+d)*lo >= eta_mp,
    # tighten upper neighbor c/d <- (a+c)/(b+d); else if (a+c) < (b+d)*lo, tighten lower neighbor.
    # Actually we want the last pair (a/b, c/d) with det = 1 where c - d*lo >= eta_mp!
    # Re-do via direct Stern-Brocot / CF mediant walk starting from floor(target)/1 and (floor+1)/1.
    fl = int(mp.floor(lo))
    a_num, b_den = fl, 1
    c_num, d_den = fl + 1, 1
    while True:
        # Advance lower or upper neighbor via integer steps while keeping det = 1
        # Check if upper neighbor c/d already violates c - d*lo < eta_mp
        if mp.mpf(c_num) - mp.mpf(d_den) * lo < eta_mp:
            # Backtrack is not needed if we stop BEFORE crossing eta_mp
            break
        # Find step on mediant (a + k c) / (b + k d) vs target
        # If (a + c) / (b + d) < lo: step lower neighbor by k = floor((b*lo - a) / (c - d*lo))
        if mp.mpf(a_num + c_num) < mp.mpf(b_den + d_den) * lo:
            k_step = int(
                mp.floor((mp.mpf(b_den) * lo - mp.mpf(a_num)) / (mp.mpf(c_num) - mp.mpf(d_den) * lo))
            )
            k_step = max(1, k_step)
            while mp.mpf(a_num + k_step * c_num) >= mp.mpf(b_den + k_step * d_den) * lo:
                k_step -= 1
            a_num += k_step * c_num
            b_den += k_step * d_den
        else:
            # (a + c)/(b + d) > hi: check if it still has error >= eta_mp
            if mp.mpf(a_num + c_num) - mp.mpf(b_den + d_den) * hi < eta_mp:
                # Next mediant drops below eta_mp; every fraction strictly between a/b and c/d
                # has denominator >= b + d!
                return b_den + d_den
            # Step upper neighbor by k while keeping (c + k a) - (d + k b)*hi >= eta_mp
            denom_step = mp.mpf(b_den) * hi - mp.mpf(a_num)
            num_step = mp.mpf(c_num) - mp.mpf(d_den) * hi - eta_mp
            k_step = int(mp.floor(num_step / denom_step)) if num_step > 0 else 0
            k_step = max(1, k_step)
            while (
                k_step > 0
                and mp.mpf(c_num + k_step * a_num) - mp.mpf(d_den + k_step * b_den) * hi < eta_mp
            ):
                k_step -= 1
            if k_step == 0:
                return b_den + d_den
            c_num += k_step * a_num
            d_den += k_step * b_den
    return b_den + d_den

def main(argv: list[str] | None = None) -> int:
    """Run the L13716 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13716: six-copy {110, 10} cycles, superlog Route 33, and valley sieves.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13716 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): Holder floors and spread <= 4 integer gate
    mp.mp.dps = 400
    iv: Any = mp.iv
    iv.dps = 400
    ln2 = iv.log(2)
    ln3 = iv.log(3)
    alpha = ln3 / ln2
    t_val = alpha - 1
    h2_t = -(t_val * iv.log(t_val) + (1 - t_val) * iv.log(1 - t_val)) / ln2
    d_val = h2_t / alpha
    holder_floor = d_val / (2 - d_val)
    six_piece = 3 * d_val / 4
    phi = (1 + iv.sqrt(5)) / 2
    s2 = 1 + iv.sqrt(2)
    spread4_exp = (iv.log(phi) + (2 * t_val - 1) * iv.log(s2 / (phi * phi))) / ln3
    int_gate = ((16181**4) * 24143) ** 250 < (3**639) * (10000**1250)

    chk.check(
        'Clause (a) 400-dps d/(2-d) = 0.446889479201..., 3d/4 = 0.463293311920..., spread<=4 = 0.425481671552... < 213/500',
        check_truncated(d_val, '0.617724415894')
        and check_truncated(holder_floor, '0.446889479201')
        and check_truncated(six_piece, '0.463293311920')
        and check_truncated(spread4_exp, '0.425481671552')
        and mp.mpf(spread4_exp.b) < mp.mpf(213) / 500
        and int_gate,
    )

    # 2. Clause (b): six-copy {110, 10} exponent algebra
    z_base = Fraction(13, 2)
    z_plus = Fraction(78061, 10000)
    delta_six = iv.mpf(1) / iv.mpf(10**6)
    six_exp = 2 * delta_six + (iv.mpf(6) / 5) * (
        iv.log(iv.mpf(5095) / 2) / (6 * ln2)
        - (1 / alpha - delta_six) * (iv.log(iv.mpf(13) / 2) / ln2)
    )
    sigma_ab = Fraction(5461, 25000)
    omega_ww = Fraction(41163051, 10**7)
    prod_ww = sigma_ab * omega_ww
    prod_l13505 = sigma_ab * Fraction(25, 6)

    chk.check(
        'Clause (b) six-copy exponent < 5461/25000, Wu-Wang product == 224791421511/250000000000 < 9/10, L13505 == 5461/6000',
        z_plus**6 >= 3 * (z_base**6)
        and mp.mpf(six_exp.b) < mp.mpf(5461) / 25000
        and prod_ww == Fraction(224791421511, 250000000000)
        and prod_ww < Fraction(9, 10)
        and prod_l13505 == Fraction(5461, 6000),
    )

    # 3. Clause (c): Route 33 climb/descent digits, v_3 <= 6, simplex covering, Sturmian control
    # A = 110 (9x+5)/8, B = 10 (3x+1)/4; in h = (x-1)/6: A(h) = (9h+1)/8, B(h) = (3h+1)/4... wait:
    # A(6h+1) = (54h+14)/8 = (27h+7)/4? No: 110 -> x -> (3x+1)/2 -> (9x+5)/4 -> (9x+5)/8!
    # At x = 6h + 1: (9(6h+1) + 5)/8 = (54h + 14)/8 -> h' = (x' - 1)/6 = (54h + 6)/48 = (9h + 1)/8.
    # For B = 10: (3(6h+1) + 1)/4 = (18h + 4)/4 -> h' = (18h)/24 = 3h/4.
    def apply_word_h(word_ab: str) -> tuple[Fraction, Fraction]:
        """Return (slope, intercept) on h = (x - 1)/6 for word in {A, B}."""
        sl = Fraction(1, 1)
        ic = Fraction(0, 1)
        for ch in word_ab:
            if ch == 'A':
                sl = sl * Fraction(9, 8)
                ic = ic * Fraction(9, 8) + Fraction(1, 8)
            else:
                sl = sl * Fraction(3, 4)
                ic = ic * Fraction(3, 4)
        return sl, ic

    climb_words = ['AAAAB', 'AAABA', 'AABAA', 'ABAAA', 'BAAAA']
    climb_digits = sorted(int(apply_word_h(w)[1] * 16384) for w in climb_words)
    desc_digits = sorted(int(apply_word_h(w)[1] * 32) for w in ('AB', 'BA'))
    max_v3 = 0
    for i, fi in enumerate(climb_digits):
        for fj in climb_digits[i + 1 :]:
            diff = abs(fi - fj)
            v3 = 0
            while diff % 3 == 0:
                diff //= 3
                v3 += 1
            if v3 > max_v3:
                max_v3 = v3

    simplex_ok = all(
        math.comb(12 * d * d + 6 * d - 1, 3 * d - 1) <= (20 * d) ** (3 * d)
        for d in range(2, 41)
    )
    chk.check(
        f'Clause (c) Route 33 digits {climb_digits} / {desc_digits}, max v_3 = {max_v3} <= 6, simplex cover d=2..40',
        climb_digits == [7395, 7907, 8483, 9131, 9860]
        and desc_digits == [3, 4]
        and max_v3 <= 6
        and simplex_ok,
    )

    # 4. Clause (d): exact rational valley h = 51/13 and live Farey 99-digit period floor
    h_rat = Fraction(51, 13)
    # 1 climb (BAAAA -> 9860/16384? Let's test all 5 climbs + 2 descents for h = 51/13)
    found_51_13 = False
    for f_c in climb_digits:
        h1 = (19683 * h_rat + f_c) / 16384
        for d1 in desc_digits:
            h2 = (27 * h1 + d1) / 32
            for d2 in desc_digits:
                h3 = (27 * h2 + d2) / 32
                if h3 == h_rat:
                    found_51_13 = True
    chk.check(
        'Clause (d1) exact Route 33 rational valley h = 51/13 (x = 319/13, s = 1, t = 2)',
        found_51_13,
    )

    k_r33_live = 3 * farey_min_denom(3 * alpha, Fraction(6, 1 << 332))
    k_r33_expected = 911103872450681792581904018794276516086007868645731660155183922765510884785143299405304437390578757
    chk.check(
        f'Clause (d1) live Farey 99-digit Route 33 period floor == {k_r33_expected}',
        k_r33_live == k_r33_expected,
    )

    # 5. Clause (e): live Farey 29-digit {110, 10} period floor and 247T swap bound
    k_ab_live = farey_min_denom(alpha, Fraction(41, 10**30))
    k_ab_expected = 11322003431549588082278945047
    # Check 247T swap inequality at K = k_ab_expected
    r_test = 247_000_000_000_000
    n_lo = Fraction(158496, 100000) * k_ab_expected
    c_hi = Fraction(58498, 100000)
    log2_xmin_hi = math.log2(360.0) + 14.3 * math.log2(float(k_ab_expected))
    swap_lhs = float(n_lo) / r_test
    swap_rhs = 4.0 + 1e-20 + log2_xmin_hi + float(c_hi) * (r_test + 1) / 2.0
    chk.check(
        f'Clause (e) live Farey 29-digit {{110, 10}} period floor == {k_ab_expected} and r > 247T swap inequality',
        k_ab_live == k_ab_expected and swap_lhs > swap_rhs,
    )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    raise SystemExit(main())
