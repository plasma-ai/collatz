#!/usr/bin/env python3
"""Verification suite for L13679: Effective H1, Multi-Block, & Width-8 Band Residence.

Verifies:
  1. Clause (a): L13587 recursion multiplier Lam*(2*Lam)^(k-1) + (2k-1)*Lam <= (3*Lam)^k
     and singleBound monotonicity / hyperplane height domination.
  2. Clause (b): L13588 / L13613 certified exponents s* and (5/7) s* < 1/2,
     plus Steps 1-4 finite-size inequalities with explicit B_sub.
  3. Clause (c): L13591 exponent margins, explicit plane-sum constant C(eta),
     and gamma_shift(9/1000) in (0.49944576, 0.49944577) < 1/2.
  4. Clause (d): L13611 (5719/10000) and L13633 (5711/10000 -> > 7/4,
     4999/10000 < 1/2 at a_0 = 541/1250) rational exponents.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def single_bound_log2_exp(r: int, r_forms: int, deg: int, n_prec: int) -> float:
    """Return float log2(E) where B(r, r_forms, deg, n_prec) = 2^E."""
    base = 16 * (r + r_forms + 1)
    pwr = 3 * r + 70
    prod = (deg + 1) * (n_prec + 1)
    lg = (prod.bit_length() - 1) + 1
    return (
        pwr * math.log2(base)
        + 7.0 * math.log2(deg + 1)
        + 6.0 * math.log2(n_prec + 1)
        + 7.0 * math.log2(lg)
    )


def h2(prob: float) -> float:
    """Return binary entropy H_2(prob)."""
    return -prob * math.log2(prob) - (1.0 - prob) * math.log2(1.0 - prob)


def main(argv: list[str] | None = None) -> int:
    """Run the L13679 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13679: Effective H1, multi-block, and width-8 band residence.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13679 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): L13587 recursion multiplier and singleBound monotonicity
    rec_ok = True
    for k_val in range(1, 8 if quick else 15):
        for lam_val in (2, 10, 1000):
            a_max = (2 * k_val - 1) * lam_val
            m_mult = lam_val * ((2 * lam_val) ** (k_val - 1)) + a_max
            if m_mult > (3 * lam_val) ** k_val:
                rec_ok = False
    chk.check(
        'Clause (a): L13587 recursion multiplier Lam*(2*Lam)^(k-1) + (2k-1)*Lam <= (3*Lam)^k',
        rec_ok,
    )

    n_k = math.ceil(2.0 * 6.0 / 0.01)
    mono_ok = True
    prev_lg = 0.0
    for k_val in range(1, 8):
        r_dim = k_val + 1
        lg = single_bound_log2_exp(r_dim, r_dim + 1, 1, n_k)
        hp_log2 = 2 * r_dim + 2 * math.log2(r_dim + 1)
        if not (lg > prev_lg and hp_log2 < lg):
            mono_ok = False
        prev_lg = lg
    chk.check(
        'Clause (a): L13587 singleBound monotonicity & 4^r(r+1)^2 << B_0(k)',
        mono_ok,
    )

    # 2. Clause (b): L13588 / L13613 exponents and B_sub finite-size inequalities
    alpha = math.log2(3.0)
    p0 = 1.0 / alpha
    q_par = (p0 - 0.4) / 0.6
    s_star = 0.6 * h2(q_par)
    five_sevenths = (5.0 / 7.0) * s_star
    chk.check(
        f'Clause (b): L13588/L13613 s*={s_star:.8f}, (5/7)s*={five_sevenths:.10f} < 1/2',
        0.57685067 < s_star < 0.57685068
        and 0.4120361985 < five_sevenths < 0.4120361986,
    )

    b3_ok = True
    for k_b, beta_b, eps_b in ((2, 0.4, 1e-4), (5, 0.2, 1e-3), (10, 0.5, 1e-5)):
        b_test = max(16.0 / eps_b, 1e10 * k_b / eps_b)
        l_test = math.floor(2.0 * b_test / (1.0 + beta_b))
        e_test = l_test - b_test
        if not (
            l_test > b_test
            and 4.0 * eps_b * b_test >= 1.0
            and e_test - 2.0 * eps_b * b_test >= 1.0
            and 2.0 ** (-2.0 * eps_b * b_test) <= 1.0 / 6.0
            and math.log2(2.0 * b_test) <= eps_b * b_test
            and k_b * math.log2(2.0 * b_test) + 2.0 <= 3.5 * eps_b * b_test
        ):
            b3_ok = False
    chk.check(
        'Clause (b): L13588(a) Steps 1-4 inequalities implied by B >= max(B_0, ceil(16/eps), B_sub)',
        b3_ok,
    )

    b2_mod_ok = q_par < 0.5
    for m_cell, delta_b in ((2, 1e-2), (5, 1e-3), (12, 1e-4)):
        eps_m = min(1.0 / (100.0 * m_cell), delta_b / 60.0)
        b_test = max(
            math.ceil(60.0 * m_cell / eps_m), math.ceil((8.0 + 4.0 * m_cell) / delta_b)
        )
        l_test = (10 * b_test) // 7
        r_lo = math.ceil(16.0 / eps_m)
        r_hi = (eps_m / (16.0 * m_cell)) * b_test
        drift = alpha * r_hi + alpha * (l_test / r_lo + m_cell)
        # Sawtooth internal rise, drift vs linear margins, and total exponent <= (5/7)s* + delta
        extra_exp = (
            4.0 + (160.0 / 7.0) * eps_m * b_test + 2.0 * m_cell + 0.5 * m_cell * r_hi
        ) / b_test
        if not (
            eps_m < (1.0 - 0.4) / 32.0
            and alpha * r_hi < eps_m * b_test / (2.0 * m_cell)
            and drift < 0.4 * eps_m * b_test
            and extra_exp <= delta_b
            and 3.0 / math.ceil(18.0 / delta_b) + delta_b / 3.0 + delta_b / 4.0
            <= delta_b
        ):
            b2_mod_ok = False
    chk.check(
        'Clause (b2): L13588(b)-(c) onset moduli (B_sub, B_low, B_fam, B_word) close drift & tolerance',
        b2_mod_ok,
    )

    # 3. Clause (c): L13591 exponent margins, C(eta), and gamma_shift(9/1000) < 1/2
    l13591_ok = True
    for eta_val in (1.0, 0.1, 0.01, 0.001):
        eps_val = eta_val / 4.0
        eps0 = eps_val / 100.0
        delta_val = eps_val / 5.0
        n_eta = math.ceil(1.0 / delta_val)
        if not (
            (3.0 + eps0) * delta_val < eps_val - 3.0 * eps0
            and abs((2.0 * eps_val + 5.0 * eps0) - 0.5125 * eta_val) < 1e-12
            and 1.0 / (n_eta + 1) <= delta_val
        ):
            l13591_ok = False
    lam_test = 10
    per_int = 9 * ((2 * lam_test + 1) ** 2) * (1 + 4 * lam_test) + 45
    chk.check(
        'Clause (c): L13591 exponent margins & explicit plane-sum constant C(eta)',
        l13591_ok
        and 2 * per_int <= 45 * ((2 * lam_test + 1) ** 2) * (1 + 4 * lam_test) + 90,
    )

    rho = 9.0 / 1000.0
    h_w8 = 136.0 / 120.0
    c_rho = h2(rho) + rho
    s_c = (h_w8 + c_rho) / (3.0 * h_w8 + c_rho)
    e1_sc = (0.5 * (1.0 + s_c) * h_w8 + 0.5 * (1.0 - s_c) * c_rho) / alpha
    e2_054 = (2.0 * 0.54 - 1.0) + (1.0 - 0.54) * (h_w8 + c_rho) / alpha
    gamma_shift_9 = max(e1_sc, e2_054)
    chk.check(
        f'Clause (c): L13591 gamma_shift(9/1000)={gamma_shift_9:.10f} in (0.49944576, 0.49944577) < 1/2',
        0.49944576 < gamma_shift_9 < 0.49944577,
    )

    # 4. Clause (d): L13611 / L13612 / L13633 exact rational exponents
    chk.check(
        'Clause (d): L13611 (5719/10000) & L13633 (5711/10000 > 7/4, 4999/10000 < 1/2)',
        Fraction(10000, 5719) > Fraction(1748557, 1000000)
        and Fraction(10000, 5711) > Fraction(7, 4)
        and Fraction(10000, 5711) > Fraction(1751006, 1000000)
        and Fraction(4999, 10000) < Fraction(1, 2)
        and Fraction(4996, 10000) < Fraction(1, 2),
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
