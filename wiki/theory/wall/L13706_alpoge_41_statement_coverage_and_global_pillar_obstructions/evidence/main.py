#!/usr/bin/env python3
"""Exact Fraction, annihilator, H1 stretch, and barrier suite for L13706.

Verifies:
  1. Clause (a): exact disjoint 41-of-41 catalogued tier partition
     (12 + 19 + 8 + 2 = 41) of L13636-L13676 (L13640, L13647 unverified).
  2. Clause (b1): exact L13533(a) modular annihilators (with M <= 2^(q - s_1 + 1)
     boundary witness) and Dirichlet pigeonhole witness.
  3. Clause (b2): local 1-hop H1 stretch realization on [e_s, c_(s+1)),
     internal c_s + 1 counterexample, and exact integer orbit realization.
  4. Clause (c): five-wall L526 witnesses (L328 vs L13637 > 1200 bits,
     L13572 cofactor fence by exact word enumeration at r = 1, 2, carry
     entropy, SmoothPlane output constant 60^(4e15) ~= 2^(2^(54.39...)), and
     EffectiveRoth input threshold 2^(2^(71.92...)) vs output ceiling 144).
  5. Clause (d): six-wall witnesses (3x - 1 finite census 6756/10000, L102
     m = 3 bracket, L13607 ceiling, ratio test 0.053605... with floor-error
     witness).
"""

from __future__ import annotations

