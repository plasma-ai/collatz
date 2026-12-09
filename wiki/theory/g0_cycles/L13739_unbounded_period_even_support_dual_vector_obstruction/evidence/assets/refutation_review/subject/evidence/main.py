#!/usr/bin/env python3
"""Exact integer and flint.arb verification suite for L13739.

Verifies:
  1. Clause (a1) analytic constants (9^20 * 8 < 10^20, union coefficient
     143/45 < 4, free-bit densities in (1/10, 9/10), height exponent > 9/100,
     and M <= ceil(n/6) at n = 16000).
  2. Clause (a2) explicit (65, 41) 4-run primitive (V2) witness: q = D, exact
     H and H_odd, exhaustive r = 2, 4, 6 search confirming zero vanishing sums
     and exact max v_2 = (24, 26, 29) strictly below log_2(r H_odd).
  3. Clause (b1) wrap-parity identities on 23/5 ((1, -1, 2), sum 2) and on the
     3x - 1 cycle through 17 (74/138 nonzero multipliers in slab, all 0).
  4. Clause (b2) certified flint.arb continued-fraction verification of the five
     upper convergent/semiconvergent cells up to (114208327604, 72057431991),
     plus direct brute-force multi-cut impossibility checks on small cells.
"""

from __future__ import annotations

import math
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser


def rho_word(word: str) -> int:
    """Compute cycle numerator rho(w) = sum_{w_j = 1} 3^(K - 1 - o_j) 2^j."""
    k_tot = word.count('1')
    acc = 0
    ones_seen = 0
    for idx, ch in enumerate(word):
        if ch == '1':
            acc += (3 ** (k_tot - 1 - ones_seen)) << idx
            ones_seen += 1
    return acc


def v2_int(val: int) -> int:
    """Return 2-adic valuation of nonzero integer val."""
    return (abs(val) & -abs(val)).bit_length() - 1


def smod(val: int, mod: int) -> int:
    """Return unique centered residue of val mod odd mod in [-(mod-1)/2, (mod-1)/2]."""
    rem = val % mod
    return rem if 2 * rem <= mod else rem - mod


def trace_cycle_bits(start_num: int, denom: int, sign: int = 1) -> str:
    """Trace shortcut parity bits of a rational cycle starting at start_num / denom."""
    cur = start_num
    bits: list[str] = []
    seen: dict[int, int] = {}
    step = 0
    while cur not in seen:
        seen[cur] = step
        if cur % 2 == 0:
            bits.append('0')
            cur //= 2
        else:
            bits.append('1')
            cur = (3 * cur + sign * denom) // 2
        step += 1
    return ''.join(bits[seen[cur] :])


def exact_mitm_r4(xs: list[int], m_cut: int = 20) -> tuple[int, int]:
    """Exhaustive MITM over all r = 4 supports: return (zero_count, max_nonzero_v2)."""
    mask = (1 << m_cut) - 1
    k = len(xs)
    right_buckets: dict[int, list[tuple[int, int]]] = {}
    for i2 in range(2, k - 1):
        x2 = xs[i2]
        for i3 in range(i2 + 1, k):
            x3 = xs[i3]
            for val in (x2 + x3, x2 - x3, -x2 + x3, -x2 - x3):
                right_buckets.setdefault((-val) & mask, []).append((val, i2))
    zeros = 0
    best = 0
    for i0 in range(k - 3):
        x0 = xs[i0]
        for i1 in range(i0 + 1, k - 2):
            x1 = xs[i1]
            for lv in (x0 + x1, x0 - x1):
                for rv, i2 in right_buckets.get(lv & mask, ()):
                    if i1 < i2:
                        tot = lv + rv
                        if tot == 0:
                            zeros += 1
                        else:
                            vb = v2_int(tot)
                            if vb > best:
                                best = vb
    return zeros, best


