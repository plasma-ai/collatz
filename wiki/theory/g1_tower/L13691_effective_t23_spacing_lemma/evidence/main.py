#!/usr/bin/env python3
"""Verification suite for L13691: Complete effective T = {2, 3} spacing lemma.

Verifies:
  1. Exact block-law derivation of congruences (1) and (2) in Z_(3).
  2. Clause (a): positivity sum x_{2,i} < 1/7 < 1 <= m for e >= 2t + 2,
     parameter guards, uniform height bound M(c, t)*e, and v_3(g) <= (t-1)*e.
  3. Clause (b)-(c): exact Fraction Schmidt products Lambda(u) and Lambda(x)
     with wild composite m (zero rad(m) dependence), branching identities,
     concrete parameters for c in {1, 2, 5}, and small-c vacuity.
"""

from __future__ import annotations

import math
import random
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def ceil_arb(val: arb) -> int:
    """Return certified ceiling of ball val, raising if val straddles an integer."""
    res = val.ceil().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer ceiling for {val}'
        raise ValueError(msg)
    return int(res)


def floor_arb(val: arb) -> int:
    """Return certified floor of ball val, raising if val straddles an integer."""
    res = val.floor().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer floor for {val}'
        raise ValueError(msg)
    return int(res)


def v_p(val: int, prime: int) -> int:
    """Return p-adic valuation of nonzero integer val."""
    x_val = abs(val)
    if x_val == 0:
        return 10**9
    cnt = 0
    while x_val % prime == 0:
        x_val //= prime
        cnt += 1
    return cnt


def log2_log2_b(r_dim: int, r_forms: int, deg: int, n_prec: int) -> arb:
    """Return certified log2(log2(B_Sub(r_dim, r_forms, deg, n_prec)))."""
    t_log = ((deg + 1) * (n_prec + 1)).bit_length()
    return (
        (3 * r_dim + 70) * log2_arb(arb(16 * (r_dim + r_forms + 1)))
        + 7 * log2_arb(arb(deg + 1))
        + 6 * log2_arb(arb(n_prec + 1))
        + 7 * log2_arb(arb(t_log))
    )


def build_block(
    word: list[int], y_start: int, a_val: int, d_pow: int, c_val: int
) -> tuple[Fraction, list[Fraction], list[int]]:
    """Construct exact rational X_j and x_{j,i} terms from a t-letter word."""
    t_len = len(word)
    s_list = [0]
    for bit in word:
        s_list.append(s_list[-1] + a_val + bit)
    sw = s_list[-1]
    a_w = c_val * sum(
        (d_pow ** (t_len - 1 - l_idx)) * (1 << s_list[l_idx]) for l_idx in range(t_len)
    )
    x_rat = Fraction((d_pow**t_len) * y_start + a_w, 1 << sw)
    g_list = [sum(word[t_len - i :]) for i in range(1, t_len + 1)]
    xs = [
        Fraction(d_pow ** (i - 1), 1 << (a_val * i + g_list[i - 1]))
        for i in range(1, t_len + 1)
    ]
    return x_rat, xs, g_list


