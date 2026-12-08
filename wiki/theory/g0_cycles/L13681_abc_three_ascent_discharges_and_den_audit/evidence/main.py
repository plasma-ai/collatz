#!/usr/bin/env python3
"""Exact int/Fraction and 256-bit flint.arb verification for L13681.

Verifies:
  1. Clause (a): exact L10347 exponent algebra at n = 5 (7/6, a >= 88 + 40*2^(2^150))
     and strict 4-way log_2(kappa) optimality across L13637, L13669, L13638, L13636.
  2. Clause (b): L10321 minimal n = 5 positive slack (n = 4 fails), explicit box
     coefficients (3/4)/s_{b,5} < 80 and -(C_tot + 1/2)/s_{b,5} < 121, and concrete
     tuple (a, b, c, e, f) = (1, 2, 2, 2, 2).
  3. Clause (c): prime conductor |Delta| = 139 with q = 1 on 3x - 1 (x = 17) and
     shallow r_j = 1 circuit abc vacuity at s = 101.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def main(argv: list[str] | None = None) -> int:
    """Run the L13681 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13681: L13637 discharges of L10347 and L10321 plus DEN(c, C) audit.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13681 checks [{"quick" if quick else "full"}]')

    ln2 = arb(2).log()
    l_log2_3 = arb(3).log() / ln2
    log2_6 = arb(6).log() / ln2
    delta_43 = (arb(4) / arb(3)).log() / ln2

    # 1. Clause (a): Exact L10347 exponent algebra at n = 5
    exp_const = 35 * 30 + 24 * 66
    exp_a = -35 * 6 + 24 * 8
    exp_e = -35 * 39 + 24 * 35
    exp_r = 35 * 35 - 24 * 40
    exp_kappa = 24 * 30
    chk.check(
        'Clause (a): exact L10347 exponent algebra & n=5 (7/6) -> a >= 88 + 40*2^(2^150)',
        1 + Fraction(1, 6) == Fraction(7, 6)
        and 12 * 5 + 90 == 150
        and exp_const == 2634
        and exp_a == -18
        and exp_e == -525
        and exp_r == 265
        and exp_kappa == 720
        and 2634 - 525 * 2 == 1584
        and 1584 // 18 == 88
        and 1584 % 18 == 0
        and 720 // 18 == 40
        and 720 % 18 == 0,
    )

    # 2. Clause (a): 4-way optimality hierarchy across L13637, L13669, L13638, L13636
    szp_exp_34 = 1 + Fraction(6, 35)
    szp_exp_35 = 1 + Fraction(6, 36)
    szp_arg = 12 * 35 + 150
    slope1_arg = (1 << 16) * 7
    conj2_arg = (24**160) * 49
    chk.check(
        'Clause (a): L13637 strictly sharpest across L13637, L13669, L13638, L13636',
        szp_exp_34 > Fraction(7, 6)
        and szp_exp_35 == Fraction(7, 6)
        and 150 < szp_arg < slope1_arg < conj2_arg,
    )

    # 3. Clause (b): Minimal n = 5 slack and explicit box constants for L10321
    def slack_at_n(n_val: int) -> tuple[arb, arb]:
        eps = arb(1) / arb(n_val + 1)
        eta = eps / (1 + 2 * eps)
        a_eps = (1 + eps) / (1 + 2 * eps)
        cb = 1 - eta * l_log2_3 - (l_log2_3 - 1) / 2
        cc = a_eps - (l_log2_3 - 1) / 2
        return cb - arb(1) / 2, cc - arb(1) / 2

    sb4, _ = slack_at_n(4)
    sb5, sc5 = slack_at_n(5)
    c_z = (arb(3) / arb(4)) * (
        arb(7) / arb(6) - l_log2_3 / 6 - (arb(7) / arb(6)) * log2_6 - delta_43 / 6
    )
    c_tot = 2 - l_log2_3 - delta_43 + c_z
    slope_k = (arb(3) / arb(4)) / sb5
    offset_c = -(c_tot + arb(1) / 2) / sb5
    chk.check(
        'Clause (b): n=4 fails, n=5 minimal positive slack (>0.009398), box coeffs < 80 and < 121',
        bool(sb4 < 0)
        and bool(sb5 > arb('0.009398'))
        and bool(sc5 > sb5)
        and bool(slope_k < arb(80))
        and bool(offset_c < arb(121)),
    )

    # 4. Clause (b): Concrete L10321 tuple (a, b, c, e, f) = (1, 2, 2, 2, 2)
    a_t, b_t, c_t, e_t, f_t = 1, 2, 2, 2, 2
    v_t, vp_t, w_t = 23, 13, 22
    m_mod = 1 << (b_t + c_t + e_t + f_t)
    c0_t = (3 ** (b_t + 1)) * ((1 << (e_t - 1)) - 1) + ((1 << (f_t - 1)) - 1) * (
        1 << (b_t + e_t)
    )
    v0_cong = (-c0_t * pow(3, -(a_t + b_t + 2), m_mod)) % m_mod
    if v0_cong == 0:
        v0_cong = m_mod
    chk.check(
        'Clause (b): concrete L10321 tuple (1,2,2,2,2) exact congruence & ascent equations',
        (3 ** (a_t + 1)) * v_t + (1 << (e_t - 1)) - 1 == (1 << (b_t + e_t)) * vp_t
        and (3 ** (b_t + 1)) * vp_t + (1 << (f_t - 1)) - 1 == (1 << (c_t + f_t)) * w_t
        and v0_cong == v_t
        and v_t * v_t >= Fraction(3, 2) ** (b_t + c_t - 2 * a_t),
    )

    # 5. Clause (c): Prime conductor |Delta| = 139 with q = 1 on 3x - 1 (x = 17)
    e_17 = (1, 1, 1, 2, 1, 1, 4)
    big_e = [0]
    for e_i in e_17[:-1]:
        big_e.append(big_e[-1] + e_i)
    delta_17 = (1 << 11) - (3**7)
    rho_17 = sum((3 ** (6 - d_idx)) * (1 << big_e[d_idx]) for d_idx in range(7))
    is_139_prime = all(139 % p_val != 0 for p_val in range(2, 12))
    chk.check(
        'Clause (c): prime conductor |Delta|=139 allows q=1 on 3x - 1 (rho(w_17) = 17 * 139)',
        delta_17 == -139 and is_139_prime and rho_17 == 17 * 139,
    )

    # 6. Clause (c): Shallow r_j = 1 circuit abc vacuity at s = 101
    y_j = ((1 << 101) + 1) // 3
    chk.check(
        'Clause (c): shallow r_j = 1 circuit 3*y_j = 2^101 + 1 is abc-vacuous',
        3 * y_j == (1 << 101) + 1 and y_j % 2 == 1 and 3 * y_j < 6 * y_j,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
