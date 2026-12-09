#!/usr/bin/env python3
"""Exact int/Fraction and 256-bit flint.arb verification for L13680.

Verifies:
  1. Clause (b): r = 2 constant comparison (L13637 at n = 6 strictly beats
     L13653 at n = 8 by > 10^114 in log_2 C(2, 2)).
  2. Clause (a2): explicit M_c inequality 4 c ln m <= m/2 + 4 c ln(8 c) - 4 c.
  3. Clause (c1): optimal growing-m leading constant 6 ln(2 log_2 3 - 1)
     in (4.648155, 4.648156).
  4. Clause (c2) & controls: L13638 SlopeTwoExplicit G_0 = 101 non-cancellation
     witness and rational m = 2 negative control (1^20 0 1 0^13).
"""

from __future__ import annotations

import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def log2_single_bound(r: int, r_forms: int, deg: int, n_prec: int) -> int:
    """Return exact integer exponent E such that L13653 singleBound = 2^E."""
    dn = (deg + 1) * (n_prec + 1)
    lg = dn.bit_length() - 1
    return (
        ((16 * (r + r_forms + 1)) ** (3 * r + 70))
        * ((deg + 1) ** 7)
        * ((n_prec + 1) ** 6)
        * ((lg + 1) ** 7)
    )


def v2_int(val: int) -> int:
    """Return 2-adic valuation of nonzero integer val."""
    x_val = abs(val)
    return (x_val & -x_val).bit_length() - 1


def main(argv: list[str] | None = None) -> int:
    """Run the L13680 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13680: Effective L13499 few-circuit cycles and growing-m crossover.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13680 checks [{"quick" if quick else "full"}]')

    ln2 = arb(2).log()
    ln3 = arb(3).log()
    log2_3 = ln3 / ln2
    b_const = log2_3 - 1
    q_const = 1 + 2 * b_const

    # 1. Clause (b): r = 2 constant comparison (L13637 vs L13653)
    ln10 = arb(10).log()
    eps_abc = arb(1) / arb(7)
    lam_abc = (1 + 3 * eps_abc) / (1 - (1 + b_const) * eps_abc)
    eps_sub = arb(1) / arb(9)
    lam_sub = (1 + 2 * eps_sub) / (1 - (2 + b_const) * eps_sub)
    exp_sub_r2 = log2_single_bound(2, 3, 1, 8)
    log10_abc_exp = 162 * ln2 / ln10
    log10_sub_exp = arb(exp_sub_r2).log() / ln10
    chk.check(
        f'Clause (b): L13637 (n=6, 10^{float(log10_abc_exp.mid()):.2f}) beats'
        f' L13653 (n=8, 10^{float(log10_sub_exp.mid()):.2f}) by >10^114',
        bool(lam_abc < arb(2))
        and bool(lam_sub < arb(2))
        and bool(log10_sub_exp - log10_abc_exp > 114)
        and bool(arb(48766) / 1000 < log10_abc_exp)
        and bool(log10_abc_exp < arb(48767) / 1000)
        and bool(arb(163378) / 1000 < log10_sub_exp)
        and bool(log10_sub_exp < arb(163379) / 1000),
    )

    # 2. Clause (a2): explicit M_c inequality
    mc_ok = True
    c_grid = (
        (Fraction(1, 2), Fraction(1), Fraction(10))
        if quick
        else (
            Fraction(1, 10),
            Fraction(1, 2),
            Fraction(1),
            Fraction(5, 2),
            Fraction(10),
            Fraction(100),
        )
    )
    for c_val in c_grid:
        c_arb = arb(c_val.numerator) / c_val.denominator
        for m_val in (1, 2, 10, 100, 10000):
            if Fraction(m_val) == 8 * c_val:
                continue
            lhs = 4 * c_arb * arb(m_val).log()
            rhs = arb(m_val) / 2 + 4 * c_arb * (8 * c_arb).log() - 4 * c_arb
            if not bool(lhs < rhs):
                mc_ok = False
    chk.check(
        'Clause (a2): explicit M_c inequality 4 c ln m <= m/2 + 4 c ln(8 c) - 4 c',
        mc_ok,
    )

    # 3. Clause (c1): optimal growing-m leading constant 6 ln Q
    six_ln_q = 6 * q_const.log()
    chk.check(
        'Clause (c1): optimal growing-m leading constant 6 ln(2 log_2 3 - 1) in (4.648155, 4.648156)',
        bool(arb('4.648155') < six_ln_q) and bool(six_ln_q < arb('4.648156')),
    )

    # 4. Clause (c2): L13638 SlopeTwoExplicit G_0 = 101 non-cancellation witness
    g0_test = 101
    a0_test = ((1 << g0_test) + 1) // 3
    lhs_eq = 3 * a0_test + ((1 << g0_test) - 1)
    rhs_eq = 1 << (g0_test + 1)
    chk.check(
        'Clause (c2): L13638 G_0=101 non-cancellation witness 3 a_0 + (2^101 - 1) = 2^102',
        (1 << g0_test) % 3 == 2 and a0_test % 2 == 1 and lhs_eq == rhs_eq,
    )

    # 5. Rational m = 2 negative control (1^20 0 1 0^13)
    k_ctrl, n_ctrl = 20, 35
    delta_ctrl = (1 << n_ctrl) - (3 ** (k_ctrl + 1))
    pos = [*range(k_ctrl), k_ctrl + 1]
    rho_ctrl = sum(
        (3 ** (len(pos) - 1 - idx)) * (1 << p_val) for idx, p_val in enumerate(pos)
    )
    x0_ctrl = Fraction(rho_ctrl, delta_ctrl)
    v2_x0_p1 = v2_int((x0_ctrl + 1).numerator)
    chk.check(
        'Negative control: rational m=2 cycle (1^20 0 1 0^13) has K=21, d_0=20, x_0 < 2',
        delta_ctrl > 0 and x0_ctrl < 2 and v2_x0_p1 == k_ctrl,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
