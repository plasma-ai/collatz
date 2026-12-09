#!/usr/bin/env python3
"""Verification suite for L13693: Effective 3x + d cycles & (V2) denominator rate.

Verifies:
  1. Clause (b): 3x + d telescoping r-run identity and complete d-cancellation
     in [Z_k]_{S_d} across 6 odd twists, plus 80-digit Decimal epsilon algebra.
  2. Clause (b): sharp 3x + d controls (d = 2^100 - 3 and d = 2^100 - 3^50),
     cycle-resolution inequalities, and monotone rad(6q) <= 6*Q_den majorant.
  3. Clause (c): sqrt(Q) < alpha and exact rate ln(log_2 3) = 0.4605607...
  4. Clause (d): L13505 polynomial vs exponential abc/Subspace gap and
     L13496/L13628 via L13678 flat-cycle exponent jump 609961/92190000 > 1/152.
"""

from __future__ import annotations

import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

from tools import Checker, evidence_parser


def v2_int(val: int) -> int:
    """Return 2-adic valuation of nonzero integer val."""
    x_val = abs(val)
    return (x_val & -x_val).bit_length() - 1


def rad_int(val: int) -> int:
    """Return radical of nonzero integer val."""
    x_val = abs(val)
    rad = 1
    p_val = 2
    while p_val * p_val <= x_val:
        if x_val % p_val == 0:
            rad *= p_val
            while x_val % p_val == 0:
                x_val //= p_val
        p_val += 1 if p_val == 2 else 2
    if x_val > 1:
        rad *= x_val
    return rad


def s0_free_part(u_val: int, primes: list[int]) -> int:
    """Strip all prime factors in primes from |u_val|."""
    x_val = abs(u_val)
    for p_val in primes:
        while x_val % p_val == 0:
            x_val //= p_val
    return x_val


def td_step(y_val: int, d_val: int) -> int:
    """Apply one shortcut 3x + d step."""
    return y_val // 2 if y_val % 2 == 0 else (3 * y_val + d_val) // 2


