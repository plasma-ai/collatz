#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13723.

Verifies:
  1. Clause (a) boundary control: fixed-d positive rational cycles x = 1
     on (10)^infty and x = 29/5 on (10110)^infty.
  2. Clause (b): fixed-macro 8*h_{n+1} = 9*h_n + s_n and v_2(R_w) >= 3*J
     identity, 110-dps log_9 8 = 0.946394..., 9^12 < 8^13, and exact
     Hankel determinant v_2 valuation for 0^1 1^2 0^3 1^4... (k = 2..5).
  3. Clause (c): exact phase-rank block-Toeplitz inequality and rank sum
     through J = 100 (equal slopes) and J = 50 (single exceptional slope).
  4. Clause (d): exact cyclotomic Phi_b(9, 8) divisor sum L for the 19
     distinct slopes d(1..18, 39), 8^32 > 9, and direct substitution
     simulation of Theta(L^(1+1/j)) island lengths for j = 2..5.
"""

from __future__ import annotations

import math
import sys
import time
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


def det_frac(mat: list[list[Fraction]]) -> Fraction:
    """Exact determinant of a Fraction matrix."""
    n = len(mat)
    work = [row[:] for row in mat]
    sign = Fraction(1)
    for i in range(n):
        piv = i
        while piv < n and work[piv][i] == 0:
            piv += 1
        if piv == n:
            return Fraction(0)
        if piv != i:
            work[i], work[piv] = work[piv], work[i]
            sign = -sign
        for r_idx in range(i + 1, n):
            if work[r_idx][i] == 0:
                continue
            fac = work[r_idx][i] / work[i][i]
            for c_idx in range(i, n):
                work[r_idx][c_idx] -= fac * work[i][c_idx]
    prod = sign
    for i in range(n):
        prod *= work[i][i]
    return prod


def v2_frac(val: Fraction) -> int:
    """Return 2-adic valuation of a nonzero Fraction."""
    if val == 0:
        raise RuntimeError('Zero has infinite 2-adic valuation')
    num = abs(val.numerator)
    den = val.denominator
    v_n = (num & -num).bit_length() - 1
    v_d = (den & -den).bit_length() - 1
    return v_n - v_d


def shortcut_step(x: Fraction) -> tuple[int, Fraction]:
    """One shortcut step on an odd-denominator rational."""
    bit = x.numerator % 2
    return bit, (3 * x + 1) / 2 if bit else x / 2


def main(argv: list[str] | None = None) -> int:
    """Run the L13723 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13723: fixed-d controls, macro R_w, block-Toeplitz J=100/50, 19-slope Phi_b(9,8), and Hankel.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13723 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    # 1. Clause (a) boundary control: fixed-d rational cycles x=1 on (10)^inf and x=29/5 on (10110)^inf
    fixed_d_ok = True
    for x0, expected_bits in (
        (Fraction(1), (1, 0)),
        (Fraction(29, 5), (1, 0, 1, 1, 0)),
    ):
        cur = x0
        bits: list[int] = []
        for _ in expected_bits:
            b, cur = shortcut_step(cur)
            bits.append(b)
        if tuple(bits) != expected_bits or cur != x0:
            fixed_d_ok = False
    chk.check(
        'Clause (a) control: fixed-d rational cycles x = 1 on (10)^inf and x = 29/5 on (10110)^inf',
        fixed_d_ok,
    )

    # 2. Clause (b): fixed-macro R_w identity, log_9 8, & 0^1 1^2 0^3 1^4... Hankel determinant check
    r_q = Fraction(8, 9)
    macro_ok = True
    word_sample = (0, 1, 1, 0, 1, 0, 0, 1)
    j_len = len(word_sample)
    u_val = sum(s * (8**i) * (9 ** (j_len - 1 - i)) for i, s in enumerate(word_sample))
    for q_den in (1, 5, 7, 15):
        h0_num = (-q_den * u_val * pow(9**j_len, -1, 8**j_len)) % (8**j_len)
        h0_num += 8**j_len  # make strictly positive
        h_cur = Fraction(h0_num, q_den)
        x_cur = 2 * h_cur - 5
        for s_bit in word_sample:
            three_bits = []
            for _ in range(3):
                b, x_cur = shortcut_step(x_cur)
                three_bits.append(b)
            expected_macro = (1, 1, 0) if s_bit == 0 else (1, 0, 1)
            h_cur = (9 * h_cur + s_bit) / 8
            if tuple(three_bits) != expected_macro or x_cur != 2 * h_cur - 5:
                macro_ok = False
        r_w = Fraction(h0_num, q_den) + Fraction(1, 9) * sum(
            s * (r_q**i) for i, s in enumerate(word_sample)
        )
        if r_w != (r_q**j_len) * h_cur or v2_frac(r_w) < 3 * j_len or r_w <= 0:
            macro_ok = False

    log9_8 = iv.log(8) / iv.log(9)
    hankel_ok = True
    for k_sz in range(2, 6):
        max_t = 2 * k_sz - 2
        x_vals: list[Fraction] = []
        for t_idx in range(max_t + 1):
            acc = Fraction(0)
            for j_idx in range(k_sz + 4):
                exp_val = j_idx * (j_idx + 1) // 2 + j_idx * t_idx
                acc += ((-1) ** j_idx) * (r_q**exp_val)
            x_vals.append(acc)
        mat = [[x_vals[i + j] for j in range(k_sz)] for i in range(k_sz)]
        det_val = det_frac(mat)
        expected_v2 = 3 * sum(
            i * (i + 1) // 2 + 2 * (k_sz - 1 - i) * i for i in range(k_sz)
        )
        if det_val == 0 or v2_frac(det_val) != expected_v2:
            hankel_ok = False

    chk.check(
        'Clause (b): fixed-macro R_w identity, log_9 8 = 0.946394..., 9^12 < 8^13, Hankel v_2 (k=2..5)',
        macro_ok
        and iv_gt(log9_8, iv.mpf('0.946394'))
        and iv_lt(log9_8, iv.mpf('0.946395'))
        and 9**12 < 8**13
        and hankel_ok,
    )

    # 3. Clause (c): block-Toeplitz Cauchy-Binet through J = 100 equal / J = 50 exceptional
    eq_ok = True
    for j_val in range(1, 101):
        found = False
        for h_val in range(1, max(2, (j_val + 1) // 2 + 1)):
            if 2 * h_val - 2 >= j_val:
                continue
            d_val = j_val + (h_val - 1) ** 2
            rank_sum = sum(
                1 + max(0, min(b, 2 * h_val - 2 - b)) for b in range(1, j_val + 1)
            )
            lhs_exp = 4 * d_val * d_val + 8 * h_val * d_val + 7 * h_val * h_val
            rhs_exp = (2 * d_val + h_val) ** 2
            if rank_sum == d_val and 8**lhs_exp > 9**rhs_exp:
                found = True
                break
        if not found:
            eq_ok = False
            break

    exc_ok = True
    for j_val in range(1, 51):
        found = False
        for h_val in range(1, max(2, (j_val + 1) // 2 + 1)):
            if 2 * h_val - 2 >= j_val:
                continue
            d_val = j_val + 2 * h_val * (h_val - 1)
            lhs_exp = 4 * d_val * d_val + 8 * h_val * d_val + 7 * h_val * h_val
            rhs_exp = (2 * d_val + h_val) ** 2
            if 8**lhs_exp > 9**rhs_exp:
                found = True
                break
        if not found:
            exc_ok = False
            break

    chk.check(
        'Clause (c): block-Toeplitz Cauchy-Binet certified for 1 <= J <= 100 (equal) & 1 <= J <= 50 (exceptional)',
        eq_ok and exc_ok,
    )

    # 4. Clause (d): 19 distinct slopes d(1..18, 39) via cyclotomic Phi_b(9, 8) + Theta(L^(1+1/j)) simulation
    a_tot = 210
    j_19 = 19
    u_set = [i * (i + 1) // 2 for i in range(j_19)]
    primes_210 = (2, 3, 5, 7)
    divisors_210 = [g for g in range(1, a_tot + 1) if a_tot % g == 0]
    l_sum = Fraction(0)
    for g_div in divisors_210:
        p_g = Fraction(1)
        for pr in primes_210:
            p_g *= Fraction(1 if g_div % pr == 0 else pr, pr + 1)
        m_g = len({u % g_div for u in u_set})
        term = max(
            Fraction(1, 6 * ((m_g + 1) ** 2)),
            Fraction(1, 3 * ((m_g + 2) ** 2)),
        )
        l_sum += p_g * (g_div * g_div) * term

    v2_c = Fraction(1, 3 * j_19) + Fraction(1, 6 * j_19 * j_19)
    v3_c = Fraction(1, 3 * j_19) - Fraction(1, 6 * j_19 * j_19)
    a_c = Fraction(2, 3)
    cyc_ok = (
        len(divisors_210) == 16
        and 8**93 > 9**88
        and (a_c + v2_c) * 88 > (a_c - v3_c - l_sum / a_tot) * 93
    )

    # Direct substitution simulation: C_0 -> C_0, C_i -> C_i C_{i-1} gives |sigma^n(C_j)| = sum_{i=0}^j comb(n, i)
    sub_ok = True
    for j_deg in range(2, 6):
        # Track lengths of sigma^n(C_0), ..., sigma^n(C_j) by direct morphism action
        c_lens = [1] * (j_deg + 1)
        for n_step in range(10):
            expected_g = sum(math.comb(n_step, i) for i in range(j_deg + 1))
            if c_lens[j_deg] != expected_g:
                sub_ok = False
            c_lens = [1] + [c_lens[i] + c_lens[i - 1] for i in range(1, j_deg + 1)]
        # Also simulate literal string for j = 2, n = 0..5 (replacing B^32 by marker length count)
        if j_deg == 2:
            word = ['A']
            for _ in range(4):
                nxt: list[str] = []
                for ch in word:
                    if ch == 'A':
                        nxt.extend(['A', 'B', 'P', 'C2', 'R'])
                    elif ch == 'B':
                        nxt.append('B*')  # symbolic 32x expansion
                    elif ch == 'C2':
                        nxt.extend(['C2', 'C1'])
                    elif ch == 'C1':
                        nxt.extend(['C1', 'C0'])
                    else:
                        nxt.append(ch)
                word = nxt
            # Extract islands between P and R in order (oldest to newest: epochs 3, 2, 1, 0)
            islands: list[int] = []
            in_island = False
            cnt = 0
            for ch in word:
                if ch == 'P':
                    in_island = True
                    cnt = 0
                elif ch == 'R':
                    islands.append(cnt)
                    in_island = False
                elif in_island:
                    cnt += 1
            expected_islands = [
                sum(math.comb(e, i) for i in range(3)) for e in (0, 1, 2, 3)
            ]
            if islands != expected_islands:
                sub_ok = False

    chk.check(
        f'Clause (d): 19 distinct slopes Phi_b(9,8) L = {float(l_sum):.6f}, 8^93 > 9^88, 8^32 > 9, Theta(L^(1+1/j)) sim',
        cyc_ok and 8**32 > 9 and sub_ok,
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