def main(argv: list[str] | None = None) -> int:
    """Run the L13691 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13691: Complete effective T = {2, 3} spacing lemma.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13691 checks [{"quick" if quick else "full"}]')

    # 1. Exact block-law derivation of congruences in Z_(3)
    block_ok = True
    for e_val in (8, 10) if quick else (8, 10, 12):
        d_pow = 3**e_val
        c_val = 3**e_val - 2**e_val
        a_val = d_pow.bit_length() - 3
        t_val = 4
        for w1, w2, y1, y2 in (
            ([0, 1, 0, 1], [1, 1, 0, 0], 17, 29),
            ([1, 0, 1, 1], [0, 0, 1, 0], 103, 55),
        ):
            x1, x1s, g1s = build_block(w1, y1, a_val, d_pow, c_val)
            x2, x2s, g2s = build_block(w2, y2, a_val, d_pow, c_val)
            for x_rat, xs in ((x1, x1s), (x2, x2s)):
                diff = x_rat / c_val - sum(xs)
                if diff.denominator % 3 == 0 or diff.numerator % (d_pow**t_val) != 0:
                    block_ok = False
            k_val = a_val + 3
            m_rat = (x2 - (1 << k_val) * x1) / c_val
            lhs1 = m_rat + sum((1 << k_val) * x for x in x1s) - sum(x2s)
            if lhs1.denominator % 3 == 0 or lhs1.numerator % (d_pow**t_val) != 0:
                block_ok = False
            s_shift = a_val * t_val + max(g1s[-1], g2s[-1])
            z0 = (1 << s_shift) * m_rat
            z_pos = [
                (d_pow ** (i - 1)) * (1 << (k_val + s_shift - a_val * i - g1s[i - 1]))
                for i in range(1, t_val + 1)
            ]
            z_neg = [
                -(d_pow ** (i - 1)) * (1 << (s_shift - a_val * i - g2s[i - 1]))
                for i in range(1, t_val + 1)
            ]
            if z0 + sum(z_pos) + sum(z_neg) != (1 << s_shift) * lhs1:
                block_ok = False
    chk.check('Clause (a): exact block-law congruences in Z_(3)', block_ok)

    # 2. Positivity bound: sum x_{2,i} < 1/7 < 1 for all e >= 2t + 2
    pos_ok = True
    for t_val in range(3, 12):
        for e_val in (2 * t_val + 2, 2 * t_val + 3, 2 * t_val + 10):
            d_pow = 3**e_val
            a_val = d_pow.bit_length() - 3
            s_val = sum(
                Fraction(d_pow ** (i - 1), 1 << (a_val * i))
                for i in range(1, t_val + 1)
            )
            if s_val >= Fraction(1, 7):
                pos_ok = False
    chk.check(
        'Clause (a): positivity sum x_{2,i} < 1/7 < 1 <= m for e >= 2t + 2', pos_ok
    )

    # 3. Parameter guards and L >= t
    param_ok = True
    for c_fr in (
        Fraction(1, 2),
        Fraction(1),
        Fraction(2),
        Fraction(3),
        Fraction(5),
        Fraction(10),
        Fraction(25),
    ):
        c_param = arb(c_fr.numerator) / c_fr.denominator
        t_val = floor_arb(c_param / ALPHA) + 3
        e_min = 2 * t_val + 2
        d_min = 20 + 2 * (t_val - 1).bit_length()
        m_ct = c_param + 2 * ALPHA * (t_val - 1)
        n_pure = ceil_arb(m_ct / ALPHA)
        n_out = ceil_arb(m_ct / 4)
        if not (
            t_val >= 3
            and bool((t_val + 1) * ALPHA - c_param > arb(9) / 2)
            and bool(((t_val + 1) * ALPHA - c_param) * e_min - 1 > 4 * e_min)
            and (1 << (d_min - 5)) // d_min >= t_val
            and bool(arb(n_pure + 1) > m_ct / ALPHA)
            and bool(arb(n_out + 1) > m_ct / 4)
        ):
            param_ok = False
    chk.check(
        'Clause (c): parameter guards (t>=3, (t+1)*alpha-c > 4.5, L>=t, strict margins)',
        param_ok,
    )

    # 4. Uniform height bound, v_3(g) <= (t-1)e, and exact Fraction Schmidt products Lambda(u), Lambda(x)
    rng = random.Random(20261207)
    height_ok = True
    pure_lambda_ok = True
    outer_lambda_ok = True
    trials_per_c = 15 if quick else 40
    trials = 0
    for c_int in (2, 4):
        c_param = arb(c_int)
        t_val = floor_arb(c_param / ALPHA) + 3
        m_ct = c_param + 2 * ALPHA * (t_val - 1)
        n_pure = ceil_arb(m_ct / ALPHA)
        n_out = ceil_arb(m_ct / 4)
        e_val = 2 * t_val + 4
        d_pow = 3**e_val
        a_val = d_pow.bit_length() - 3
        k_lo = a_val + 2
        k_hi = c_int * e_val
        for _ in range(trials_per_c):
            k_val = rng.randint(k_lo, k_hi)
            w1 = [rng.randint(0, 1) for _ in range(t_val)]
            w2 = [rng.randint(0, 1) for _ in range(t_val)]
            g1s = [sum(w1[t_val - i :]) for i in range(1, t_val + 1)]
            g2s = [sum(w2[t_val - i :]) for i in range(1, t_val + 1)]
            s_shift = a_val * t_val + max(g1s[-1], g2s[-1])
            z_pure = [
                (d_pow ** (i - 1)) * (1 << (k_val + s_shift - a_val * i - g1s[i - 1]))
                for i in range(1, t_val + 1)
            ] + [
                -(d_pow ** (i - 1)) * (1 << (s_shift - a_val * i - g2s[i - 1]))
                for i in range(1, t_val + 1)
            ]
            m_cap = max(2, (1 << (k_val + 1)) // d_pow)
            m_val = rng.randint(1, m_cap - 1)
            for wp in (5, 7, 11, 13, 17, 19):
                if m_val * wp < m_cap:
                    m_val *= wp
                    break
            z0 = (1 << s_shift) * m_val

            sz_j = rng.randint(2, 2 * t_val)
            j_set = sorted(rng.sample(range(2 * t_val), sz_j))
            z_j = [z_pure[idx] for idx in j_set]
            g_j = 0
            for val in z_j:
                g_j = math.gcd(g_j, abs(val))
            u_vec = [val // g_j for val in z_j]
            h_u = max(abs(val) for val in u_vec)
            if (
                not bool(log2_arb(arb(h_u)) <= m_ct * e_val)
                or v_p(g_j, 3) > (t_val - 1) * e_val
            ):
                height_ok = False
            b_vec = [rng.choice((-3, -2, -1, 1, 2, 3)) for _ in range(sz_j)]
            w_p = sum(b_vec[idx] * u_vec[idx] for idx in range(sz_j))
            if w_p != 0:
                i3 = next(idx for idx in range(sz_j) if v_p(u_vec[idx], 3) == 0)
                num_inf = 1
                v2_sum = 0
                v3_sum = v_p(w_p, 3)
                for idx, u_j in enumerate(u_vec):
                    num_inf *= abs(u_j)
                    v2_sum += v_p(u_j, 2)
                    if idx != i3:
                        v3_sum += v_p(u_j, 3)
                if Fraction(num_inf, (1 << v2_sum) * (3**v3_sum)) != Fraction(
                    1, 3 ** v_p(w_p, 3)
                ):
                    pure_lambda_ok = False
                if 3 ** (e_val * (n_pure + 1)) < h_u:
                    pure_lambda_ok = False

            sz_i = rng.randint(1, 2 * t_val)
            i_set = sorted(rng.sample(range(2 * t_val), sz_i))
            z_out = [z0] + [z_pure[idx] for idx in i_set]
            g_out = 0
            for val in z_out:
                g_out = math.gcd(g_out, abs(val))
            g_tmp = g_out
            while g_tmp % 2 == 0:
                g_tmp //= 2
            while g_tmp % 3 == 0:
                g_tmp //= 3
            if g_tmp != 1 or v_p(g_out, 3) > (t_val - 1) * e_val:
                height_ok = False
            x_out = [val // g_out for val in z_out]
            h_x = max(abs(val) for val in x_out)
            if not bool(log2_arb(arb(h_x)) <= m_ct * e_val):
                height_ok = False
            a_vec = [rng.choice((-2, -1, 1, 2)) for _ in range(sz_i + 1)]
            s_cong = sum(a_vec[idx] * z_out[idx] for idx in range(sz_i + 1))
            if s_cong != 0:
                s_p = s_cong // g_out
                num_inf_x = 1
                v2_x = 0
                v3_x = v_p(s_p, 3)
                for idx, x_j in enumerate(x_out):
                    num_inf_x *= abs(x_j)
                    v2_x += v_p(x_j, 2)
                    if idx != 0:
                        v3_x += v_p(x_j, 3)
                exact_out = Fraction(num_inf_x, (1 << v2_x) * (3**v3_x))
                expected_out = Fraction(
                    m_val, (1 << v_p(m_val, 2)) * (3 ** v_p(s_cong, 3))
                )
                if exact_out != expected_out:
                    outer_lambda_ok = False
                if (m_val ** (n_out + 1)) * h_x >= 3 ** (t_val * e_val * (n_out + 1)):
                    outer_lambda_ok = False
            trials += 1

    chk.check(
        f'Clause (a)-(c): height bound, v_3(g) <= (t-1)e, and exact Schmidt products ({trials} wild-m trials)',
        height_ok and pure_lambda_ok and outer_lambda_ok and trials == 2 * trials_per_c,
    )

    # 5. Exact branching identities (Branch b1 elimination & Branch b2 substitution)
    branch_ok = True
    for _ in range(25 if quick else 50):
        z0 = rng.randint(10, 1000)
        z_rest = [rng.randint(-500, 500) for _ in range(6)]
        if z0 + sum(z_rest) == 0:
            continue
        i_sub = (0, 2, 4)
        a0 = rng.choice((-3, -1, 2, 5))
        a_sub = [rng.choice((-4, -1, 1, 3)) for _ in i_sub]
        y_sub = (z_rest[i_sub[1]], -z_rest[i_sub[0]], 0)
        if y_sub[0] != 0:
            lhs_old = a0 * z0 + sum(a_sub[q] * z_rest[i_sub[q]] for q in range(3))
            lhs_new = (y_sub[0] * a0) * z0 + sum(
                (y_sub[0] * a_sub[q] - a_sub[0] * y_sub[q]) * z_rest[i_sub[q]]
                for q in (1, 2)
            )
            if lhs_new != y_sub[0] * lhs_old:
                branch_ok = False
        y_rand = [rng.choice((-2, 1, 3)) for _ in i_sub]
        y0_b2 = rng.choice((-3, -1, 2, 5))
        z_scaled = [y0_b2 * v for v in z_rest]
        z0_b2 = -sum(y_rand[q] * z_rest[i_sub[q]] for q in range(3))
        orig_b2 = z0_b2 + sum(z_scaled)
        a_map = {i_sub[q]: y_rand[q] for q in range(3)}
        w_b2 = sum((y0_b2 - a_map.get(j, 0)) * z_scaled[j] for j in range(6))
        if w_b2 != y0_b2 * orig_b2:
            branch_ok = False
    chk.check(
        'Clause (c): exact branching identities (Branch b1 & Branch b2)', branch_ok
    )

    # 6. Concrete parameters (c in {1, 2, 5}) and small-c vacuity
    rec_ok = True
    for c_int, exp_t, exp_np, exp_no in (
        (1, 3, 5, 2),
        (2, 4, 8, 3),
        (5, 6, 14, 6),
    ):
        c_param = arb(c_int)
        t_val = floor_arb(c_param / ALPHA) + 3
        m_ct = c_param + 2 * ALPHA * (t_val - 1)
        if not (
            t_val == exp_t
            and ceil_arb(m_ct / ALPHA) == exp_np
            and ceil_arb(m_ct / 4) == exp_no
            and bool(log2_log2_b(2 * t_val + 1, 2 * t_val + 2, 1, exp_no) > 500)
        ):
            rec_ok = False
    vac_ok = all((3**e_v).bit_length() - 1 > e_v for e_v in range(10, 50))
    chk.check(
        'Concrete parameters (c in {1, 2, 5}) and small-c vacuity (c <= 1 for e >= 10)',
        rec_ok and vac_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