def exact_mitm_r6(xs: list[int], m_cut: int = 24) -> tuple[int, int]:
    """Exhaustive MITM over all r = 6 supports: return (zero_count, max_nonzero_v2)."""
    mask = (1 << m_cut) - 1
    k = len(xs)
    right_buckets: dict[int, list[tuple[int, int]]] = {}
    for i3 in range(3, k - 2):
        x3 = xs[i3]
        for i4 in range(i3 + 1, k - 1):
            x4 = xs[i4]
            a1, a2 = x3 + x4, x3 - x4
            for i5 in range(i4 + 1, k):
                x5 = xs[i5]
                for val in (
                    a1 + x5,
                    a1 - x5,
                    a2 + x5,
                    a2 - x5,
                    -a1 + x5,
                    -a1 - x5,
                    -a2 + x5,
                    -a2 - x5,
                ):
                    right_buckets.setdefault((-val) & mask, []).append((val, i3))
    zeros = 0
    best = 0
    for i0 in range(k - 5):
        x0 = xs[i0]
        for i1 in range(i0 + 1, k - 4):
            x1 = xs[i1]
            b1, b2 = x0 + x1, x0 - x1
            for i2 in range(i1 + 1, k - 3):
                x2 = xs[i2]
                for lv in (b1 + x2, b1 - x2, b2 + x2, b2 - x2):
                    for rv, i3 in right_buckets.get(lv & mask, ()):
                        if i2 < i3:
                            tot = lv + rv
                            if tot == 0:
                                zeros += 1
                            else:
                                vb = v2_int(tot)
                                if vb > best:
                                    best = vb
    return zeros, best


def check_clause_a1_constants(chk: Checker) -> None:
    """Verify explicit analytic constants of Clause (a1) via exact arithmetic and flint.arb."""
    ctx.dps = 120
    ln2 = arb(2).log()
    theta = arb(3).log() / ln2

    pow_ok = 8 * (9**20) < 10**20
    union_coeff = sum(Fraction(1 << (r - 1), math.factorial(r)) for r in range(1, 7))
    p1_lim = Fraction(6, 7)
    p2_lim = (arb(16) / theta - arb(6)) / arb(7)
    h_exp = (arb(3) / arb(8)) * theta - arb(1) / arb(2)

    n0 = 16000
    m0 = int((arb(160) * (arb(2 * n0).log() / ln2)).ceil().unique_fmpz())
    gap0 = (n0 + 5) // 6

    chk.check(
        'Clause (a1) exact union-bound constants: 8*9^20 < 10^20 and sum 2^(r-1)/r! = 143/45 < 4',
        pow_ok and union_coeff == Fraction(143, 45) < 4,
    )
    chk.check(
        'Clause (a1) densities in (1/10, 9/10), height rate > 9/100, and M(16000) <= ceil(16000/6)',
        Fraction(1, 10) < p1_lim < Fraction(9, 10)
        and bool(arb(1) / arb(10) < p2_lim)
        and bool(p2_lim < arb(9) / arb(10))
        and bool(h_exp > arb(9) / arb(100))
        and m0 <= gap0
        and (7 * m0) // 8 - 4 >= m0 // 2,
    )


