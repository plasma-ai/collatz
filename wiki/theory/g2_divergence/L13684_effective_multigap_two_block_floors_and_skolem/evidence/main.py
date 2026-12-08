#!/usr/bin/env python3
"""Exact int/Fraction, polynomial GCD, and 256-bit flint.arb verification for L13684.

Verifies:
  1. All six ordered two-block pairs (L1206, L9960, L9400, and swaps):
     v_2(gamma) < L_1, exact kappa_pair, and exact finite-prefix seed
     valuation v_2(P/Q - S_K) = Q_(K+1) on schedule I = [0, 2, 5].
  2. Automatic subsumption of L13653 Condition (1) by Condition (2).
  3. Bounded-ratio irrationality exponent on L9960 (alpha = 1.02, m = 2)
     and large-Lambda stress test (alpha = 11/10, Lambda = 10, m = 3).
  4. Reversed (Group I) vs. forward (Group II) L13667 indexing on the
     1-parameter Collatz template w(k) = 1^k 0^(2k), x_0 = 5.
  5. Fixed-depth L269(d) trace recurrences for twin c = -1 (separable
     order 10) and c = +5 (squarefree minimal polynomial rad(chi) of
     degree 5 annihilating both tr and tr - 4^k).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def block_map(word: str) -> tuple[int, int, int, int, Fraction]:
    """Return (odd_cnt, length, c_int, d_int, fixed_point) for a shortcut block."""
    a_val = Fraction(1)
    c_val = Fraction(0)
    odd_cnt = 0
    for ch in word:
        if ch == '1':
            a_val = a_val * Fraction(3, 2)
            c_val = c_val * Fraction(3, 2) + Fraction(1, 2)
            odd_cnt += 1
        else:
            a_val = a_val * Fraction(1, 2)
            c_val = c_val * Fraction(1, 2)
    length = len(word)
    c_int = int(c_val * (1 << length))
    d_int = (3**odd_cnt) - (1 << length)
    return odd_cnt, length, c_int, d_int, Fraction(-c_int, d_int)


def v2_int(n_val: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    x_val = abs(n_val)
    return (x_val & -x_val).bit_length() - 1


def v2_frac(q_val: Fraction) -> int:
    """Return the 2-adic valuation of a nonzero Fraction."""
    return v2_int(q_val.numerator) - v2_int(q_val.denominator)


def collatz_parity_word(x0: int, n_bits: int) -> str:
    """Compute the first n_bits of the shortcut Collatz parity word of x0."""
    bits: list[str] = []
    x_cur = x0
    for _ in range(n_bits):
        if x_cur & 1:
            bits.append('1')
            x_cur = (3 * x_cur + 1) // 2
        else:
            bits.append('0')
            x_cur = x_cur // 2
    return ''.join(bits)


def exact_2adic_prefix_seed(word: str) -> int:
    """Return the unique x0 in [0, 2^N - 1] whose shortcut parity word starts with word."""
    n_len = len(word)
    x_seed = 0
    for k_idx in range(n_len):
        cur = x_seed
        for _ in range(k_idx):
            cur = (3 * cur + 1) // 2 if (cur & 1) else cur // 2
        want = 1 if word[k_idx] == '1' else 0
        if (cur & 1) != want:
            x_seed += 1 << k_idx
    return x_seed


def log2_single_bound(r_dim: int, r_forms: int, deg: int, n_eps: int) -> int:
    """Compute log_2 of L13653 singleBound(r, R, d, n)."""
    dn = (deg + 1) * (n_eps + 1)
    lg = dn.bit_length() - 1
    return (
        (16 * (r_dim + r_forms + 1)) ** (3 * r_dim + 70)
        * ((deg + 1) ** 7)
        * ((n_eps + 1) ** 6)
        * ((lg + 1) ** 7)
    )


def poly_gcd_q(p_poly: list[Fraction], q_poly: list[Fraction]) -> list[Fraction]:
    """Return the monic GCD of two polynomials in Q[X] (ascending power order)."""

    def trim(vec: list[Fraction]) -> list[Fraction]:
        while vec and vec[-1] == 0:
            vec.pop()
        return vec

    a_p, b_p = trim(list(p_poly)), trim(list(q_poly))
    while b_p:
        while len(a_p) >= len(b_p):
            coeff = a_p[-1] / b_p[-1]
            shift = len(a_p) - len(b_p)
            for j_idx, bj in enumerate(b_p):
                a_p[shift + j_idx] -= coeff * bj
            trim(a_p)
        a_p, b_p = b_p, a_p
    if a_p:
        lead = a_p[-1]
        a_p = [c_val / lead for c_val in a_p]
    return a_p


def main(argv: list[str] | None = None) -> int:
    """Run the L13684 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13684: effective multi-gap two-block floors and Skolem-positivity bounds.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13684 checks [{"quick" if quick else "full"}]')

    ln2 = arb(2).log()
    ln3 = arb(3).log()
    log2_3 = ln3 / ln2

    # 1. All 6 ordered two-block pairs: v_2(gamma) < L_1, kappa_pair, finite-prefix seed
    pairs = [
        ('L1206', '110' * 5 + '10', '110' * 6 + '10', 1419174),
        ('L1206-swap', '110' * 6 + '10', '110' * 5 + '10', 4847346),
        ('L9960', '110', '101', 54),
        ('L9960-swap', '101', '110', 72),
        ('L9400', '1110110', '1101110', 9882),
        ('L9400-swap', '1101110', '1110110', 10854),
    ]
    for name, w0, w1, exp_kappa in pairs:
        o0, l0, _, d0, xs0 = block_map(w0)
        o1, l1, _, d1, xs1 = block_map(w1)
        r0 = Fraction(1 << l0, 3**o0)
        r1 = Fraction(1 << l1, 3**o1)
        gamma = (1 - r1) * (xs0 - xs1)
        v2g = v2_frac(gamma)
        c_alpha = xs0 / gamma
        c_beta = Fraction(-1, 1) / gamma
        g_den = math.lcm(c_alpha.denominator, c_beta.denominator)
        u_a = int(c_alpha * g_den)
        u_b = int(c_beta * g_den)
        kappa = max(abs(u_a) + abs(u_b), g_den)
        rho = max(r0, r1)
        pair_ok = (
            d0 > 0
            and d1 > 0
            and v2g < l1
            and kappa == exp_kappa
            and Fraction(1, 1) / (1 - rho) <= 9
        )

        idx = [0, 2, 5]
        full_word = ''.join(w1 if pos in idx else w0 for pos in range(idx[-1] + 1))
        x_seed = exact_2adic_prefix_seed(full_word)
        check_word = collatz_parity_word(x_seed, len(full_word))
        pq = (xs0 - Fraction(x_seed, 1)) / gamma
        q_seq = [l0 * (idx[k] - k) + l1 * k for k in range(len(idx))]
        p_seq = [o0 * (idx[k] - k) + o1 * k for k in range(len(idx))]
        s_k = sum(
            (Fraction(1 << q_seq[k], 3 ** p_seq[k]) for k in range(2)),
            Fraction(0),
        )
        v2_diff = v2_frac(pq - s_k)
        seed_ok = (
            check_word == full_word
            and pq.denominator % 2 == 1
            and max(abs(pq.numerator), pq.denominator) <= kappa * max(abs(x_seed), 1)
            and v2_diff == q_seq[2]
        )
        chk.check(
            f'Clause (a) {name}: v2(gamma)={v2g}<L1={l1}, kappa={kappa}, exact v2(P/Q-S_K)=Q_(K+1)={q_seq[2]}',
            pair_ok and seed_ok,
        )

    # 2. Automatic subsumption of L13653 Condition (1) by Condition (2)
    ln9_ratio = arb(9).log() / (1 + arb(6).log())
    b_min_exp = log2_single_bound(3, 4, 1, 1)
    chk.check(
        'Clause (a) automatic subsumption: ln(9)/(1+ln 6) < 1 and log2 B(3,4,1,1) > 10^150',
        bool(ln9_ratio < arb(1)) and b_min_exp > 10**150,
    )

    # 3. L9960 at alpha = 1.02 (m = 2, hyperplane height factor 6400)
    ratio_l9960 = (2 * log2_3) / 3
    m_9960 = 2
    hyp_bound_m2 = (4 ** (m_9960 + 2)) * ((m_9960 + 3) ** 2)
    chk.check(
        'Clause (a3) L9960 at alpha=1.02: 1.02^3 > (2/3) log_2 3 (m=2, 4^4*5^2=6400)',
        bool((arb('1.02') ** (m_9960 + 1)) > ratio_l9960) and hyp_bound_m2 == 6400,
    )

    # 4. Large-Lambda stress test for Clause (a3) G_min and mu_eff
    alpha_t = Fraction(11, 10)
    lam_t = Fraction(10, 1)
    m_t = 3
    i_seq = [1000, 1100, 11000, 110000]
    ratios_ok = all(
        alpha_t <= Fraction(i_seq[j + 1], i_seq[j]) <= lam_t for j in range(3)
    )
    q_t = [3 * v_i for v_i in i_seq]
    g_min_t = min(q_t[0], q_t[1] - q_t[0], q_t[2] - q_t[1], q_t[3] - q_t[2])
    g_min_lb = (
        Fraction(1, 2)
        * 3
        * min(Fraction(1), alpha_t - 1)
        * (lam_t ** (-(m_t - 1)))
        * i_seq[2]
    )
    a_m_t = (4 ** (m_t + 2)) * ((m_t + 3) ** 2) + 1
    m2_t = 2 * (lam_t ** (m_t + 1)) * a_m_t / min(Fraction(1), alpha_t - 1)
    q_kp2_max = 3 * (lam_t**2) * i_seq[2]
    branch2_ratio = Fraction(a_m_t) * q_kp2_max / (g_min_t - 1)
    chk.check(
        'Clause (a3) large-Lambda stress test (alpha=11/10, Lambda=10, m=3)',
        ratios_ok and (g_min_t - 1 >= g_min_lb) and (branch2_ratio <= m2_t),
    )

    # 5. Reversed vs. forward L13667 indexing on w(k) = 1^k 0^(2k), x_0 = 5
    x0_test = 5
    u_exact = [(1 + x0_test) * (3**k) - (2**k) - x0_test * (8**k) for k in range(12)]
    a_fwd = [48, -46, 13]
    c_rev = [13, -46, 48]
    u_fwd = list(u_exact[:3])
    for m_idx in range(9):
        u_fwd.append(sum(a_fwd[i] * u_fwd[m_idx + i] for i in range(3)))
    u_rev = list(u_exact[:3])
    for m_idx in range(9):
        u_rev.append(sum(c_rev[i] * u_rev[m_idx + 2 - i] for i in range(3)))
    u_bug = list(u_exact[:3])
    for m_idx in range(9):
        u_bug.append(sum(a_fwd[i] * u_bug[m_idx + 2 - i] for i in range(3)))
    chk.check(
        'Clause (b1) L13667 reversed-vs-forward indexing on 1-param template w(k)=1^k 0^(2k)',
        u_fwd == u_exact
        and u_rev == u_exact
        and c_rev == list(reversed(a_fwd))
        and u_bug != u_exact,
    )

    # 6. L269(d) twin c = -1 separable order-10 trace recurrence
    def tr_twin(n_idx: int) -> int:
        val = 1 << n_idx
        if n_idx % 2 == 0:
            val += 2 * (8 ** (n_idx // 2))
        if n_idx % 7 == 0:
            val += 7 * (2048 ** (n_idx // 7))
        return val

    a_l269 = [32768, -16384, -4096, 2048, 0, 0, 0, -16, 8, 2]
    tr_vals = [tr_twin(n_idx) for n_idx in range(1, 26)]
    l269_ok = all(
        tr_vals[n_idx + 10] == sum(a_l269[i] * tr_vals[n_idx + i] for i in range(10))
        for n_idx in range(len(tr_vals) - 10)
    )
    chk.check(
        'Clause (b2) L269(d) twin c=-1 trace obeys exact separable order-10 integer LRS',
        l269_ok,
    )

    # 7. L269(b) c = +5 squarefree minimal polynomial rad(chi) = (X-4)(X-8)(X^3-32)
    def tr_plus5(k_idx: int) -> int:
        return (
            (4**k_idx)
            + (8**k_idx)
            + (6 * (32 ** (k_idx // 3)) if k_idx % 3 == 0 else 0)
        )

    mu_p5 = [Fraction(c_v) for c_v in [-1024, 384, -32, 32, -12, 1]]
    mu_p5_deriv = [mu_p5[i] * i for i in range(1, len(mu_p5))]
    gcd_mu = poly_gcd_q(mu_p5, mu_p5_deriv)
    a_p5 = [1024, -384, 32, -32, 12]
    tr_p5_vals = [tr_plus5(k_idx) for k_idx in range(26)]
    p5_rec_ok = all(
        tr_p5_vals[k_idx + 5] == sum(a_p5[i] * tr_p5_vals[k_idx + i] for i in range(5))
        for k_idx in range(21)
    )
    disc_p5_vals = [tr_plus5(k_idx) - (4**k_idx) for k_idx in range(26)]
    p5_disc_ok = all(
        disc_p5_vals[k_idx + 5]
        == sum(a_p5[i] * disc_p5_vals[k_idx + i] for i in range(5))
        for k_idx in range(21)
    )
    chk.check(
        'Clause (b2) L269(b) c=+5 squarefree rad(chi) is separable and annihilates tr and tr - 4^k',
        gcd_mu == [Fraction(1)] and mu_p5[0] != 0 and p5_rec_ok and p5_disc_ok,
    )

    print(f'Completed L13684 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
