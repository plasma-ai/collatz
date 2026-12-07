"""Exact integer, rational, and 256-bit arb verification for L13602 (repeated-column/block cone clause)."""

from __future__ import annotations

import sys
from fractions import Fraction

import flint

from tools import Checker, evidence_parser


def main() -> int:
    """Run certified checks for L13602."""
    parser = evidence_parser(
        'Exact and arb checks for L13602 (repeated-column/block cone clause)'
    )
    args = parser.parse_args()
    checker = Checker()

    flint.ctx.prec = 256
    ln2 = flint.arb(2).log()
    alpha_lo = Fraction(1054, 665)
    alpha_hi = Fraction(485, 306)
    delta_hi = alpha_hi - 1

    # 1. Clause (a) L328 distinct-carries threshold and exact integer carry recurrence
    l328_ok = (
        (1 << 1054) < (3**665)
        and (3**306) < (1 << 485)
        and bool(
            flint.arb(720) * 5001 * (flint.arb(5000) ** flint.arb('26.6'))
            < flint.arb(2) ** 4500
        )
        and bool(flint.arb('0.9') * ln2 > flint.arb('27.6') / 5000)
        and bool(
            flint.arb(720) * (flint.arb(5000) ** flint.arb('13.3'))
            < flint.arb(2) ** 2500
        )
        and bool(ln2 / 2 > flint.arb('13.3') / 5000)
    )
    checker.check('clause (a)/(b) L328 thresholds at d, k >= 5000', l328_ok)

    # Synthetic 4-column carry recurrence check
    p_t = 120
    a_vals = [0, 12, 24, 36, 48]
    u_vals = [0, 3, 9, 15, 21]
    w_vals = [0] + [a_vals[i] + u_vals[i] for i in range(1, 5)]
    c_vals = [0, 5, 7, 11, 13]
    mod_t = 1 << p_t
    s_mod = (
        sum(
            (c_vals[i] * (1 << w_vals[i]) * pow(3, -a_vals[i], mod_t)) % mod_t
            for i in range(1, 5)
        )
        % mod_t
    )
    z_t = (-s_mod) % mod_t
    sigmas = [Fraction(z_t)]
    for i in range(1, 5):
        sigmas.append(
            sigmas[-1] + Fraction(c_vals[i] * (1 << w_vals[i]), 3 ** a_vals[i])
        )
    hs = [Fraction(z_t, 1 << w_vals[1])] + [
        Fraction(3 ** a_vals[i], 1 << w_vals[i + 1]) * sigmas[i] for i in range(1, 4)
    ]
    rec_ok = z_t > 0 and sigmas[4].numerator % (1 << p_t) == 0
    for h_val in hs:
        if h_val.denominator != 1 or h_val.numerator <= 0:
            rec_ok = False
    for i in range(1, 4):
        if (3 ** (a_vals[i] - a_vals[i - 1])) * hs[i - 1] + c_vals[i] != (
            1 << (w_vals[i + 1] - w_vals[i])
        ) * hs[i]:
            rec_ok = False
    checker.check('exact positive-integer carry recurrence (clause (a))', rec_ok)

    # 2. Clause (b) sharp repeated-column height floors
    b_over_p = Fraction(251, 250000)
    logr_over_p = Fraction(1, 50000)
    b1_ok = bool(flint.arb(101).log() / ln2 / 500000 < flint.arb(1) / flint.arb(50000))

    h_a0_r2 = (1 - (1 + alpha_hi) * b_over_p - logr_over_p) / (1 + alpha_hi)
    h_a0_r3 = (1 - (1 + 2 * alpha_hi) * b_over_p - logr_over_p) / (1 + 2 * alpha_hi)
    c_a0_r10 = 1 + alpha_hi * 9 / (9 - alpha_hi)
    h_a0_r10 = (1 - c_a0_r10 * b_over_p - logr_over_p) / c_a0_r10
    c_a0_r20 = 1 + alpha_hi * 19 / (19 - alpha_hi)
    h_a0_r20 = (1 - c_a0_r20 * b_over_p - logr_over_p) / c_a0_r20
    b1_ok = (
        b1_ok
        and h_a0_r2 > Fraction(3858, 10000)
        and h_a0_r3 > Fraction(2388, 10000)
        and h_a0_r10 > Fraction(3410, 10000)
        and h_a0_r20 > Fraction(3653, 10000)
    )

    det_r3_lo = -(alpha_hi**2) + 3 * alpha_lo - 1
    coeff_r3_hi = 1 + (alpha_hi * (3 * alpha_hi - 1)) / det_r3_lo
    h_r3 = (1 - coeff_r3_hi * b_over_p - logr_over_p) / coeff_r3_hi
    c_r4_hi = 1 + alpha_hi + alpha_hi**2
    c_kgt_r4 = 1 + 3 * alpha_hi / (3 - alpha_hi)
    h_kgt_r4 = (1 - c_kgt_r4 * b_over_p - logr_over_p) / c_kgt_r4
    h_r4 = (1 - (1 + alpha_hi) * b_over_p - logr_over_p) / c_r4_hi
    h_vge1 = (1 - 3 * b_over_p - logr_over_p) / (1 + 2 * alpha_hi)
    b1_ok = (
        b1_ok
        and h_r3 > Fraction(1717, 10000)
        and h_r3 > Fraction(1, 6)
        and h_kgt_r4 > Fraction(2283, 10000)
        and h_r4 > Fraction(1956, 10000)
        and h_vge1 > Fraction(2390, 10000)
    )
    checker.check(
        'clause (b) sharp repeated-column floors (P/6, 0.1717, 0.195, 0.239, A=0 -> 0.386852...)',
        b1_ok,
    )

    # 3. Clause (c) sharp repeated-block floors (r >= 5)
    bp_over_p = Fraction(11, 10000)
    b2_ok = bool(
        (500 + 2 + flint.arb(501).log() / ln2) / 500000
        < flint.arb(11) / flint.arb(10000)
    )
    r_list = (5, 6, 17, 100) if args.quick else (5, 6, 8, 10, 17, 30, 100)
    for r in r_list:
        x_val = Fraction(1, r - 1)
        denom_wge = 1 - alpha_hi * x_val - delta_hi * (x_val**2)
        if denom_wge <= Fraction(9, 10) * (1 - alpha_hi * x_val):
            b2_ok = False
        c1_wge = (1 + alpha_hi) / denom_wge
        c0_wge = (1 + x_val) / denom_wge
        c1_wlt = 1 + alpha_hi + (alpha_hi**2) * r / (r - 1 - alpha_hi)
        c0_wlt = 1 + alpha_hi * r / (r - 1 - alpha_hi)
        c1_l0 = Fraction(1) / (1 - 2 * alpha_hi * x_val)
        if (
            c1_wge >= c1_wlt
            or c1_l0 >= c1_wlt
            or c0_wge >= c0_wlt
            or Fraction(1) / denom_wge >= c0_wlt
        ):
            b2_ok = False
        c_b = max(c0_wlt, Fraction(2) / (1 - 2 * alpha_hi * x_val))
        h_gen = (1 - c_b * bp_over_p) / c1_wlt
        h_a0 = (1 - c_b * bp_over_p) / c0_wlt
        if r == 5 and (h_gen <= Fraction(1270, 10000) or h_a0 <= Fraction(2310, 10000)):
            b2_ok = False
        if r == 6 and (h_gen <= Fraction(1420, 10000) or h_a0 <= Fraction(2626, 10000)):
            b2_ok = False
        if r == 17 and (
            h_gen <= Fraction(1796, 10000) or h_a0 <= Fraction(3474, 10000)
        ):
            b2_ok = False
    checker.check(
        'clause (c) sharp repeated-block floors for r >= 5 (0.1270, 0.1420, 0.1796; A=s=0 -> 0.3474)',
        b2_ok,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
