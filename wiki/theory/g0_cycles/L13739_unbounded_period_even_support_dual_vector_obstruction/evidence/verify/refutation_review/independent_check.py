#!/usr/bin/env python3
"""Independent first-principles exact-arithmetic verification for L13739.

Uses ONLY Python standard library exact integer and Fraction arithmetic
(zero imports from the subject's code, zero flint/float arithmetic).
"""

from __future__ import annotations

import math
import random
import time
from fractions import Fraction


def assert_true(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f'FAILED: {msg}')


def v2_int(n: int) -> int:
    """Exact 2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2(0) is undefined')
    n = abs(n)
    return (n & -n).bit_length() - 1


def atanh_inv_bracket(m: int, terms: int, scale: int) -> tuple[int, int]:
    """Rigorous integer bracket [lo, hi] for scale * (2 * atanh(1/m)), m >= 3.

    2 * atanh(1/m) = sum_{k >= 0} 2 / ((2k + 1) * m^(2k + 1)).
    Tail after `terms` terms is strictly positive and strictly bounded by:
      2 * m^2 / ((2*terms + 1) * (m^2 - 1) * m^(2*terms + 1)).
    """
    assert_true(m >= 3 and terms >= 1, 'valid atanh parameters')
    lo = 0
    hi = 0
    m2 = m * m
    pow_m = m  # m^(2k + 1)
    for k in range(terms):
        denom = (2 * k + 1) * pow_m
        num = 2 * scale
        q, r = divmod(num, denom)
        lo += q
        hi += q + (1 if r else 0)
        pow_m *= m2
    # Add rigorous upper bound for the strictly positive tail
    tail_num = 2 * m2 * scale
    tail_den = (2 * terms + 1) * (m2 - 1) * pow_m
    tail_hi = (tail_num + tail_den - 1) // tail_den
    hi += tail_hi
    return lo, hi


def certified_log2_3_bracket() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return rigorous exact Fraction intervals for ln(2) and log_2(3)."""
    scale = 10**160
    # ln(2) = 2 atanh(1/3), ln(3) = ln(2) + 2 atanh(1/5)
    l2_lo, l2_hi = atanh_inv_bracket(3, terms=200, scale=scale)
    l32_lo, l32_hi = atanh_inv_bracket(5, terms=140, scale=scale)
    l3_lo = l2_lo + l32_lo
    l3_hi = l2_hi + l32_hi

    ln2_lo = Fraction(l2_lo, scale)
    ln2_hi = Fraction(l2_hi, scale)
    theta_lo = Fraction(l3_lo, l2_hi)
    theta_hi = Fraction(l3_hi, l2_lo)
    assert_true(theta_lo < theta_hi, 'theta bracket non-empty')
    assert_true(theta_hi - theta_lo < Fraction(1, 10**120), 'theta precision > 120 digits')
    return ln2_lo, ln2_hi, theta_lo, theta_hi


def cf_expansion_rational(x: Fraction, max_terms: int) -> list[int]:
    """Exact Euclidean continued-fraction expansion of a rational number."""
    out: list[int] = []
    num, den = x.numerator, x.denominator
    for _ in range(max_terms):
        if den == 0:
            break
        q, r = divmod(num, den)
        out.append(q)
        num, den = den, r
    return out


def certified_cf(theta_lo: Fraction, theta_hi: Fraction, count: int) -> list[int]:
    """Certify the first `count` partial quotients of theta from exact endpoints."""
    cf_lo = cf_expansion_rational(theta_lo, count + 2)
    cf_hi = cf_expansion_rational(theta_hi, count + 2)
    assert_true(len(cf_lo) >= count and len(cf_hi) >= count, 'enough CF terms')
    for i in range(count):
        if cf_lo[i] != cf_hi[i]:
            raise RuntimeError(
                f'CF enclosure failed to certify a_{i}: {cf_lo[i]} vs {cf_hi[i]}'
            )
    return cf_lo[:count]


def rho_exact(bits: str) -> int:
    """Direct definition rho(w) = sum_{w_j = 1} 3^(K - 1 - o_j) 2^j."""
    k_tot = bits.count('1')
    total = 0
    o_j = 0
    for j, ch in enumerate(bits):
        if ch == '1':
            total += (3 ** (k_tot - 1 - o_j)) * (1 << j)
            o_j += 1
    return total


def shortcut_step(x: Fraction, sign: int = 1) -> tuple[Fraction, str]:
    """One step of T(x) = x/2 (even num) or (3x + sign)/2 (odd num)."""
    assert_true(x.denominator % 2 == 1, 'odd denominator required')
    if x.numerator % 2 == 0:
        return x / 2, '0'
    return (3 * x + sign) / 2, '1'