def check_clause_a2_witness(chk: Checker, quick: bool) -> None:
    """Verify the explicit (65, 41) 4-run primitive (V2) witness exhaustively for r = 2, 4, 6."""
    ks = (6, 9, 13, 13)
    ls = (1, 1, 1, 21)
    word = ''.join('1' * k + '0' * lv for k, lv in zip(ks, ls))
    n = len(word)
    k_wt = word.count('1')
    d_val = (1 << n) - (3**k_wt)

    is_prim = all(word[s:] + word[:s] != word for s in range(1, n))
    rhos_all = [rho_word(word[s:] + word[:s]) for s in range(n)]
    g_d = math.gcd(d_val, rhos_all[0])
    q_val = d_val // g_d
    x_all = [r // g_d for r in rhos_all]
    x_odd = [x_all[s] for s in range(n) if word[s] == '1']

    # Verify (V2) at every odd-run head
    v2_ok = True
    for s in range(n):
        if word[s] == '1' and word[(s - 1) % n] == '0':
            run_len = 0
            while word[(s + run_len) % n] == '1':
                run_len += 1
            if x_all[s] + q_val < (1 << run_len) * q_val:
                v2_ok = False

    h_num = max(x_all)
    h_odd_num = max(x_odd)

    ctx.dps = 120
    theta = arb(3).log() / arb(2).log()
    eta_65 = arb(65) - arb(41) * theta

    chk.check(
        f'(65, 41) 4-run witness: primitive, (V2), q = D = {d_val}, exact H > 198e6 and H_odd > 132e6',
        (n, k_wt) == (65, 41)
        and is_prim
        and v2_ok
        and d_val == 420491770248316829
        and q_val == d_val
        and bool(eta_65 < arb('0.15091'))
        and h_num == 83557442191951727649882112
        and h_num > 198_000_000 * q_val
        and h_odd_num == 55704961321137228350482465
        and h_odd_num > 132_000_000 * q_val
        and all(val % 2 == 1 for val in x_odd),
    )

    # r = 2 direct exhaustive check
    zeros_2 = 0
    max_v2_2 = 0
    for i in range(k_wt):
        for j in range(i + 1, k_wt):
            for sgn in (1, -1):
                tot = x_odd[i] + sgn * x_odd[j]
                if tot == 0:
                    zeros_2 += 1
                else:
                    vb = v2_int(tot)
                    if vb > max_v2_2:
                        max_v2_2 = vb

    # r = 4 and r = 6 exact MITM exhaustive checks
    zeros_4, max_v2_4 = exact_mitm_r4(x_odd, m_cut=20)
    zeros_6, max_v2_6 = exact_mitm_r6(x_odd, m_cut=24)

    # In full mode, cross-check r = 4 by brute force over all C(41, 4) * 8 signed sums
    brute_r4_ok = True
    if not quick:
        brute_best = 0
        brute_zeros = 0
        for i0 in range(k_wt - 3):
            x0 = x_odd[i0]
            for i1 in range(i0 + 1, k_wt - 2):
                x1 = x_odd[i1]
                for i2 in range(i1 + 1, k_wt - 1):
                    x2 = x_odd[i2]
                    for i3 in range(i2 + 1, k_wt):
                        x3 = x_odd[i3]
                        for s1 in (1, -1):
                            t1 = x0 + s1 * x1
                            for s2 in (1, -1):
                                t2 = t1 + s2 * x2
                                for s3 in (1, -1):
                                    tot = t2 + s3 * x3
                                    if tot == 0:
                                        brute_zeros += 1
                                    else:
                                        vb = v2_int(tot)
                                        if vb > brute_best:
                                            brute_best = vb
        brute_r4_ok = brute_zeros == 0 and brute_best == max_v2_4

    thresh_ok = (
        ((1 << 24) * q_val < 2 * h_odd_num < 2 * h_num)
        and ((1 << 26) * q_val < 4 * h_odd_num < 4 * h_num)
        and ((1 << 29) * q_val < 6 * h_odd_num < 6 * h_num)
    )
    chk.check(
        f'(65, 41) exhaustive r = 2, 4, 6: zero vanishing sums, max v_2 = ({max_v2_2}, {max_v2_4}, {max_v2_6}), all 2^v_2 < r H_odd < r H',
        zeros_2 == 0
        and zeros_4 == 0
        and zeros_6 == 0
        and (max_v2_2, max_v2_4, max_v2_6) == (24, 26, 29)
        and brute_r4_ok
        and thresh_ok,
    )


def check_clause_b1_wrap_parity(chk: Checker) -> None:
    """Verify wrap-parity congruence, parity identity, and 23/5 + (3x - 1) 17 witnesses."""
    # 1. 23/5 (3x + 1, word 11010, D = q = 5)
    w23 = trace_cycle_bits(23, 5, sign=1)
    e23 = [i for i, ch in enumerate(w23) if ch == '1']
    d23 = (1 << len(w23)) - (3 ** len(e23))
    rho23 = rho_word(w23)
    q23 = d23 // math.gcd(d23, rho23)
    inv3_23 = pow(3, -1, d23)
    v23 = [((1 << e) * pow(inv3_23, i, d23)) % d23 for i, e in enumerate(e23)]

    all_23_ok = True
    for t in range(d23):
        u_vals = [(t * vi) % d23 for vi in v23]
        s_vals = [smod(t * vi, d23) for vi in v23]
        n_t = sum(s_vals)
        w_t = sum(1 for u in u_vals if 2 * u > d23)
        b_t = sum(u & 1 for u in u_vals)
        if (n_t - t * pow(inv3_23, len(e23) - 1, d23) * rho23) % d23 != 0:
            all_23_ok = False
        if (n_t - (w_t + b_t)) % 2 != 0:
            all_23_ok = False
        if abs(n_t) < d23 and ((n_t != 0) != (t % q23 != 0)):
            all_23_ok = False
    s23_t1 = [smod(vi, d23) for vi in v23]
    u23_t1 = [vi % d23 for vi in v23]
    wb23_t1 = sum(1 for u in u23_t1 if 2 * u > d23) + sum(u & 1 for u in u23_t1)

    chk.check(
        'Clause (b1) 23/5 witness: word 11010, D = q = 5, t = 1 centered residues (1, -1, 2), sum 2 (even)',
        w23 == '11010'
        and d23 == 5
        and q23 == 5
        and all_23_ok
        and s23_t1 == [1, -1, 2]
        and sum(s23_t1) == 2
        and wb23_t1 == 2,
    )

    # 2. 3x - 1 cycle through 17 (word 11110111000, D = 139, q = 1)
    w17 = trace_cycle_bits(17, 1, sign=-1)
    e17 = [i for i, ch in enumerate(w17) if ch == '1']
    d17 = abs((1 << len(w17)) - (3 ** len(e17)))
    rho17 = rho_word(w17)
    q17 = d17 // math.gcd(d17, rho17)
    inv3_17 = pow(3, -1, d17)
    v17 = [((1 << e) * pow(inv3_17, i, d17)) % d17 for i, e in enumerate(e17)]

    all_17_ok = True
    in_slab = 0
    slab_nonzero = 0
    for t in range(1, d17):
        u_vals = [(t * vi) % d17 for vi in v17]
        s_vals = [smod(t * vi, d17) for vi in v17]
        n_t = sum(s_vals)
        w_t = sum(1 for u in u_vals if 2 * u > d17)
        b_t = sum(u & 1 for u in u_vals)
        if (n_t - t * pow(inv3_17, len(e17) - 1, d17) * rho17) % d17 != 0:
            all_17_ok = False
        if (n_t - (w_t + b_t)) % 2 != 0:
            all_17_ok = False
        if abs(n_t) < d17:
            in_slab += 1
            if n_t != 0:
                slab_nonzero += 1

    chk.check(
        f'Clause (b1) 3x - 1 cycle through 17: D = {d17}, q = {q17}, {in_slab}/138 in slab, all 0',
        w17 == '11110111000'
        and d17 == 139
        and rho17 == 17 * 139
        and q17 == 1
        and all_17_ok
        and in_slab == 74
        and slab_nonzero == 0,
    )


def check_clause_b2_multicut(chk: Checker) -> None:
    """Certify upper convergents/semiconvergents via flint.arb and test direct multi-cut impossibility."""
    ctx.dps = 120
    theta = arb(3).log() / arb(2).log()

    a_cf: list[int] = []
    cur = theta
    for _ in range(26):
        ai = int(cur.floor().unique_fmpz())
        a_cf.append(ai)
        cur = arb(1) / (cur - ai)

    p_cf = [0, 1]
    q_cf = [1, 0]
    for ai in a_cf:
        p_cf.append(ai * p_cf[-1] + p_cf[-2])
        q_cf.append(ai * q_cf[-1] + q_cf[-2])
    p_conv = p_cf[2:]
    q_conv = q_cf[2:]

    upper_map: dict[tuple[int, int], str] = {(p_conv[1], q_conv[1]): 'conv(1)'}
    for m in range(1, 12):
        for t in range(1, a_cf[2 * m + 1] + 1):
            pp = p_conv[2 * m - 1] + t * p_conv[2 * m]
            qq = q_conv[2 * m - 1] + t * q_conv[2 * m]
            lbl = (
                f'conv({2 * m + 1})'
                if t == a_cf[2 * m + 1]
                else f'semi({2 * m - 1}+{t})'
            )
            upper_map[(pp, qq)] = lbl

    targets = [
        ((27, 17), 'semi(3+1)'),
        ((46, 29), 'semi(3+2)'),
        ((65, 41), 'conv(5)'),
        ((19457, 12276), 'semi(7+18)'),
        ((114208327604, 72057431991), 'semi(21+1)'),
    ]
    cf_ok = True
    for (pp, qq), expected_lbl in targets:
        if upper_map.get((pp, qq)) != expected_lbl:
            cf_ok = False
        if math.gcd(pp, qq) != 1:
            cf_ok = False
        eta_pq = arb(pp) - arb(qq) * theta
        if not (bool(eta_pq > 0) and bool(eta_pq < 1)):
            cf_ok = False

    # Direct DP check on (27, 17), (46, 29), (65, 41): min total length of h >= 2 positive-conductor blocks
    # For any K' >= 0, min n' with 2^{n'} > 3^{K'} is 1 (if K' = 0) or floor(K' log_2 3) + 1.
    def min_pos_len(k_val: int) -> int:
        if k_val == 0:
            return 1
        pow3 = 3**k_val
        return pow3.bit_length()

    dp_ok = True
    for nn, kk in ((27, 17), (46, 29), (65, 41)):
        # Check every split into h >= 2 blocks via knapsack for min sum of min_pos_len(k_j)
        min_single = [min_pos_len(j) for j in range(kk + 1)]
        # dp[j] = minimum length achievable by >= 2 positive-conductor blocks summing to weight j
        dp_ge2 = [10**9] * (kk + 1)
        for j1 in range(kk):
            for j2 in range(kk + 1 - j1):
                if j1 + j2 <= kk:
                    cand = min_single[j1] + min_single[j2]
                    if cand < dp_ge2[j1 + j2]:
                        dp_ge2[j1 + j2] = cand
        # Propagate >= 3 blocks
        changed = True
        while changed:
            changed = False
            for j in range(kk + 1):
                if dp_ge2[j] >= 10**9:
                    continue
                for j_add in range(kk + 1 - j):
                    cand = dp_ge2[j] + min_single[j_add]
                    if cand < dp_ge2[j + j_add]:
                        dp_ge2[j + j_add] = cand
                        changed = True
        if dp_ge2[kk] <= nn:
            dp_ok = False

    # Direct h = 2 exhaustive check on semi(7+18) = (19457, 12276)
    n_s7, k_s7 = 19457, 12276
    s7_h2_ok = all(
        min_pos_len(j) + min_pos_len(k_s7 - j) > n_s7 for j in range(k_s7 + 1)
    )

    chk.check(
        'Clause (b2) five upper convergents/semiconvergents certified and direct multi-cut impossibility verified',
        cf_ok and dp_ok and s7_h2_ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13739 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13739: unbounded-period dual-vector obstruction, wrap-parity slab, and best-approximation multi-cut obstruction.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13739 checks [{"quick" if quick else "full"}]')

    check_clause_a1_constants(chk)
    check_clause_a2_witness(chk, quick=quick)
    check_clause_b1_wrap_parity(chk)
    check_clause_b2_multicut(chk)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
