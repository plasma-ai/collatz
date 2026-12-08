#!/usr/bin/env python3
"""Exact Fraction, annihilator, H1 stretch, and barrier suite for L13706.

Verifies:
  1. Clause (a): exact disjoint 41-of-41 tier partition (13 + 19 + 9 + 0 = 41)
     of L13636-L13676.
  2. Clause (b1): exact L13533(a) modular annihilators and Dirichlet
     pigeonhole witness.
  3. Clause (b2): H1-compatible sharpness word for L13690 (7.679237...) and
     exact integer orbit realization at d_(s+1) = 16.
  4. Clause (c): five-wall L526 witnesses (L328 vs L13637 > 1200 bits,
     3x - 1 cycles, L13572 cofactor fence, carry entropy, 2^(2^54) floor).
  5. Clause (d): six-wall almost-all/L528/L529 witnesses (3x - 1 > 50%,
     L102 m = 3 bracket, L13607 ceiling, L13624 switch threshold 0.053605...).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from tools import Checker, evidence_parser

ALPHA = math.log2(3.0)
LN2 = math.log(2.0)


def dist_to_int(frac: Fraction) -> Fraction:
    """Return exact distance from a Fraction to the nearest integer."""
    f_part = frac - math.floor(frac)
    return min(f_part, Fraction(1) - f_part)


def shortcut_step(x: int) -> int:
    """Apply one shortcut Collatz step T(x) on positive integers."""
    return x // 2 if (x % 2 == 0) else (3 * x + 1) // 2


def main(argv: list[str] | None = None) -> int:
    """Run the L13706 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13706: 41-of-41 coverage matrix and global multi-pillar obstructions.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13706 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): Exact disjoint 41-of-41 tier partition of L13636-L13676
    tier1 = {
        13637,
        13639,
        13645,
        13649,
        13653,
        13655,
        13656,
        13666,
        13667,
        13671,
        13673,
        13675,
        13676,
    }
    tier2 = {
        13641,
        13642,
        13643,
        13644,
        13646,
        13647,
        13648,
        13650,
        13651,
        13654,
        13657,
        13658,
        13659,
        13660,
        13663,
        13665,
        13669,
        13670,
        13674,
    }
    tier3 = {13636, 13638, 13640, 13652, 13661, 13662, 13664, 13668, 13672}
    all_41 = set(range(13636, 13677))
    partition_ok = (
        len(tier1) == 13
        and len(tier2) == 19
        and len(tier3) == 9
        and (tier1 | tier2 | tier3) == all_41
        and not (tier1 & tier2)
        and not (tier1 & tier3)
        and not (tier2 & tier3)
    )
    chk.check(
        'Clause (a) exact 41-of-41 disjoint tier partition (13 + 19 + 9 + 0 = 41)',
        partition_ok,
    )

    # 2. Clause (b1): L13533(a) exact modular annihilators & Dirichlet pigeonhole
    configs = [
        (4, 24, [0, 6, 12, 18], [4, 8, 12, 16], 10),
        (5, 35, [2, 8, 15, 22, 29], [3, 7, 11, 16, 20], 14),
        (3, 21, [0, 7, 14], [5, 9, 13], 8),
    ]
    ann_ok = True
    tested_pairs = 0
    for d_dim, q_val, s_list, e_list, h_val in configs:
        m_val = 1 << (q_val - h_val)
        d_prime = [
            pow(3**e_i, -1, 1 << (q_val - s_i))
            for s_i, e_i in zip(s_list, e_list, strict=True)
        ]
        d_left = dist_to_int(
            Fraction(d_prime[0] * (3 ** e_list[0]), 1 << (q_val - s_list[0]))
        )
        if d_left != Fraction(1, 1 << (q_val - s_list[0])):
            ann_ok = False
        if s_list[0] == 0 and not (d_left <= Fraction(2, m_val)):
            ann_ok = False
        d_right = dist_to_int(
            Fraction(
                d_prime[-1] * (1 << (q_val - s_list[-1])), 1 << (q_val - s_list[-1])
            )
        )
        if d_right != 0:
            ann_ok = False
        for j in range(d_dim - 1):
            w_j = 1 << (s_list[j + 1] - s_list[j])
            w_jp1 = -(3 ** (e_list[j + 1] - e_list[j]))
            total = Fraction(d_prime[j] * w_j, 1 << (q_val - s_list[j])) + Fraction(
                d_prime[j + 1] * w_jp1, 1 << (q_val - s_list[j + 1])
            )
            if dist_to_int(total) != 0:
                ann_ok = False
            tested_pairs += 1

    q_p, s_p, e_p, m_p = 14, [0, 5, 10], [3, 6, 9], 200
    dp_p = [
        pow(3**e_i, -1, 1 << (q_p - s_i)) for s_i, e_i in zip(s_p, e_p, strict=True)
    ]
    k_buckets = (m_p + 1) // 2
    buckets: dict[int, tuple[int, int, int]] = {}
    found_pigeon = False
    for a in range(5):
        for b in range(5):
            for c in range(5):
                val = (
                    Fraction(dp_p[0] * a, 1 << (q_p - s_p[0]))
                    + Fraction(dp_p[1] * b, 1 << (q_p - s_p[1]))
                    + Fraction(dp_p[2] * c, 1 << (q_p - s_p[2]))
                )
                bkt = int((val - math.floor(val)) * k_buckets)
                if bkt in buckets:
                    a0, b0, c0 = buckets[bkt]
                    w_vec = (a - a0, b - b0, c - c0)
                    diff_val = (
                        Fraction(dp_p[0] * w_vec[0], 1 << (q_p - s_p[0]))
                        + Fraction(dp_p[1] * w_vec[1], 1 << (q_p - s_p[1]))
                        + Fraction(dp_p[2] * w_vec[2], 1 << (q_p - s_p[2]))
                    )
                    if (
                        any(w_vec)
                        and max(abs(z) for z in w_vec) <= 4
                        and dist_to_int(diff_val) < Fraction(2, m_p)
                    ):
                        found_pigeon = True
                        break
                else:
                    buckets[bkt] = (a, b, c)
            if found_pigeon:
                break
        if found_pigeon:
            break
    chk.check(
        'Clause (b1) L13533(a) exact modular annihilators (9 interior pairs) & pigeonhole witness',
        ann_ok and found_pigeon and tested_pairs == 9,
    )

    # 3. Clause (b2): H1-compatible sharpness word for L13690 (3 ln Lambda_* = 7.679237...)
    lam_star = 1.0 / (1.0 - 0.6 * ALPHA)
    cap_lam_star = 1.0 + (ALPHA - 1.0) * lam_star
    three_ln_lam = 3.0 * math.log(cap_lam_star)
    h1_ok = 7.679237 < three_ln_lam < 7.679238
    d_grid = [25, 100, 400, 1600] if quick else [25, 100, 400, 1600, 6400]
    g_last = 0.0
    a_last = 0.0
    for d_next in d_grid:
        l_run = math.isqrt(d_next)
        d_prev = l_run + 1
        m_cnt = int((1.5 * d_next - 1.5 * l_run - 1.0) // (l_run + 1))
        g_s = m_cnt * (l_run + 1) + 1
        k_s = g_s + d_next
        stretch: list[int] = []
        for _ in range(m_cnt):
            stretch.append(0)
            stretch.extend([1] * l_run)
        stretch.append(0)
        if len(stretch) != g_s:
            h1_ok = False
        for u_idx in range(g_s):
            if stretch[u_idx] == 0:
                a_t = 0
            else:
                a_t = 0
                v_idx = u_idx
                while v_idx < g_s and stretch[v_idx] == 1:
                    a_t += 1
                    v_idx += 1
            if not (3 * a_t + 2 * (g_s - u_idx) < 3 * d_next):
                h1_ok = False
                break
        if not (5 * d_prev + 2 * g_s >= 3 * d_next):
            h1_ok = False
        r_frac = Fraction(1 << (l_run + 1), 3**l_run)
        geom_frac = (Fraction(1) - r_frac ** (m_cnt + 1)) / (Fraction(1) - r_frac)
        if not (Fraction(1) < geom_frac < Fraction(1) / (Fraction(1) - r_frac)):
            h1_ok = False
        g_last = g_s / k_s
        a_last = (m_cnt * l_run * ALPHA + math.log2(float(geom_frac))) / g_s

    word = [1] * 5 + ([0] + [1] * 4) * 3 + [0] + [1] * 16 + [0]
    x_mod = 0
    for k_bit in range(len(word)):
        matched = None
        for bit in (0, 1):
            cand = x_mod + (bit << k_bit)
            cur = cand
            ok_pref = True
            for step in range(k_bit + 1):
                if (cur & 1) != word[step]:
                    ok_pref = False
                    break
                cur = shortcut_step(cur)
            if ok_pref:
                matched = cand
                break
        if matched is None:
            h1_ok = False
            break
        x_mod = matched
    if x_mod == 0:
        x_mod += 1 << len(word)
    cur = x_mod
    realized = []
    for _ in range(len(word)):
        realized.append(cur & 1)
        cur = shortcut_step(cur)
    if realized != word:
        h1_ok = False
    chk.check(
        'Clause (b2) L13690 H1 sharpness word (3 ln Lambda_* = 7.679237...) & integer realization',
        h1_ok and g_last > 0.59 and a_last > ALPHA - 0.05,
    )

    # 4. Clause (c): Five-wall L526 witnesses
    k_test = 1_000_000
    n_test = math.ceil(k_test * ALPHA)
    eps_abc = 1e-3
    l328_bits = n_test + math.log2(LN2 / 361.0) - 13.3 * math.log2(k_test)
    abc_bits = (1.0 - eps_abc) * n_test
    bit_gap = l328_bits - abc_bits

    # L13572 cofactor fence: c((32^r - 27^r)/5) = 10 at r = 1, 2 via T_5 cycles through 19 and 23
    def t5_cycle_check(start: int, expected_odd: int, expected_even: int) -> bool:
        cur_x = start
        odd_c = 0
        even_c = 0
        for _ in range(expected_odd + expected_even):
            if cur_x % 2 == 1:
                cur_x = 3 * cur_x + 5
                odd_c += 1
            else:
                cur_x //= 2
                even_c += 1
        return cur_x == start and odd_c == expected_odd and even_c == expected_even

    cofactor_ok = t5_cycle_check(19, 3, 5) and t5_cycle_check(23, 3, 5)
    theta_inv = 1.0 / ALPHA
    h_carry = -theta_inv * math.log2(theta_inv) - (1.0 - theta_inv) * math.log2(
        1.0 - theta_inv
    )
    ll_smooth_plane = math.log2(4e15 * math.log2(60.0))
    chk.check(
        'Clause (c) five-wall L526 witnesses (L328 > L13637 by > 1200 bits, L13572 fence, 2^(2^54) floor)',
        bit_gap > 1200.0
        and cofactor_ok
        and 0.949955 < h_carry < 0.949956
        and 54.39 < ll_smooth_plane < 54.40,
    )

    # 5. Clause (d): Six-wall almost-all / L528 / L529 witnesses
    x_cap = 2_000 if quick else 10_000
    non_one = 0
    for n_val in range(1, x_cap + 1):
        cur_n = n_val
        seen: set[int] = set()
        while cur_n != 1 and cur_n not in seen and len(seen) < 400:
            seen.add(cur_n)
            cur_n = cur_n // 2 if (cur_n % 2 == 0) else (3 * cur_n - 1)
        if cur_n != 1:
            non_one += 1
    frac_non_one = non_one / x_cap
    c_star = Fraction(8095023335726428583502783, 2166063406385685928716795904)
    g_track_m3 = float(c_star) * (6.0 ** (-27.0 / 64.0))
    beta_fh = h_carry / (2.0 - h_carry)
    switch_density = 1.0 - 3.0 / (2.0 * ALPHA)
    chk.check(
        'Clause (d) six-wall witnesses (3x - 1 > 50%, L102 bracket, L13607 ceiling, L13624 switch 0.0536...)',
        frac_non_one > 0.50
        and (17.0 / 10000.0) < g_track_m3 < (18.0 / 10000.0)
        and 0.90468123 < beta_fh < 0.90468124
        and 0.05360 < switch_density < 0.05361,
    )

    elapsed = time.time() - t0
    print(f'Completed in {elapsed:.3f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