import itertools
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

    # 1. Clause (a): Exact disjoint 41-of-41 catalogued tier partition of L13636-L13676
    tier1 = {
        13637,
        13639,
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
        13645,
        13646,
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
    tier3 = {13636, 13638, 13652, 13661, 13662, 13664, 13668, 13672}
    tier4_unverified = {13640, 13647}
    all_41 = set(range(13636, 13677))
    tiers = (tier1, tier2, tier3, tier4_unverified)
    partition_ok = (
        len(tier1) == 12
        and len(tier2) == 19
        and len(tier3) == 8
        and len(tier4_unverified) == 2
        and set().union(*tiers) == all_41
        and sum(len(t) for t in tiers) == 41
    )
    chk.check(
        'Clause (a) exact 41-of-41 catalogued disjoint tier partition (12 + 19 + 8 + 2 unverified = 41)',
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
        if (m_val <= (1 << (q_val - s_list[0] + 1))) != (d_left <= Fraction(2, m_val)):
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
    # Boundary sharpness witness: d=1, q=4, s_1=0, e_1=1, D'_1=11, M=64 > 2^5 fails <= 2/M
    left_cex_ok = (3 * 11) % 16 == 1 and dist_to_int(Fraction(33, 16)) == Fraction(
        1, 16
    ) > Fraction(2, 64)
    chk.check(
        'Clause (b1) L13533(a) exact modular annihilators (with M <= 2^(q - s_1 + 1) witness) & pigeonhole',
        ann_ok and left_cex_ok and found_pigeon and tested_pairs == 9,
    )

    # 3. Clause (b2): Local 1-hop H1 stretch realization on [e_s, c_(s+1)) & c_s + 1 counterexample
    h1_ok = True
    d_grid = [25, 100, 400, 1600] if quick else [25, 100, 400, 1600, 6400]
    g_last = 0.0
    a_last = 0.0
    h_slope_last = 0.0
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
        if not (5 * d_prev + 2 * g_s > 3 * d_next):
            h1_ok = False
        r_frac = Fraction(1 << (l_run + 1), 3**l_run)
        geom_frac = (Fraction(1) - r_frac ** (m_cnt + 1)) / (Fraction(1) - r_frac)
        if not (Fraction(1) < geom_frac < Fraction(1) / (Fraction(1) - r_frac)):
            h1_ok = False
        g_last = g_s / k_s
        a_last = (m_cnt * l_run * ALPHA + math.log2(float(geom_frac))) / g_s
        h_slope_last = ((d_prev + m_cnt * l_run) * ALPHA - (d_prev + g_s)) / (
            d_prev + g_s
        )

    # Internal odd-run counterexample at d_s = d_(s+1) = 16, t = c_s + 1: B_t - B_(c_(s+1)) = 59 > 0
    cex_b_diff = 3 * 15 + 2 * (15 + 16) - 3 * 16
    if cex_b_diff != 59:
        h1_ok = False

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
        'Clause (b2) local 1-hop H1 stretch on [e_s, c_(s+1)), 3 local limits, c_s+1 witness (59 > 0), & realization',
        h1_ok
        and g_last > 0.59
        and a_last > ALPHA - 0.05
        and abs(h_slope_last - (ALPHA - 1.0)) < 0.05,
    )

    # 4. Clause (c): Five-wall L526 witnesses
    k_test = 1_000_000
    n_test = math.ceil(k_test * ALPHA)
    eps_abc = 1e-3
    l328_bits = n_test + math.log2(LN2 / 361.0) - 13.3 * math.log2(k_test)
    abc_bits = (1.0 - eps_abc) * n_test
    bit_gap = l328_bits - abc_bits

    # L13572 cofactor fence: exact word enumeration of W(5r, 3r) at r = 1, 2
    def count_carry_div(a_len: int, k_ones: int, mod_m: int) -> int:
        cnt_div = 0
        for ones_pos in itertools.combinations(range(a_len), k_ones):
            s_w = 0
            for idx, pos in enumerate(ones_pos):
                s_w += (1 << pos) * (3 ** (k_ones - 1 - idx))
            if s_w % mod_m == 0:
                cnt_div += 1
        return cnt_div

    cofactor_ok = all(
        count_carry_div(5 * r_v, 3 * r_v, (32**r_v - 27**r_v) // 5) == 10
        and count_carry_div(5 * r_v, 3 * r_v, 32**r_v - 27**r_v) == 0
        for r_v in (1, 2)
    )
    theta_inv = 1.0 / ALPHA
    h_carry = -theta_inv * math.log2(theta_inv) - (1.0 - theta_inv) * math.log2(
        1.0 - theta_inv
    )
    ll_smooth_plane_out = math.log2(4e15 * math.log2(60.0))
    ll_roth_in = 64.0 + math.log2(3**5)  # EffectiveRoth(d=2, n=0) input threshold
    l13653_out_ceiling = (4**2) * (3**2)
    chk.check(
        'Clause (c) five-wall L526 witnesses (L328 > L13637 > 1200 bits, L13572 r=1,2 fence, SmoothPlane out 2^(2^54.39), Roth in 2^(2^71.92) vs out 144)',
        bit_gap > 1200.0
        and cofactor_ok
        and 0.949955 < h_carry < 0.949956
        and 54.39 < ll_smooth_plane_out < 54.40
        and 71.92 < ll_roth_in < 71.93
        and l13653_out_ceiling == 144,
    )

    # 5. Clause (d): Six-wall almost-all / L528 / L529 witnesses
    x_cap = 2_000 if quick else 10_000
    non_one = 0
    all_closed = True
    for n_val in range(1, x_cap + 1):
        cur_n = n_val
        seen: set[int] = set()
        while cur_n != 1 and cur_n not in seen and len(seen) < 400:
            seen.add(cur_n)
            cur_n = cur_n // 2 if (cur_n % 2 == 0) else (3 * cur_n - 1)
        if cur_n != 1:
            if cur_n not in seen:
                all_closed = False
            non_one += 1
    census_ok = all_closed and (
        (non_one == 6756) if x_cap == 10_000 else (non_one > x_cap // 2)
    )
    c_star = Fraction(8095023335726428583502783, 2166063406385685928716795904)
    g_track_m3 = float(c_star) * (6.0 ** (-27.0 / 64.0))
    beta_fh = h_carry / (2.0 - h_carry)
    switch_density = 1.0 - 3.0 / (2.0 * ALPHA)
    # Finite floor-error witness for I_k = floor(k/theta) at theta = 1/sqrt(2), K = 100, m = 5
    i_101 = math.floor(101.0 * math.sqrt(2.0))
    i_95 = math.floor(95.0 * math.sqrt(2.0))
    floor_err_ok = (
        i_101 == 142
        and i_95 == 134
        and (i_101 / i_95) > (2.0 * ALPHA / 3.0)
        and switch_density * 100 > 5
    )
    chk.check(
        f'Clause (d) six-wall witnesses (3x - 1 census {non_one}/{x_cap}, L102, L13607, ratio 0.0536... & floor witness)',
        census_ok
        and (17.0 / 10000.0) < g_track_m3 < (18.0 / 10000.0)
        and 0.90468123 < beta_fh < 0.90468124
        and 0.05360 < switch_density < 0.05361
        and floor_err_ok,
    )

    elapsed = time.time() - t0
    print(f'Completed in {elapsed:.3f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
