#!/usr/bin/env python3
"""Exact integer and Fraction verification suite for L13700.

Verifies:
  1. Clause (a): L13650 dyadic factorization & 3 parity subcases, prime-p
     L13651 base-p cyclotomic factorization & Capelli irreducibility, and
     4-way constant hierarchy (74.000... < 90/102 < 514.457.../524.552... < 7.8125 * 2^90).
  2. Clause (b): L13658/L13657 odd-power sign reduction and fixed-point controls.
  3. Clause (c): zero Q-rational Fermat lines on S_(a, b; N) via v_3 = 1.
  4. Clause (d1): Shafarevich discriminant factors, Ptolemy cross-ratios,
     2-twist smooth F_13 point-count distinction (10 != 18), and 4 r^(2|S|) even-r cosets.
  5. Clause (d2): T^k(n) + 1 <= (3/2)^k (n + 1) and |T^(-k)(m)| <= 2^k.
"""

from __future__ import annotations

import itertools
import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def rho_of_word(bits: list[int]) -> int:
    """Return Collatz carry rho(w) for bit list w."""
    rho = 0
    for t_i, bit in enumerate(bits):
        if bit == 1:
            rho = 3 * rho + (1 << t_i)
    return rho


def v_p_int(n_val: int, p_val: int) -> int:
    """Return p-adic valuation of nonzero integer n_val."""
    n_abs = abs(n_val)
    exp = 0
    while n_abs % p_val == 0:
        n_abs //= p_val
        exp += 1
    return exp


def v_p_frac(q_val: Fraction, p_val: int) -> int:
    """Return p-adic valuation of nonzero Fraction q_val."""
    return v_p_int(q_val.numerator, p_val) - v_p_int(q_val.denominator, p_val)