def check_a1(ln2_lo: Fraction, ln2_hi: Fraction, theta_lo: Fraction, theta_hi: Fraction) -> None:
    """Verify Clause (a1) analytic constants and directly test Step 2 and Step 4.4."""
    # 1. Exact union-bound arithmetic
    assert_true(8 * (9**20) == 97261323672455430408 < 10**20, '8 * 9^20 < 10^20')
    union_sum = sum(Fraction(2 ** (r - 1), math.factorial(r)) for r in range(1, 7))
    assert_true(union_sum == Fraction(143, 45), 'union sum = 143/45')
    assert_true(2 * union_sum == Fraction(286, 45) < 8, '2 * union sum < 8')

    # 2. Free-bit density limits in (1/10, 9/10)
    p1_lim = Fraction(6, 7)
    p2_lo = (16 / theta_hi - 6) / 7
    p2_hi = (16 / theta_lo - 6) / 7
    assert_true(Fraction(1, 10) < p1_lim < Fraction(9, 10), 'p1 in (1/10, 9/10)')
    assert_true(Fraction(1, 10) < p2_lo and p2_hi < Fraction(9, 10), 'p2 in (1/10, 9/10)')

    # 3. Height rate (3/8)*theta - 1/2 > 9/100
    h_rate_lo = Fraction(3, 8) * theta_lo - Fraction(1, 2)
    assert_true(h_rate_lo > Fraction(9, 100), 'height rate > 9/100')

    # 4. M(16000) = ceil(160 log_2(32000)) = 2395 <= ceil(16000/6) = 2667
    # Exact power check: 2^2394 < 32000^160 < 2^2395
    rhs = 32000**160
    assert_true((1 << 2394) < rhs < (1 << 2395), 'M(16000) == 2395 exactly')
    assert_true(2395 <= (16000 + 5) // 6 == 2667, 'M(16000) <= ceil(16000/6)')
    # Monotonicity of n/6 - 160 log_2(2n) for n >= 16000: derivative 1/6 - 160/(n ln 2) > 0
    assert_true(Fraction(160, 16000) / ln2_lo < Fraction(1, 6), 'strictly increasing gap')
    # Also check where 2^M < 2^(0.09 n): at n = 30000, M(30000) < 0.09 * 30000 = 2700
    assert_true(60000**160 < (1 << 2700), '2^M < 2^(0.09 n) holds by n = 30000')

    # 5. Check k >= 400 g implies x_min > 128 via 3*(2^(1/400) - 1) < 1/128
    # Equivalently 2^(1/400) < 385/384 <=> 2 * 384^400 < 385^400
    assert_true(2 * (384**400) < 385**400, 'eta <= 1/400 implies (3(2^eta - 1))^-1 > 128')

    # 6. Direct exact test of binomial-mode floor Pr(Y = k) >= 1/(N+1)
    for n_val, k_val in ((10, 3), (25, 21), (40, 23)):
        p = Fraction(k_val, n_val)
        probs = [
            math.comb(n_val, j) * (p**j) * ((1 - p) ** (n_val - j))
            for j in range(n_val + 1)
        ]
        assert_true(sum(probs) == 1, 'binomial sums to 1')
        assert_true(all(probs[k_val] > probs[j] for j in range(n_val + 1) if j != k_val), 'unique mode at k')
        assert_true(probs[k_val] >= Fraction(1, n_val + 1), 'mode >= 1/(N+1)')

    # 7. Adversarial direct test of Step 2 (varying K' and Delta' inside I)
    rng = random.Random(20261209)
    n_test = 18
    m_test = 6  # test M = 6 on supports with gap >= 6
    z_set = {i for i in range(n_test) if i % 8 == 0}
    res_set = {1, 2}
    free_set = [i for i in range(n_test) if i not in z_set and i not in res_set]

    for trial in range(40):
        # Pick S with 1 <= |S| <= 3 such that j = S[0] has forward interval I = [j, j+M-1] disjoint from S\{j}
        j = rng.randrange(n_test)
        interval_i = {(j + t) % n_test for t in range(m_test)}
        outside_i = [t for t in range(n_test) if t not in interval_i]
        r_size = rng.choice([1, 2, 3, 4])
        others = rng.sample(outside_i, r_size - 1)
        supp = [j] + others
        signs = [rng.choice([-1, 1]) for _ in supp]
        sigma = rng.choice([0, 1])

        # Fix outside free bits randomly
        fixed_bits = [0] * n_test
        fixed_bits[1], fixed_bits[2] = (0, 1) if sigma == 0 else (1, 0)
        free_in_i = [idx for idx in free_set if idx in interval_i]
        free_out_i = [idx for idx in free_set if idx not in interval_i]
        for idx in free_out_i:
            fixed_bits[idx] = rng.choice([0, 1])

        # Compute U and V from outside_i only (independently of free_in_i)
        u_rat = Fraction(signs[0], 1)
        v_rat = Fraction(0, 1)
        for pos, sgn in zip(others, signs[1:]):
            d_i = (j - pos) % n_test
            assert_true(1 <= d_i <= n_test - m_test, 'arc disjoint from I')
            a_i = 0
            r_i = 0
            for step in range(d_i):
                bit = fixed_bits[(pos + step) % n_test]
                a_i += bit
                r_i = (3 if bit else 1) * r_i + (bit << step)
            u_rat += Fraction(sgn * (1 << d_i), 3**a_i)
            v_rat -= Fraction(sgn * r_i, 3**a_i)
        assert_true(u_rat.numerator % 2 == 1 and u_rat.denominator % 2 == 1, 'U is a 2-adic unit')

        # Enumerate ALL 2^(|free_in_i|) assignments inside I cap F (total weight K' varies!)
        hits = 0
        seen_weights: set[int] = set()
        for mask in range(1 << len(free_in_i)):
            w_bits = fixed_bits[:]
            for bit_k, idx in enumerate(free_in_i):
                w_bits[idx] = (mask >> bit_k) & 1
            w_str = ''.join(str(b) for b in w_bits)
            k_prime = sum(w_bits)
            seen_weights.add(k_prime)
            delta_prime = (1 << n_test) - (3**k_prime)
            assert_true(delta_prime != 0 and delta_prime % 2 != 0, 'Delta_prime nonzero odd')
            lin = Fraction(0, 1)
            for pos, sgn in zip(supp, signs):
                rot = w_str[pos:] + w_str[:pos]
                lin += sgn * Fraction(rho_exact(rot), delta_prime)
            # Check U*x_j + V == lin identically!
            xj = Fraction(rho_exact(w_str[j:] + w_str[:j]), delta_prime)
            assert_true(u_rat * xj + v_rat == lin, 'exact U*x_j + V identity')
            if lin == 0 or v2_int(lin.numerator) >= m_test:
                hits += 1
        assert_true(len(seen_weights) >= 2, 'K_prime actually varied across assignments')
        assert_true(hits <= 1, f'at most 1 forbidden assignment (got {hits})')

    # 8. Adversarial direct test of Step 4.4 (adjacent-swap gcd(d0, d1) == 1)
    for _ in range(25):
        n_s = rng.randint(12, 30)
        k_s = rng.randint(3, n_s - 4)
        rem = [i for i in range(3, n_s)]
        ones_rem = set(rng.sample(rem, k_s - 1))
        w0 = ''.join('1' if (i == 2 or i in ones_rem) else '0' for i in range(n_s))
        w1 = ''.join('1' if (i == 1 or i in ones_rem) else '0' for i in range(n_s))
        d_s = abs((1 << n_s) - (3**k_s))
        r0 = rho_exact(w0)
        r1 = rho_exact(w1)
        assert_true(r0 - r1 == 2 * (3 ** (k_s - 1)), 'adjacent-swap rho difference')
        d0 = math.gcd(d_s, r0)
        d1 = math.gcd(d_s, r1)
        assert_true(math.gcd(d0, d1) == 1, 'gcd(d0, d1) == 1')
        q0, q1 = d_s // d0, d_s // d1
        assert_true(q0 * q1 >= d_s and max(q0, q1) ** 2 >= d_s, 'max(q0, q1) >= sqrt(D)')

    print('[PASS] Clause (a1): all constants, Step 2 varying-K\' lemma (40 trials), and Step 4.4 verified')


def signed_subset_sums_with_vecs(
    vals: list[int], indices: list[int], count: int
) -> list[tuple[int, tuple[tuple[int, int], ...]]]:
    """Generate all (sum, signed-index-tuple) of `count` elements from `vals`."""
    if count == 0:
        return [(0, ())]
    res: list[tuple[int, tuple[tuple[int, int], ...]]] = []
    n = len(vals)

    def rec(start: int, left: int, acc: int, chosen: list[tuple[int, int]]) -> None:
        if left == 0:
            res.append((acc, tuple(chosen)))
            return
        for idx in range(start, n - left + 1):
            v = vals[idx]
            orig_i = indices[idx]
            chosen.append((orig_i, 1))
            rec(idx + 1, left - 1, acc + v, chosen)
            chosen[-1] = (orig_i, -1)
            rec(idx + 1, left - 1, acc - v, chosen)
            chosen.pop()

    rec(0, count, 0, [])
    return res


def mitm_disjoint_pair(
    left_vals: list[int],
    left_idx: list[int],
    a: int,
    right_vals: list[int],
    right_idx: list[int],
    b: int,
    m_cut: int,
    prime_mod: int,
) -> tuple[int, int, int, tuple[tuple[int, int], ...] | None]:
    """Exact MITM over disjoint index subsets choosing `a` from left and `b` from right.

    Counts ALL 2^(a+b) sign vectors (including both +c and -c).
    Uses a small 2-adic modulus `2^m_cut` for max-v2 AND an independent prime
    modulus `prime_mod` to cross-check zero sums.
    """
    left_size = math.comb(len(left_vals), a) << a
    right_size = math.comb(len(right_vals), b) << b
    total_vectors = left_size * right_size

    if left_size <= right_size:
        small_vals, small_idx, s_cnt = left_vals, left_idx, a
        big_vals, big_idx, b_cnt = right_vals, right_idx, b
    else:
        small_vals, small_idx, s_cnt = right_vals, right_idx, b
        big_vals, big_idx, b_cnt = left_vals, left_idx, a

    small_items = signed_subset_sums_with_vecs(small_vals, small_idx, s_cnt)
    assert_true(len(small_items) == min(left_size, right_size), 'exact small count')

    mask = (1 << m_cut) - 1
    buckets_2: dict[int, list[tuple[int, tuple[tuple[int, int], ...]]]] = {}
    buckets_p: dict[int, list[int]] = {}
    for sv, svec in small_items:
        buckets_2.setdefault((-sv) & mask, []).append((sv, svec))
        buckets_p.setdefault((-sv) % prime_mod, []).append(sv)

    zeros_2 = 0
    zeros_p = 0
    best_v2 = 0
    best_vec: tuple[tuple[int, int], ...] | None = None

    n_big = len(big_vals)
    chosen_big: list[tuple[int, int]] = []

    def scan_big(start: int, left: int, acc: int) -> None:
        nonlocal zeros_2, zeros_p, best_v2, best_vec
        if left == 0:
            hit2 = buckets_2.get(acc & mask)
            if hit2 is not None:
                for sv, svec in hit2:
                    tot = acc + sv
                    if tot == 0:
                        zeros_2 += 1
                    else:
                        vb = v2_int(tot)
                        if vb > best_v2:
                            best_v2 = vb
                            best_vec = tuple(sorted(svec + tuple(chosen_big)))
            hitp = buckets_p.get(acc % prime_mod)
            if hitp is not None:
                for sv in hitp:
                    if acc + sv == 0:
                        zeros_p += 1
            return
        for idx in range(start, n_big - left + 1):
            v = big_vals[idx]
            orig_i = big_idx[idx]
            chosen_big.append((orig_i, 1))
            scan_big(idx + 1, left - 1, acc + v)
            chosen_big[-1] = (orig_i, -1)
            scan_big(idx + 1, left - 1, acc - v)
            chosen_big.pop()

    scan_big(0, b_cnt, 0)
    assert_true(zeros_2 == zeros_p, '2-adic and mod-prime zero counts agree')
    return total_vectors, zeros_2, best_v2, best_vec


def check_a2(theta_lo: Fraction, theta_hi: Fraction) -> None:
    """Structurally independent check of Clause (a2): (65, 41) 4-run (V2) witness."""
    word = '1' * 6 + '0' + '1' * 9 + '0' + '1' * 13 + '0' + '1' * 13 + '0' * 21
    n = len(word)
    k_wt = word.count('1')
    assert_true((n, k_wt) == (65, 41), '(n, K) == (65, 41)')

    # Primitivity via both string-doubling and divisor checks
    assert_true((word + word).find(word, 1) == n, 'word is primitive')
    for d in (1, 5, 13):
        assert_true(word != word[:d] * (n // d), f'not periodic with period {d}')

    d_val = (1 << n) - (3**k_wt)
    assert_true(d_val == 420491770248316829, 'exact D value')

    # Certified eta = 65 - 41*theta < 0.15091
    eta_hi = 65 - 41 * theta_lo
    eta_lo = 65 - 41 * theta_hi
    assert_true(0 < eta_lo and eta_hi < Fraction(15091, 100000), '0 < eta < 0.15091')

    # Independent state generation: compute x_0 once, then iterate T step-by-step
    rho0 = rho_exact(word)
    g0 = math.gcd(d_val, rho0)
    assert_true(g0 == 1, 'gcd(D, rho(w)) == 1 so q(w) == D')
    q_val = d_val // g0

    x_cur = Fraction(rho0, d_val)
    states: list[Fraction] = []
    traced_bits: list[str] = []
    for _ in range(n):
        states.append(x_cur)
        x_cur, bit = shortcut_step(x_cur, sign=1)
        traced_bits.append(bit)
    assert_true(x_cur == states[0], 'T^65(x_0) == x_0')
    assert_true(''.join(traced_bits) == word, 'traced parity word matches w')
    assert_true(len(set(states)) == n, 'all 65 states distinct')
    assert_true(all(st.denominator == q_val for st in states), 'every state has denom q = D')

    # Check (V2) directly at EVERY SINGLE ONE of the 65 cycle states (not only run heads!)
    x_all = [st.numerator for st in states]
    for s, st in enumerate(states):
        y = st + 1  # (X_s + q) / q
        v2_y = v2_int(y.numerator)
        assert_true(y >= (1 << v2_y), f'(V2) failed at position {s}')

    x_odd = [x_all[s] for s in range(n) if word[s] == '1']
    assert_true(len(x_odd) == 41, '41 odd states')
    assert_true(all(x % 2 == 1 for x in x_odd), 'all X_odd entries are odd')

    h_state = max(states)
    h_odd_state = max(states[s] for s in range(n) if word[s] == '1')
    assert_true(
        h_state == Fraction(83557442191951727649882112, 420491770248316829),
        'exact H(w)',
    )
    assert_true(h_state > 198_000_000, 'H(w) > 198,000,000')
    assert_true(
        h_odd_state == Fraction(55704961321137228350482465, 420491770248316829),
        'exact H_odd(w)',
    )
    assert_true(h_odd_state > 132_000_000, 'H_odd(w) > 132,000,000')

    # r = 2: direct exhaustive
    zeros_2 = 0
    max_v2_2 = 0
    wit_2 = None
    for i in range(41):
        for j in range(i + 1, 41):
            for sgn in (1, -1):
                tot = x_odd[i] + sgn * x_odd[j]
                if tot == 0:
                    zeros_2 += 1
                else:
                    vb = v2_int(tot)
                    if vb > max_v2_2:
                        max_v2_2 = vb
                        wit_2 = ((i, 1), (j, sgn), tot)
    assert_true(zeros_2 == 0 and max_v2_2 == 24, f'r=2: zeros={zeros_2}, max_v2={max_v2_2}')

    # r = 4: direct exhaustive brute force over all C(41, 4) * 8 = 810,960 signed sums
    zeros_4 = 0
    max_v2_4 = 0
    wit_4 = None
    count_4 = 0
    for i0 in range(38):
        v0 = x_odd[i0]
        for i1 in range(i0 + 1, 39):
            v1 = x_odd[i1]
            p1, m1 = v0 + v1, v0 - v1
            for i2 in range(i1 + 1, 40):
                v2 = x_odd[i2]
                t_list = (p1 + v2, p1 - v2, m1 + v2, m1 - v2)
                for i3 in range(i2 + 1, 41):
                    v3 = x_odd[i3]
                    for base in t_list:
                        for tot in (base + v3, base - v3):
                            count_4 += 1
                            if tot == 0:
                                zeros_4 += 1
                            else:
                                vb = v2_int(tot)
                                if vb > max_v2_4:
                                    max_v2_4 = vb
                                    wit_4 = ((i0, i1, i2, i3), tot)
    assert_true(count_4 == math.comb(41, 4) * 8, 'exact r=4 coverage count')
    assert_true(zeros_4 == 0 and max_v2_4 == 26, f'r=4: zeros={zeros_4}, max_v2={max_v2_4}')

    # r = 6: structurally different fixed-index-partition recursive MITM (m_cut = 16, plus prime mod check)
    # Partition indices {0..40} into fixed disjoint halves L = {0..20} (21) and R = {21..40} (20).
    # For (6, 0) split L into L1={0..10}, L2={11..20}; for (0, 6) split R into R1={21..30}, R2={31..40}.
    left_half, left_idx = x_odd[:21], list(range(21))
    right_half, right_idx = x_odd[21:], list(range(21, 41))
    m_cut = 16
    prime_mod = 1_000_000_007

    total_6 = 0
    zeros_6 = 0
    max_v2_6 = 0
    wit_6: tuple[tuple[int, int], ...] | None = None

    # Cross splits a in {1, 2, 3, 4, 5}, b = 6 - a
    for a in range(1, 6):
        b = 6 - a
        cnt, zc, mv, bv = mitm_disjoint_pair(
            left_half, left_idx, a, right_half, right_idx, b, m_cut, prime_mod
        )
        total_6 += cnt
        zeros_6 += zc
        if mv > max_v2_6:
            max_v2_6 = mv
            wit_6 = bv

    # Pure-left (6, 0): split L into L1 (11) and L2 (10)
    l1, l1_i = left_half[:11], left_idx[:11]
    l2, l2_i = left_half[11:], left_idx[11:]
    for a in range(0, 7):
        b = 6 - a
        cnt, zc, mv, bv = mitm_disjoint_pair(l1, l1_i, a, l2, l2_i, b, m_cut, prime_mod)
        total_6 += cnt
        zeros_6 += zc
        if mv > max_v2_6:
            max_v2_6 = mv
            wit_6 = bv

    # Pure-right (0, 6): split R into R1 (10) and R2 (10)
    r1, r1_i = right_half[:10], right_idx[:10]
    r2, r2_i = right_half[10:], right_idx[10:]
    for a in range(0, 7):
        b = 6 - a
        cnt, zc, mv, bv = mitm_disjoint_pair(r1, r1_i, a, r2, r2_i, b, m_cut, prime_mod)
        total_6 += cnt
        zeros_6 += zc
        if mv > max_v2_6:
            max_v2_6 = mv
            wit_6 = bv

    expected_all_signed_6 = math.comb(41, 6) * (1 << 6)
    assert_true(total_6 == expected_all_signed_6, f'r=6 full coverage: {total_6} vs {expected_all_signed_6}')
    assert_true(zeros_6 == 0 and max_v2_6 == 29, f'r=6: zeros={zeros_6}, max_v2={max_v2_6}')
    assert_true(wit_6 is not None and len(wit_6) == 6, 'explicit r=6 witness found')
    assert_true(len({i for i, _ in wit_6}) == 6, 'distinct indices in r=6 witness')
    wit_6_sum = sum(sgn * x_odd[i] for i, sgn in wit_6)
    assert_true(wit_6_sum != 0 and v2_int(wit_6_sum) == 29, 'direct recomputation of r=6 witness == 29')

    # Exact threshold inequalities
    assert_true((1 << 24) < 2 * h_odd_state < 2 * h_state, '2^24 < 2 H_odd < 2 H')
    assert_true((1 << 26) < 4 * h_odd_state < 4 * h_state, '2^26 < 4 H_odd < 4 H')
    assert_true((1 << 29) < 6 * h_odd_state < 6 * h_state, '2^29 < 6 H_odd < 6 H')

    print(
        f'[PASS] Clause (a2): (65,41) witness verified via T-iteration & fixed-half MITM '
        f'(max v2 = 24, 26, 29; r=6 vectors covered = {total_6}; '
        f'wit2={wit_2[:2]}, wit4={wit_4[0]}, wit6={wit_6})'
    )


def verify_wrap_parity_word(word: str, test_range_mult: int = 2) -> dict[str, object]:
    """Independently test all Clause (b1) identities for a binary word starting with '1'."""
    assert_true(word[0] == '1', 'word must begin with 1')
    n = len(word)
    e_pos = [i for i, ch in enumerate(word) if ch == '1']
    k_wt = len(e_pos)
    delta = (1 << n) - (3**k_wt)
    assert_true(delta != 0 and delta % 2 != 0, 'odd nonzero Delta')
    d_val = abs(delta)
    rho_val = rho_exact(word)
    q_val = d_val // math.gcd(d_val, rho_val)
    inv3 = pow(3, -1, d_val)
    v_vec = [((1 << e) * pow(inv3, i, d_val)) % d_val for i, e in enumerate(e_pos)]

    half = (d_val - 1) // 2
    in_slab_1_to_d_minus_1 = 0
    in_slab_nonzero_1_to_d_minus_1 = 0

    for t in range(-test_range_mult * d_val, test_range_mult * d_val + 1):
        u_vals = [(t * vi) % d_val for vi in v_vec]
        s_vals = [u if u <= half else u - d_val for u in u_vals]
        assert_true(all(-half <= s <= half for s in s_vals), 'centered residue range')
        ds_val = sum(s_vals)
        w_val = sum(1 for u in u_vals if u > half)
        b_val = sum(u % 2 for u in u_vals)

        rhs_mod_d = (t * pow(inv3, k_wt - 1, d_val) * rho_val) % d_val
        assert_true(ds_val % d_val == rhs_mod_d, f'mod D congruence failed at t={t}')
        assert_true((ds_val - (w_val + b_val)) % 2 == 0, f'mod 2 congruence failed at t={t}')

        if abs(ds_val) < d_val:  # |S(t)| < 1
            assert_true((ds_val != 0) == (t % q_val != 0), f'slab equiv failed at t={t}')
            if 1 <= t <= d_val - 1:
                in_slab_1_to_d_minus_1 += 1
                if ds_val != 0:
                    in_slab_nonzero_1_to_d_minus_1 += 1

    return {
        'D': d_val,
        'rho': rho_val,
        'q': q_val,
        'v': v_vec,
        'in_slab': in_slab_1_to_d_minus_1,
        'in_slab_nonzero': in_slab_nonzero_1_to_d_minus_1,
    }


def check_b1() -> None:
    """Verify Clause (b1) on 23/5, 3x-1 cycle through 17, D=1 edge cases, and nontrivial q|D."""
    # 1. Witness 23/5 under 3x + 1
    x = Fraction(23, 5)
    bits_23: list[str] = []
    states_23: list[Fraction] = []
    while x not in states_23:
        states_23.append(x)
        x, b = shortcut_step(x, sign=1)
        bits_23.append(b)
    assert_true(x == Fraction(23, 5), '23/5 is periodic')
    w23 = ''.join(bits_23)
    assert_true(w23 == '11010', '23/5 word is 11010')
    assert_true((w23 + w23).find(w23, 1) == len(w23), '11010 is primitive')
    # Verify (V2) at every point of 23/5
    for st in states_23:
        y = st + 1
        assert_true(y >= (1 << v2_int(y.numerator)), f'23/5 (V2) at {st}')
    info23 = verify_wrap_parity_word(w23, test_range_mult=3)
    assert_true(info23['D'] == 5 and info23['q'] == 5 and info23['rho'] == 23, '23/5 invariants')
    # Check t = 1 explicitly
    v23 = info23['v']
    assert_true(isinstance(v23, list), 'v23 is list')
    u1 = [vi % 5 for vi in v23]
    s1 = [u if u <= 2 else u - 5 for u in u1]
    assert_true(s1 == [1, -1, 2], f's(1) == (1, -1, 2), got {s1}')
    assert_true(sum(s1) == 2, 'D*S(1) == 2')
    w1 = sum(1 for u in u1 if u > 2)
    b1 = sum(u % 2 for u in u1)
    assert_true(w1 + b1 == 2, 'W(1) + B(1) == 2')

    # 2. Witness 17 under 3x - 1
    x = Fraction(17, 1)
    bits_17: list[str] = []
    states_17: list[Fraction] = []
    while x not in states_17:
        states_17.append(x)
        x, b = shortcut_step(x, sign=-1)
        bits_17.append(b)
    assert_true(x == Fraction(17, 1), '17 is periodic under 3x - 1')
    w17 = ''.join(bits_17)
    assert_true(w17 == '11110111000', f'17 word is 11110111000, got {w17}')
    info17 = verify_wrap_parity_word(w17, test_range_mult=2)
    assert_true(
        info17['D'] == 139
        and info17['rho'] == 17 * 139
        and info17['q'] == 1
        and info17['in_slab'] == 74
        and info17['in_slab_nonzero'] == 0,
        f'17 witness mismatch: {info17}',
    )

    # 3. Edge cases: D = 1 words and nontrivial composite D with 1 < q < D
    for edge_w in ('1', '10', '110', '101'):
        info_e = verify_wrap_parity_word(edge_w, test_range_mult=5)
        assert_true(info_e['D'] == 1 and info_e['q'] == 1, f'D=1 edge case {edge_w}')

    # Composite D with 1 < q < D: find words where gcd(D, rho) > 1 and q > 1
    found_nontrivial = 0
    for n_c, k_c in ((8, 5), (9, 5), (10, 6), (11, 6), (12, 7)):
        d_c = abs((1 << n_c) - (3**k_c))
        # test a few words starting with '1'
        for trial in range(1, 1 << (n_c - 1)):
            if bin(trial).count('1') != k_c - 1:
                continue
            w_c = '1' + format(trial, f'0{n_c - 1}b')
            g_c = math.gcd(d_c, rho_exact(w_c))
            if 1 < g_c < d_c:
                verify_wrap_parity_word(w_c, test_range_mult=1)
                found_nontrivial += 1
                break
    assert_true(found_nontrivial >= 2, 'tested nontrivial 1 < q < D words')

    print(
        f'[PASS] Clause (b1): 23/5 (s=(1,-1,2), sum=2), 17 (74/138 in slab, all 0), '
        f'D=1 edge cases, and {found_nontrivial} nontrivial 1<q<D words verified'
    )


def check_b2(theta_lo: Fraction, theta_hi: Fraction) -> None:
    """Verify Clause (b2) via pure-integer CF certification and direct Claim exhaustion."""
    a_cf = certified_cf(theta_lo, theta_hi, count=26)

    # Sanity-check convergents directly with exact integer powers 2^p vs 3^q up to r = 10
    p_conv: list[int] = []
    q_conv: list[int] = []
    p_m2, p_m1 = 0, 1
    q_m2, q_m1 = 1, 0
    for r, ai in enumerate(a_cf):
        pr = ai * p_m1 + p_m2
        qr = ai * q_m1 + q_m2
        p_conv.append(pr)
        q_conv.append(qr)
        if r <= 10:
            if r % 2 == 0:
                assert_true((1 << pr) < (3**qr), f'even convergent r={r} < theta')
            else:
                assert_true((1 << pr) > (3**qr), f'odd convergent r={r} > theta')
        p_m2, p_m1 = p_m1, pr
        q_m2, q_m1 = q_m1, qr

    # Build complete catalog of upper convergents and upper semiconvergents through m = 11
    upper_catalog: dict[tuple[int, int], str] = {(p_conv[1], q_conv[1]): 'conv(1)'}
    assert_true(a_cf[1] == 1, 'a_1 == 1 so no semiconvergents precede conv(1) = (2, 1)')
    for m in range(1, 12):
        for t in range(1, a_cf[2 * m + 1] + 1):
            pp = p_conv[2 * m - 1] + t * p_conv[2 * m]
            qq = q_conv[2 * m - 1] + t * q_conv[2 * m]
            lbl = f'conv({2 * m + 1})' if t == a_cf[2 * m + 1] else f'semi({2 * m - 1}+{t})'
            upper_catalog[(pp, qq)] = lbl

    targets = [
        ((27, 17), 'semi(3+1)'),
        ((46, 29), 'semi(3+2)'),
        ((65, 41), 'conv(5)'),
        ((19457, 12276), 'semi(7+18)'),
        ((114208327604, 72057431991), 'semi(21+1)'),
    ]
    for (pp, qq), lbl in targets:
        assert_true(upper_catalog.get((pp, qq)) == lbl, f'target {(pp, qq)} label mismatch')
        assert_true(math.gcd(pp, qq) == 1, f'gcd{(pp, qq)} == 1')
        assert_true(pp - qq * theta_hi > 0, f'{(pp, qq)} strictly above theta')
        assert_true(pp - qq * theta_lo < 1, f'{(pp, qq)} has eta < 1')

    # Structurally different check of multi-cut impossibility:
    # Directly verify the one-sided best-approximation Claim for ALL 1 <= K' < 12276,
    # proving impossibility for ALL h >= 2 on EVERY upper (semi)convergent up to (19457, 12276)!
    # Also verify the sharp boundary: for 1 <= K <= 200, (ceil(K*theta), K) is a record minimum
    # of n - K*theta IF AND ONLY IF it lies in upper_catalog, and every non-member splits into h >= 2!
    def ceil_k_theta(k_val: int) -> int:
        # Exact ceil(k * theta) using certified rational bracket (and check endpoints agree!)
        lo_prod = k_val * theta_lo
        hi_prod = k_val * theta_hi
        lo_c = (lo_prod.numerator + lo_prod.denominator - 1) // lo_prod.denominator
        hi_c = (hi_prod.numerator + hi_prod.denominator - 1) // hi_prod.denominator
        assert_true(lo_c == hi_c, f'ambiguous ceil at K={k_val}')
        assert_true(lo_prod < lo_c and hi_prod < lo_c, f'strict inequality n > K*theta at K={k_val}')
        return lo_c

    best_delta_hi = Fraction(2, 1)  # upper bound on running record minimum
    best_delta_lo = Fraction(2, 1)
    records_found: list[tuple[int, int]] = []
    non_records_split_ok = 0

    # Keep list of all previous positive-conductor pairs for 1 <= K <= 200 to test boundary splits
    small_min_n: dict[int, int] = {0: 1}
    for k_cur in range(1, 12277):
        n_cur = ceil_k_theta(k_cur)
        delta_lo = n_cur - k_cur * theta_hi
        delta_hi = n_cur - k_cur * theta_lo
        if k_cur <= 200:
            small_min_n[k_cur] = n_cur

        is_upper_best = (n_cur, k_cur) in upper_catalog
        if is_upper_best:
            # Must strictly beat ALL previous 1 <= K' < k_cur!
            assert_true(delta_hi < best_delta_lo, f'upper (semi)convergent {(n_cur, k_cur)} must beat prior records')
            best_delta_lo, best_delta_hi = delta_lo, delta_hi
            records_found.append((n_cur, k_cur))
        else:
            # Must be strictly WORSE than current record!
            assert_true(delta_lo > best_delta_hi, f'non-record {(n_cur, k_cur)} beat record!')
            # Boundary-sensitivity check (contract.md): for 1 <= K <= 200, exhibit an explicit h=2 positive split!
            if k_cur <= 200:
                found_split = False
                for k1 in range(1, k_cur):
                    k2 = k_cur - k1
                    if small_min_n[k1] + small_min_n[k2] <= n_cur:
                        found_split = True
                        break
                assert_true(found_split, f'non-semiconvergent {(n_cur, k_cur)} failed to split!')
                non_records_split_ok += 1

    assert_true((19457, 12276) in records_found, 'semi(7+18) certified as record min up to K=12276')
    print(
        f'[PASS] Clause (b2): pure-integer CF a[0..25]={a_cf[:12]}... certified; '
        f'all 5 target cells matched; direct record-min exhaustion up to K=12276 found '
        f'{len(records_found)} upper (semi)convergents and split all {non_records_split_ok} '
        f'non-members in K<=200'
    )


def main() -> int:
    t0 = time.time()
    ln2_lo, ln2_hi, theta_lo, theta_hi = certified_log2_3_bracket()
    check_a1(ln2_lo, ln2_hi, theta_lo, theta_hi)
    check_a2(theta_lo, theta_hi)
    check_b1()
    check_b2(theta_lo, theta_hi)
    print(f'ALL INDEPENDENT CHECKS PASSED in {time.time() - t0:.2f}s')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
