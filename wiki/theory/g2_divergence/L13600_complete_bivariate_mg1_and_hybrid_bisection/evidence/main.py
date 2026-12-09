"""Exact rational and 256-bit arb verification for L13600 ((MG_1), (MG_1^term), hybrid bisection)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

import flint

from tools import Checker, evidence_parser


def exact_surplus(
    j_deg: int, d_star: Fraction, s_val: Fraction, g_val: Fraction
) -> Fraction:
    """Return exact asymptotic Siegel surplus (unknowns - equations) / m for Step 6."""
    a_val = Fraction(12, 7) * g_val
    unk = 2 * (j_deg + 1) * d_star - j_deg * (j_deg + 1) * a_val
    eq0 = min(Fraction(1), d_star + s_val)
    eq_mid = sum(
        max(Fraction(0), 1 - j * g_val - j * a_val) for j in range(1, j_deg + 1)
    )
    eq_top = max(Fraction(0), 1 - (j_deg + 1) * g_val - s_val - j_deg * a_val)
    return unk - (eq0 + eq_mid + eq_top)


def main() -> int:
    """Run certified checks for L13600."""
    parser = evidence_parser(
        'Exact and arb checks for L13600 ((MG_1) and hybrid bisection)'
    )
    args = parser.parse_args()
    m_disc = 400 if args.quick else 1000
    checker = Checker()

    flint.ctx.prec = 256
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    alpha = ln3 / ln2
    delta = alpha - 1
    alpha_hi = Fraction(485, 306)
    delta_lo = Fraction(389, 665)
    delta_hi = Fraction(179, 306)

    # 1. Clause (a) L591(A.1) Step 1 constant < 2^51
    step1_ok = (
        bool(flint.arb(3) > 4 * ln2)
        and bool(flint.arb(5) > 4 * ln3)
        and bool(1 + (flint.arb(5) / flint.arb(2)).log() + 11 * ln2 < 11)
    )
    for h_val in range(1, 200):
        ln_h = flint.arb(h_val).log()
        expr = 1 + ln_h
        a3_fmpz = expr.ceil().unique_fmpz()
        if a3_fmpz is None:
            step1_ok = False
            continue
        a3_val = int(a3_fmpz)
        if not (
            bool(flint.arb(a3_val) > flint.arb(5).log() / 2 + ln_h)
            and bool(flint.arb(a3_val) > flint.arb(h_val + 1).log())
            and bool(flint.arb(a3_val) <= 2 * (1 + ln_h / ln2))
        ):
            step1_ok = False
    c_mat_3 = (
        flint.arb('1.4')
        * (flint.arb(30) ** 6)
        * (flint.arb(3) ** flint.arb('4.5'))
        * 16
        * (1 + flint.arb(4).log())
        * 15
    )
    c_log2_root = c_mat_3 * 2 / ln2
    c_total = 4 * c_log2_root + 120
    c_mat_2 = (
        flint.arb('1.4')
        * (flint.arb(30) ** 5)
        * (flint.arb(2) ** flint.arb('4.5'))
        * 2
        / ln2
    )
    step1_ok = (
        step1_ok
        and bool(c_total < flint.arb(2) ** 51)
        and bool(c_mat_2 < flint.arb(2) ** 32)
        and bool(
            flint.arb(2) ** 51 * 14000 / (flint.arb(2) ** 80)
            < flint.arb(1) / flint.arb(10000)
        )
    )
    checker.check(
        'clause (a) L591(A.1) 4-root constant < 2^51 and threshold L >= 2^80', step1_ok
    )

    # 2. Clause (b) Step 6 exact rational surpluses across all 4 g-intervals
    d_star = Fraction(283, 500)
    sg_max = Fraction(50005, 100000)
    g_max = (sg_max - (2 * d_star - 1)) / 2
    yxl_hi = (1 - delta_lo) * Fraction(1841, 10000) - delta_lo * (2 * d_star - 1)
    step6_margins_ok = (
        g_max == Fraction(36805, 200000)
        and g_max < Fraction(1841, 10000)
        and Fraction(1841, 10000) < Fraction(231, 1250)
        and yxl_hi < Fraction(-1, 5000)
        and Fraction(12, 7) * delta_lo > 1
        and Fraction(5665, 10000) * Fraction(317, 200) + Fraction(10002, 100000) < 1
        and d_star * alpha_hi + Fraction(1, 10) < 1
    )
    checker.check(
        'Step 5/6 exact rational margins, a < s, and y x^(l_*) <= 2^(-M/5000)',
        step6_margins_ok,
    )

    intervals = (
        (4, Fraction(0), Fraction(3, 40), Fraction(47, 500)),
        (3, Fraction(3, 40), Fraction(1, 10), Fraction(18673, 140000)),
        (2, Fraction(1, 10), Fraction(41, 250), Fraction(19953, 140000)),
        (1, Fraction(41, 250), Fraction(1841, 10000), Fraction(19, 100)),
    )
    surplus_ok = True
    for j_deg, g_lo, g_hi, exp_min in intervals:
        if d_star - j_deg * Fraction(12, 7) * g_hi <= 0:
            surplus_ok = False
        cand_g = {g_lo, g_hi}
        for g_c in (
            g_max,
            (1 - d_star) - (2 * d_star - 1),
            sg_max - (1 - d_star),
            d_star / (j_deg + 1 + Fraction(12 * j_deg, 7)),
            Fraction(217, 250) / (j_deg + 2 + Fraction(12 * j_deg, 7)),
            (1 - sg_max) / (j_deg + Fraction(12 * j_deg, 7)),
        ):
            if g_lo <= g_c <= g_hi:
                cand_g.add(g_c)
        min_v = Fraction(10**9)
        for g_val in sorted(cand_g):
            s_lo = 2 * d_star - 1 + g_val
            s_hi = sg_max - g_val
            if s_lo > s_hi:
                continue
            s_zero = 1 - (j_deg + 1) * g_val - j_deg * Fraction(12, 7) * g_val
            cand_s = {s_lo, s_hi}
            for sc in (1 - d_star, s_zero):
                if s_lo <= sc <= s_hi:
                    cand_s.add(sc)
            for s_val in cand_s:
                val = exact_surplus(j_deg, d_star, s_val, g_val)
                min_v = min(min_v, val)
        if min_v != exp_min or min_v <= Fraction(1, 30):
            surplus_ok = False
    checker.check(
        'exact rational Step 6 vertex minima (47/500, 18673/140000, 19953/140000, 19/100)',
        surplus_ok,
    )

    # Discrete lattice check at m = m_disc
    d_disc = int(d_star * m_disc)
    min_disc = 10**9
    for j_deg, g_lo, g_hi, _exp_min in intervals:
        for ig in range(1, 20):
            g_val = g_lo + (g_hi - g_lo) * Fraction(ig, 20)
            s_lo = 2 * d_star - 1 + g_val
            s_hi = sg_max - g_val
            if s_lo >= s_hi:
                continue
            for frac in (Fraction(0), Fraction(1, 2), Fraction(1)):
                s_val = s_lo + frac * (s_hi - s_lo)
                l_star = math.ceil(s_val * m_disc)
                g_over_d = g_val * m_disc
                a_val = Fraction(12, 7) * g_val
                n_unk = 0
                i_los: list[int] = []
                for j in range(j_deg + 1):
                    ilo = math.ceil(j * a_val * m_disc)
                    i_los.append(ilo)
                    n_unk += 2 * max(0, d_disc - ilo + 1)
                n_eq = min(m_disc - 1, d_disc + l_star) + 1
                for j in range(1, j_deg + 1):
                    i_start = min(i_los[j], l_star + i_los[j - 1])
                    i_end = math.ceil(m_disc - j * g_over_d) - 1
                    if i_end >= i_start:
                        n_eq += i_end - i_start + 1
                i_start = l_star + i_los[j_deg]
                i_end = math.ceil(m_disc - (j_deg + 1) * g_over_d) - 1
                if i_end >= i_start:
                    n_eq += i_end - i_start + 1
                min_disc = min(min_disc, n_unk - n_eq)
    checker.check(
        f'discrete lattice surplus at m = {m_disc} (>= 0.07 m)',
        min_disc >= (7 * m_disc) // 100,
    )

    # (MG_1^term) separation & clause (c) hybrid entrances
    p_end_min = Fraction(9, 10) / alpha_hi
    sep_ok = p_end_min - Fraction(1, 2) > Fraction(66, 1000)
    checker.check('(MG_1^term) gap separation (p_end - t_1) / N > 0.066', sep_ok)

    g0_hi = 1 + 5 * delta_hi
    g1_hi = 1 + 10 * delta_hi
    c2_hi = (g1_hi * g0_hi - 1) / delta_hi
    c3_hi = (g1_hi * g1_hi - 1) / delta_hi
    c2_int = -((-c2_hi.numerator) // c2_hi.denominator)
    c3_int = -((-c3_hi.numerator) // c3_hi.denominator)
    hyb_base = (1 + 10 * delta).sqrt()
    hyb_ok = (
        c2_int == 45
        and c3_int == 79
        and bool(hyb_base > flint.arb('2.617178'))
        and bool(hyb_base < flint.arb('2.617179'))
    )
    checker.check(
        'clause (c) hybrid entrances C_2^hyb = 45, C_3^hyb = 79, base 2.617178...',
        hyb_ok,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