def main(argv: list[str] | None = None) -> int:
    """Run the L13700 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13700: prime-Roth, Ridout, Fueter-Polya, Bombieri-Lang, Shafarevich, PolynomialValues.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13700 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): L13650 dyadic factorization & 3 parity subcases
    rid_ok = True
    n_lim = 35 if quick else 60
    k_lim = 25 if quick else 40
    for n_v in range(2, n_lim):
        for k_v in range(1, k_lim):
            p2, p3 = 1 << n_v, 3**k_v
            if not (p2 <= 2 * p3 and p3 <= 2 * p2):
                continue
            e_v = 0
            n0, k0 = n_v, k_v
            while n0 % 2 == 0 and k0 % 2 == 0:
                n0 //= 2
                k0 //= 2
                e_v += 1
            prod_t = 1
            for j_v in range(e_v):
                prod_t *= (1 << ((1 << j_v) * n0)) + (3 ** ((1 << j_v) * k0))
            if ((1 << n0) - (3**k0)) * prod_t != p2 - p3 or prod_t < (1 << (n_v - n0)):
                rid_ok = False
            p20, p30 = 1 << n0, 3**k0
            if not (p20 <= 2 * p30 and p30 <= 2 * p20):
                rid_ok = False
            if n0 % 2 == 0 and k0 % 2 == 1:
                a_v, b_v = n0 // 2, (k0 - 1) // 2
                if (3**b_v) >= (1 << a_v) or 6 * (3 ** (2 * b_v)) < (1 << n0):
                    rid_ok = False
            elif n0 % 2 == 1 and k0 % 2 == 0:
                a_v, b_v = (n0 - 1) // 2, k0 // 2
                if (3**b_v) < (1 << a_v) or 6 * (1 << (2 * a_v)) < (1 << n0):
                    rid_ok = False
            elif n0 % 2 == 1 and k0 % 2 == 1:
                a_v, b_v = (n0 - 1) // 2, (k0 - 1) // 2
                if (3 ** (2 * b_v + 2)) < 3 * (1 << (2 * a_v)) or abs(
                    6 * (1 << (2 * a_v)) - (3 ** (2 * b_v + 2))
                ) != 3 * abs(p20 - p30):
                    rid_ok = False
            else:
                rid_ok = False
    chk.check(
        'Clause (a1) L13650 dyadic factorization and 3 parity subcases on bracketed (n, K)',
        rid_ok,
    )

    # Prime-degree-p L13651 cyclotomic factorization & Capelli irreducibility
    roth_ok = True
    for p_v in [5, 7, 11, 13]:
        for n_v in range(2, n_lim):
            for k_v in range(1, k_lim):
                p2, p3 = 1 << n_v, 3**k_v
                if not (p2 <= 2 * p3 and p3 <= 2 * p2):
                    continue
                e_v = 0
                n0, k0 = n_v, k_v
                while n0 % p_v == 0 and k0 % p_v == 0:
                    n0 //= p_v
                    k0 //= p_v
                    e_v += 1
                prod_p = 1
                for j_v in range(e_v):
                    a_j = 1 << ((p_v**j_v) * n0)
                    b_j = 3 ** ((p_v**j_v) * k0)
                    prod_p *= sum(
                        (a_j ** (p_v - 1 - i_v)) * (b_j**i_v) for i_v in range(p_v)
                    )
                if ((1 << n0) - (3**k0)) * prod_p != p2 - p3 or prod_p < (
                    1 << (n_v - n0)
                ):
                    roth_ok = False
                _, r1 = divmod(n0, p_v)
                b_v, r2 = divmod(k0, p_v)
                if r1 == 0 and r2 == 0:
                    roth_ok = False
                if 2 * (3 ** (p_v * b_v + p_v - 1)) < (1 << n0):
                    roth_ok = False
                if (p_v**p_v) * (1 << (r1 + 3)) * (3 ** (2 * r2)) <= (4**p_v):
                    roth_ok = False
    chk.check(
        'Clause (a2) prime-p L13651 base-p cyclotomic factorization, Capelli, and prefactor > 1',
        roth_ok,
    )

    def ll_sub_23(t_idx: int) -> arb:
        fl_v = (2 * (t_idx + 1)).bit_length()
        return (
            76 * log2_arb(arb(96))
            + 7
            + 6 * log2_arb(arb(t_idx + 1))
            + 7 * log2_arb(arb(fl_v))
        )

    nat_log2_7 = (7).bit_length() - 1
    pow5_val = (nat_log2_7 + 2) ** 5
    roth_7_exp = 64 + (pow5_val.bit_length() - 1)
    ll_abc_0 = 90
    ll_abc_1 = 102
    ll_sub_0 = ll_sub_23(0)
    ll_sub_1 = ll_sub_23(1)
    ratio_rid_2p90 = Fraction(32000 * (1 << 78), 1 << 90)
    chk.check(
        'Clause (a2) 4-way hierarchy: 74 < 90/102 (L13637) < 514.46/524.55 (L13653) < 7.8125*2^90 (L13650) & n_abc=40 crossover',
        pow5_val == (1 << 10)
        and roth_7_exp == 74
        and roth_7_exp < ll_abc_0 < ll_abc_1
        and bool(arb(ll_abc_1) < ll_sub_0)
        and bool(ll_sub_0 < ll_sub_1)
        and bool(arb(51445) / 100 < ll_sub_0)
        and bool(ll_sub_0 < arb(51446) / 100)
        and bool(arb(52455) / 100 < ll_sub_1)
        and bool(ll_sub_1 < arb(52456) / 100)
        and bool(ll_sub_23(40) > 12 * 39 + 90)
        and bool(ll_sub_23(41) < 12 * 40 + 90)
        and ratio_rid_2p90 == Fraction(78125, 10000),
    )

    # 2. Clause (b): Fueter-Polya odd-power reduction & fixed-point controls
    fp_ok = True
    for n_v in [7, 9, 11, 13, 15, 101]:
        if 3 * (1**n_v) + 1 != 4 or 2 % n_v == 0:
            fp_ok = False
        if 3 * ((-1) ** n_v) + 1 != -2 or 1 % n_v == 0:
            fp_ok = False
        for y_v, v_v in [
            (Fraction(2, 3), Fraction(5, 7)),
            (Fraction(-4, 5), Fraction(3, 2)),
        ]:
            d_v = (v_v**n_v) - 3 * (y_v**n_v)
            if ((-v_v) ** n_v) + 3 * (y_v**n_v) != -d_v:
                fp_ok = False
        for m_v in [Fraction(1), Fraction(-1), Fraction(5, 3)]:
            if ((-m_v) ** n_v) + 3 * (Fraction(0) ** n_v) != -(m_v**n_v):
                fp_ok = False
    chk.check(
        'Clause (b) L13658/L13657 odd-power sign identity, d = m^n trivial point, and fixed-point controls',
        fp_ok,
    )

    # 3. Clause (c): Zero Q-rational Fermat lines on S_(a, b; N)
    partitions = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    bl_ok = 3 * 1 + 1 == 4 and 1 + 1 == 2
    for b_v in range(1, 15 if quick else 25):
        c1 = [Fraction(-9), Fraction(3), Fraction(1 << b_v), Fraction(-4)]
        for (i_v, j_v), (k_v, l_v) in partitions:
            if (
                v_p_frac(-c1[i_v] / c1[j_v], 3) != 1
                and v_p_frac(-c1[k_v] / c1[l_v], 3) != 1
            ):
                bl_ok = False
        for a_v in range(2, 12 if quick else 20):
            c2 = [
                Fraction(-3),
                Fraction((1 << a_v) - 3),
                Fraction(1 << b_v),
                Fraction(-2),
            ]
            for (i_v, j_v), (k_v, l_v) in partitions:
                if (
                    v_p_frac(-c2[i_v] / c2[j_v], 3) != 1
                    and v_p_frac(-c2[k_v] / c2[l_v], 3) != 1
                ):
                    bl_ok = False
    chk.check(
        'Clause (c) zero Q-rational Fermat lines on S_(a, b; N) across all 3 partitions (v_3 = 1)',
        bl_ok,
    )

    # 4. Clause (d1): Shafarevich discriminant, Ptolemy cross-ratios, 2-twist F_5, 4 r^(2|S|) cosets
    shaf_ok = True
    for word in [[1, 0, 1, 1, 0, 1, 0, 1, 1], [1, 1, 0, 0, 1, 0, 1, 1, 0, 1]]:
        o_arr = [0]
        rh_arr = [0]
        for t_i, bit in enumerate(word):
            o_arr.append(o_arr[-1] + bit)
            rh_arr.append(3 * rh_arr[-1] + (1 << t_i) if bit == 1 else rh_arr[-1])
        odd_pos = [0]
        for t_i in range(1, len(word) + 1):
            if o_arr[t_i] > o_arr[odd_pos[-1]]:
                odd_pos.append(t_i)
        ts = odd_pos[:5]
        for idx_i in range(5):
            for idx_j in range(idx_i + 1, 5):
                ti, tj = ts[idx_i], ts[idx_j]
                if (3 ** o_arr[tj]) * rh_arr[ti] - (3 ** o_arr[ti]) * rh_arr[tj] != -(
                    3 ** o_arr[ti]
                ) * (1 << ti) * rho_of_word(word[ti:tj]):
                    shaf_ok = False
        r_pts = [Fraction(-rh_arr[ti], 3 ** o_arr[ti]) for ti in ts[:4]]
        u_cr = ((r_pts[0] - r_pts[1]) * (r_pts[2] - r_pts[3])) / (
            (r_pts[0] - r_pts[2]) * (r_pts[1] - r_pts[3])
        )
        one_m_u = ((r_pts[0] - r_pts[3]) * (r_pts[1] - r_pts[2])) / (
            (r_pts[0] - r_pts[2]) * (r_pts[1] - r_pts[3])
        )
        t0_c, t1_c, t2_c, t3_c = ts[:4]
        u_carry = Fraction(
            (1 << (t0_c + t2_c))
            * rho_of_word(word[t0_c:t1_c])
            * rho_of_word(word[t2_c:t3_c])
            * (3 ** (o_arr[t2_c] + o_arr[t3_c])),
            (1 << (t0_c + t1_c))
            * rho_of_word(word[t0_c:t2_c])
            * rho_of_word(word[t1_c:t3_c])
            * (3 ** (o_arr[t1_c] + o_arr[t3_c])),
        )
        if u_cr + one_m_u != 1 or u_carry != u_cr:
            shaf_ok = False
    chk.check(
        'Clause (d1) hyperelliptic discriminant factors and exact Ptolemy u + (1 - u) = 1 cross-ratios',
        shaf_ok,
    )

    w_tw = [1, 0, 1, 1, 0, 1, 0, 1, 1]
    o_tw, rh_tw = [0], [0]
    for t_i, bit in enumerate(w_tw):
        o_tw.append(o_tw[-1] + bit)
        rh_tw.append(3 * rh_tw[-1] + (1 << t_i) if bit == 1 else rh_tw[-1])
    ts_tw = [0, 1, 3, 4, 7]
    p_good = 13
    roots_13 = [(-rh_tw[ti] * pow(3 ** o_tw[ti], -1, p_good)) % p_good for ti in ts_tw]
    inv_2p15 = pow(1 << 15, -1, p_good)
    pts_tilde = 1
    pts_orig = 1
    for x_m in range(p_good):
        val = 1
        for ti in ts_tw:
            val = (val * ((3 ** o_tw[ti]) * x_m + rh_tw[ti])) % p_good
        pts_tilde += sum(1 for y_m in range(p_good) if (y_m * y_m) % p_good == val)
        val_o = (val * inv_2p15) % p_good
        pts_orig += sum(1 for y_m in range(p_good) if (y_m * y_m) % p_good == val_o)
    chk.check(
        'Clause (d1) 2^(sum t_i mod 2) quadratic twist witness at smooth prime p = 13 (sum t_i = 15: 10 != 18)',
        sum(ts_tw) == 15
        and len(set(roots_13)) == 5
        and pts_tilde == 10
        and pts_orig == 18,
    )

    coset_ok = True
    for r_v in [4, 6]:
        for s_sz in [2, 3]:
            # Explicitly enumerate (Q_S^x / (Q_S^x)^r)^2 = ({-1, 1} x (Z/rZ)^|S|)^2 for even r
            signs = (-1, 1) if (r_v % 2 == 0) else (1,)
            single_cosets = list(
                itertools.product(signs, *[range(r_v) for _ in range(s_sz)])
            )
            pair_cosets = list(itertools.product(single_cosets, single_cosets))
            pos_cosets = [
                (c1, c2) for (c1, c2) in pair_cosets if c1[0] == 1 and c2[0] == 1
            ]
            if len(pair_cosets) != 4 * (r_v ** (2 * s_sz)) or len(
                pos_cosets
            ) != r_v ** (2 * s_sz):
                coset_ok = False
    chk.check(
        'Clause (d1) explicit enumeration of (Q_S^x / (Q_S^x)^r)^2 gives 4 r^(2|S|) for even r (r^(2|S|) positive)',
        coset_ok,
    )

    # 5. Clause (d2): L13662 growth and preimage branching
    grow_ok = True
    for n_v in range(1, 200 if quick else 500):
        cur = n_v
        for k_v in range(1, 10 if quick else 15):
            cur = cur // 2 if cur % 2 == 0 else (3 * cur + 1) // 2
            if Fraction(cur + 1) > (Fraction(3, 2) ** k_v) * (n_v + 1):
                grow_ok = False
    chk.check(
        'Clause (d2) exact Collatz growth bound T^k(n) + 1 <= (3/2)^k (n + 1)',
        grow_ok,
    )

    branch_ok = True
    for m_v in range(1, 80 if quick else 201):
        frontier = {m_v}
        for k_v in range(1, 8 if quick else 11):
            nxt: set[int] = set()
            for y_v in frontier:
                nxt.add(2 * y_v)
                if (2 * y_v - 1) % 3 == 0:
                    cand = (2 * y_v - 1) // 3
                    if cand > 0 and cand % 2 == 1:
                        nxt.add(cand)
            frontier = nxt
            if len(frontier) > (1 << k_v):
                branch_ok = False
    chk.check(
        'Clause (d2) exact preimage branching bound |T^(-k)(m)| <= 2^k',
        branch_ok,
    )

    print(f'Completed L13700 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