def main(argv: list[str] | None = None) -> int:
    """Run the L13693 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13693: Effective 3x + d cycles, (V2) denominator rate, and L13505/L13496 audit.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13693 checks [{"quick" if quick else "full"}]')

    getcontext().prec = 80
    ln2_d = Decimal(2).ln()
    ln3_d = Decimal(3).ln()
    alpha_d = ln3_d / ln2_d
    b_d = (Decimal(3) / Decimal(2)).ln() / ln2_d
    q_d = Decimal(1) + Decimal(2) * b_d

    # 1. Clause (b): 3x + d telescoping r-run identity & d-cancellation in [Z_k]_{S_d}
    all_td_ok = True
    twists = (1, 5, 125, 105) if quick else (1, 5, 7, 25, 125, 105)
    for d_val in twists:
        primes_s0 = [2, 3]
        rem = rad_int(d_val)
        for p_small in (2, 3):
            while rem % p_small == 0:
                rem //= p_small
        p_cur = 5
        while p_cur * p_cur <= rem:
            if rem % p_cur == 0:
                primes_s0.append(p_cur)
                while rem % p_cur == 0:
                    rem //= p_cur
            p_cur += 2
        if rem > 3:
            primes_s0.append(rem)
        r_runs = 4
        ds: list[int] = []
        ais: list[int] = []
        gs: list[int] = []
        cur = 13
        for idx in range(r_runs):
            d_i = v2_int(cur + d_val)
            a_i = (cur + d_val) >> d_i
            ds.append(d_i)
            ais.append(a_i)
            for _ in range(d_i):
                if cur % 2 == 0:
                    all_td_ok = False
                cur = td_step(cur, d_val)
            exit_val = (3**d_i) * a_i - d_val
            if cur != exit_val or cur < 2 or cur % 2 != 0:
                all_td_ok = False
            if idx < r_runs - 1:
                g_i = v2_int(cur)
                gs.append(g_i)
                cur >>= g_i
                d_next = v2_int(cur + d_val)
                a_next = (cur + d_val) >> d_next
                if (1 << (g_i + d_next)) * a_next != (3**d_i) * a_i + d_val * (
                    (1 << g_i) - 1
                ):
                    all_td_ok = False
        l_seq = [gs[i] + ds[i + 1] for i in range(r_runs - 1)]
        s_seq = [0]
        for lv in l_seq:
            s_seq.append(s_seq[-1] + lv)
        e_seq = [sum(ds[i : r_runs - 1]) for i in range(r_runs)]
        z_vec = [(3 ** e_seq[0]) * ais[0]]
        for i in range(r_runs - 1):
            z_vec.append(
                (1 << s_seq[i]) * (3 ** e_seq[i + 1]) * d_val * ((1 << gs[i]) - 1)
            )
        if not (
            sum(z_vec) == (1 << s_seq[r_runs - 1]) * ais[r_runs - 1]
            and all(z > 0 for z in z_vec)
            and z_vec[0] % 2 == 1
            and s0_free_part(z_vec[0], primes_s0) <= ais[0]
            and all(
                s0_free_part(z_vec[i + 1], primes_s0) <= (1 << gs[i]) - 1
                for i in range(r_runs - 1)
            )
        ):
            all_td_ok = False
    chk.check(
        f'Clause (b): 3x + d telescoping r-run identity & d-cancellation ({len(twists)} twists)',
        all_td_ok,
    )

    # 2. Clause (b): exact 80-digit epsilon algebra
    eps_ok = True
    for r_val in (2, 3, 5, 10):
        for lam_num in (11, 20, 35):
            lam = Decimal(lam_num) / Decimal(10)
            denom = Decimal(r_val) + (Decimal(1) + Decimal(r_val + 1) * b_d) * lam
            eps = (lam - Decimal(1)) / denom
            lhs_fac = Decimal(1) - (Decimal(1) + Decimal(r_val + 1) * b_d) * eps
            exact_lhs = (Decimal(r_val + 1) + Decimal(r_val + 1) * b_d) / denom
            achieved = (Decimal(1) + Decimal(r_val) * eps) / lhs_fac
            if not (
                abs(lhs_fac - exact_lhs) < Decimal('1e-60')
                and abs(achieved - lam) < Decimal('1e-60')
                and Decimal(0) < eps < Decimal(1)
            ):
                eps_ok = False
    chk.check(
        'Clause (b): exact 80-digit epsilon algebra (1 + r*eps)/(1 - (1+(r+1)*b)*eps) == lam',
        eps_ok,
    )

    # 3. Clause (b): sharp 3x + d controls (giant gap & K=50 1-circuit cycle)
    d_gap = (1 << 100) - 3
    y1_gap = td_step(1, d_gap)
    k_ctrl = 50
    d_bigk = (1 << (2 * k_ctrl)) - (3**k_ctrl)
    y0_bigk = (3**k_ctrl) - (1 << k_ctrl)
    cur_k = y0_bigk
    odd_cnt = 0
    even_cnt = 0
    for _ in range(2 * k_ctrl):
        if cur_k % 2 == 1:
            odd_cnt += 1
        else:
            even_cnt += 1
        cur_k = td_step(cur_k, d_bigk)
    chk.check(
        'Clause (b): sharp controls d=2^100-3 (G_0=99) & d=2^100-3^50 (K=50 1-circuit cycle)',
        d_gap % 2 == 1
        and y1_gap == (1 << 99)
        and v2_int(y1_gap) == 99
        and d_bigk % 2 == 1
        and y0_bigk > 0
        and cur_k == y0_bigk
        and odd_cnt == 50
        and even_cnt == 50,
    )

    # 4. Clause (b): cycle resolution & monotone rad(6q) <= 6*Q_den majorant
    h_offset = (Decimal(1) + Decimal(120) / ln2_d).ln() / ln2_d
    quad_ok = all(
        (8.0 * a_v * a_v + 2.0 * b_v)
        > a_v * math.log(8.0 * a_v * a_v + 2.0 * b_v) + b_v
        for a_v in (0.5, 2.0, 10.0, 1e4)
        for b_v in (1.0, 5.0, 1e3, 1e9)
    )
    nonmono_witness = rad_int(30) > rad_int(54) and rad_int(6 * (3**10 - 2)) > rad_int(
        6 * (3**10)
    )
    mono_ok = all(
        q_v <= q_den and rad_int(6 * q_v) <= 6 * q_den
        for q_v, q_den in ((5, 9), (25, 27), (7, 8), (3**10 - 2, 3**10))
    )
    chk.check(
        'Clause (b): log_2(1+120/ln 2) < 7.45, K < 8A^2 + 2B, and monotone majorant rad(6q) <= 6*Q_den',
        h_offset < Decimal('7.45') and quad_ok and nonmono_witness and mono_ok,
    )

    # 5. Clause (c): (V2) denominator rate sqrt(Q) < alpha & ln(log_2 3) = 0.4605607...
    sqrt_q = q_d.sqrt()
    ln_alpha = alpha_d.ln()
    chk.check(
        'Clause (c): sqrt(Q) = 1.47306... < alpha & exact rate ln(log_2 3) = 0.4605607...',
        Decimal('1.47306') < sqrt_q < Decimal('1.47307')
        and sqrt_q < alpha_d
        and Decimal('0.4605607') < ln_alpha < Decimal('0.4605608'),
    )

    # 6. Clause (d): L13505 polynomial vs abc/Subspace and L13496/L13628 via L13678 exponent jump
    k_cmp = 10**6
    n_cmp = math.ceil(k_cmp * math.log2(3.0))
    log2_l13505 = -53.0 - (25.0 / 6.0) * math.log2(k_cmp)
    log2_abc_ideal = -(1.0 / 1000.0) * n_cmp
    eta_old = Fraction(1, 20)
    eta_new = Fraction(781, 10000)
    flat_old = Fraction(1, 380)
    flat_new = Fraction(781 * 781, 10000 * 9219)
    chk.check(
        'Clause (d): L13505 polynomial beats ideal abc by >1000 bits; L13496/L13628 via L13678 flat exp > 1/152',
        log2_l13505 > log2_abc_ideal + 1000.0
        and eta_new > eta_old
        and flat_new > Fraction(1, 152)
        and flat_new > 2 * flat_old,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
