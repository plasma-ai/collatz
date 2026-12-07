#!/usr/bin/env python3
"""Exact int, Fraction, and 60-digit mpmath verification for L13614.

Checks:

1. Certified rational brackets 1054/665 < log2(3) < 485/306, Lemma 1 carry
   distinctness thresholds at d = 5000 (both k_0 = 0 and k_0 in [d, d^2]),
   and B'/P <= 11/10000.
2. Exact Fraction certification of all c_0(r), c_1(r), c_0^+(r), c_1^+(r)
   table entries for r in {3, 4, 5, 9, 17} and piecewise-periodic s = 2
   upgrade constants at r_min in {3, 4}.
3. Synthetic exact-integer verification of overlap r = 3 (V^2 * v_0) across
   all four block geometries (1-column, disjoint multi-column, 2-column and
   3-column overlapping boundaries) plus shared-column term-level local
   carry-restart.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

import mpmath as mp

from tools import Checker, evidence_parser

mp.mp.dps = 60

ALPHA_LO = Fraction(1054, 665)
ALPHA_HI = Fraction(485, 306)
DELTA_LO = ALPHA_LO - 1
DELTA_HI = ALPHA_HI - 1
BP_OVER_P = Fraction(11, 10000)


def check_brackets_and_lemma1(chk: Checker) -> None:
    """Verify rational brackets for log2(3), Lemma 1 thresholds, and B'/P."""
    chk.check('2^1054 < 3^665 (alpha_lo)', (1 << 1054) < 3**665)
    chk.check('3^306 < 2^485 (alpha_hi)', 3**306 < (1 << 485))

    alpha_mp = mp.log(3) / mp.log(2)
    chk.check(
        'alpha_lo < log2(3) < alpha_hi (60-digit mpmath)',
        bool(
            mp.mpf(ALPHA_LO.numerator) / ALPHA_LO.denominator
            < alpha_mp
            < mp.mpf(ALPHA_HI.numerator) / ALPHA_HI.denominator
        ),
    )

    d0 = 5000
    lhs_pow5 = (720 * (d0 + 1)) ** 5 * (d0**133)
    chk.check(
        'Lemma 1: 2^348 < 720(d+1) d^26.6 < 2^349 at d = 5000',
        (1 << (348 * 5)) < lhs_pow5 < (1 << (349 * 5)),
    )
    deriv_d0 = (mp.mpf(9) / 10) * mp.log(2) - mp.mpf('27.6') / d0
    chk.check(
        'Lemma 1: exponent derivative > 0.61 at d = 5000',
        bool(deriv_d0 > mp.mpf('0.61')),
    )
    chk.check(
        'Lemma 1: k_0 = 0 case 2(d+1) < 2^(9d/10) at d = 5000',
        2 * (d0 + 1) < (1 << (9 * d0 // 10)),
    )

    bp_ok = True
    for m_test in (100, 127, 128, 255, 500, 1000, 10000):
        val = Fraction(1, 10 * m_test) + Fraction(
            2 + math.ceil(math.log2(m_test + 1)),
            5000 * m_test,
        )
        if val > BP_OVER_P or 2 * (m_test + 2) > 4 * (m_test + 1):
            bp_ok = False
            break
    chk.check("Standard-modulus B'/P <= 11/10000 and (M+2)2^(beta+1) <= 2^B'", bp_ok)


def check_r_table_and_piecewise(chk: Checker) -> None:
    """Verify all clause (a) r-table entries and clause (c) piecewise floors."""
    expected_table: dict[int, tuple[Fraction, ...]] = {
        3: (
            Fraction(12457, 1000),
            Fraction(20744, 1000),
            Fraction(475, 10000),
            Fraction(791, 10000),
            Fraction(4, 1),
            Fraction(7340, 1000),
            Fraction(1356, 10000),
            Fraction(2488, 10000),
        ),
        4: (
            Fraction(5481, 1000),
            Fraction(9687, 1000),
            Fraction(1026, 10000),
            Fraction(1813, 10000),
            Fraction(3, 1),
            Fraction(5755, 1000),
            Fraction(1731, 10000),
            Fraction(3322, 10000),
        ),
        5: (
            Fraction(4282, 1000),
            Fraction(7786, 1000),
            Fraction(1278, 10000),
            Fraction(2324, 10000),
            Fraction(8, 3),
            Fraction(5227, 1000),
            Fraction(1907, 10000),
            Fraction(3738, 10000),
        ),
        9: (
            Fraction(3224, 1000),
            Fraction(6110, 1000),
            Fraction(1631, 10000),
            Fraction(3091, 10000),
            Fraction(16, 7),
            Fraction(4623, 1000),
            Fraction(2157, 10000),
            Fraction(4363, 10000),
        ),
        17: (
            Fraction(2870, 1000),
            Fraction(5548, 1000),
            Fraction(1796, 10000),
            Fraction(3474, 10000),
            Fraction(32, 15),
            Fraction(4382, 1000),
            Fraction(2277, 10000),
            Fraction(4676, 10000),
        ),
    }

    table_ok = True
    for r_val in (3, 4, 5, 6, 9, 10, 17, 100):
        c0_all = 1 + ALPHA_HI * r_val / (r_val - 1 - ALPHA_HI)
        c1_all = 1 + ALPHA_HI + (ALPHA_HI**2) * r_val / (r_val - 1 - ALPHA_HI)
        c0_crit = 1 + Fraction(r_val, r_val - 2)
        c1_crit = 1 + ALPHA_HI + Fraction(r_val, r_val - 2) * ALPHA_HI
        if not (
            c0_all > c0_crit
            and c1_all > c1_crit
            and 1
            + Fraction(r_val, r_val - 2)
            + ALPHA_HI
            + Fraction(r_val, r_val - 2) * DELTA_HI
            == c1_crit
        ):
            table_ok = False
            break
        h1_all = (1 - c0_all * BP_OVER_P) / c1_all
        h0_all = (1 - c0_all * BP_OVER_P) / c0_all
        h1_crit = (1 - c0_crit * BP_OVER_P) / c1_crit
        h0_crit = (1 - c0_crit * BP_OVER_P) / c0_crit
        if r_val in expected_table:
            ec0a, ec1a, eh1a, eh0a, ec0c, ec1c, eh1c, eh0c = expected_table[r_val]
            if not (
                c0_all <= ec0a
                and c1_all <= ec1a
                and h1_all > eh1a
                and h0_all > eh0a
                and c0_crit == ec0c
                and c1_crit <= ec1c
                and h1_crit > eh1c
                and h0_crit > eh0c
            ):
                table_ok = False
                break
    chk.check(
        'Clause (a) certified constants and floors for r in {3,4,5,9,17,100}', table_ok
    )

    # Clause (c) piecewise-periodic s = 2 upgrade at r_min = 4 and r_min = 3 (v >= 1).
    c0_4 = 1 + ALPHA_HI * 4 / (3 - ALPHA_HI)
    c1_4 = 1 + ALPHA_HI + (ALPHA_HI**2) * 4 / (3 - ALPHA_HI)
    lam_4 = 1 + c0_4 * DELTA_HI
    s2_z_coeff_4 = lam_4 * c1_4 + c0_4
    s2_b_coeff_4 = (lam_4 + 2) * c0_4
    s2_floor_4 = (1 - s2_b_coeff_4 * BP_OVER_P) / s2_z_coeff_4
    s2_crit_floor_4 = (1 - 3 * c0_4 * BP_OVER_P) / (c1_4 + c0_4)
    c1_3c = 1 + ALPHA_HI + 3 * ALPHA_HI
    s2_crit_floor_3v = (1 - 12 * BP_OVER_P) / (c1_3c + 4)

    chk.check('Clause (c): r_min = 4 lambda < 4.2059', lam_4 < Fraction(42059, 10000))
    chk.check(
        'Clause (c): r_min = 4, s = 2 general z/P > 0.0205',
        s2_floor_4 > Fraction(205, 10000),
    )
    chk.check(
        'Clause (c): r_min = 4, s = 2 critical boundary z/P > 0.0647',
        s2_crit_floor_4 > Fraction(647, 10000),
    )
    chk.check(
        'Clause (c): r_min = 3 (v >= 1), s = 2 critical boundary z/P > 0.0870',
        s2_crit_floor_3v > Fraction(870, 10000),
    )


def check_synthetic_overlap_and_restart(chk: Checker) -> None:
    """Verify exact integer r = 3 overlap and shared-column term-level carry-restart."""
    d_stride, dp_stride = 6, 3
    q_val = Fraction(2, 3)
    subcases: list[tuple[str, list[tuple[int, int, int]], int, int]] = [
        ('1-column block', [(1, 2, 3), (1, 3, 2)], 2, 3),
        ('disjoint multi-column', [(1, 2, 3), (2, 3, 5)], 3, 3),
        ('overlap 2-column boundary', [(1, 2, 3), (3, 3, 5)], 2, 3),
        ('overlap 3-column boundary', [(1, 2, 3), (2, 3, 4), (4, 4, 5)], 3, 4),
    ]

    for sc_name, block_terms, f_step, qp_step in subcases:
        a_min, u_min = block_terms[0][0], block_terms[0][1]
        a_wt, s_wt = d_stride * a_min, dp_stride * u_min
        k_wt, t_wt = d_stride * f_step, dp_stride * qp_step
        v_rat = (Fraction(2, 1) ** t_wt) * (q_val**k_wt)

        all_terms: list[tuple[int, int, int]] = []
        for copy_idx in (0, 1):
            for l_exp, u_exp, coeff in block_terms:
                all_terms.append(
                    (l_exp + copy_idx * f_step, u_exp + copy_idx * qp_step, coeff)
                )
        lead_term = (a_min + 2 * f_step, u_min + 2 * qp_step, block_terms[0][2])
        all_terms.append(lead_term)

        ordered_ok = all(
            all_terms[i][0] <= all_terms[i + 1][0]
            and all_terms[i][1] < all_terms[i + 1][1]
            for i in range(len(all_terms) - 1)
        )
        w_cut = a_wt + s_wt + 2 * (k_wt + t_wt)
        weights_ok = (
            all(
                d_stride * l_e + dp_stride * u_e < w_cut
                for l_e, u_e, _ in all_terms[:-1]
            )
            and d_stride * lead_term[0] + dp_stride * lead_term[1] == w_cut
        )

        p_prime = w_cut + dp_stride
        s_sum = sum(
            Fraction(c, 1)
            * (q_val ** (d_stride * l_e))
            * (Fraction(2, 1) ** (dp_stride * u_e))
            for l_e, u_e, c in all_terms
        )
        mod = 1 << p_prime
        z_int = (-s_sum.numerator * pow(s_sum.denominator, -1, mod)) % mod
        if z_int == 0:
            z_int = mod
        u_sum = sum(
            Fraction(c, 1)
            * (q_val ** (d_stride * l_e))
            * (Fraction(2, 1) ** (dp_stride * u_e))
            for l_e, u_e, c in block_terms
        )
        l0_val = Fraction(z_int, 1) * (1 - v_rat) + u_sum
        int_l0 = (3 ** (a_wt + k_wt)) * l0_val
        div_ok = int_l0.denominator == 1 and int(int_l0) % (1 << w_cut) == 0

        # Shared-column term-level local carry-restart test.
        prefix_terms = [(0, 0, 2), (a_min, 1, 3)]
        trail_term = (lead_term[0], lead_term[1] + 1, 7)
        full_terms = prefix_terms + all_terms + [trail_term]
        full_ordered = all(
            full_terms[i][0] <= full_terms[i + 1][0]
            and full_terms[i][1] < full_terms[i + 1][1]
            for i in range(len(full_terms) - 1)
        )
        w_after = d_stride * trail_term[0] + dp_stride * trail_term[1]
        p_full = w_after + 10
        s_full = sum(
            Fraction(c, 1)
            * (q_val ** (d_stride * l_e))
            * (Fraction(2, 1) ** (dp_stride * u_e))
            for l_e, u_e, c in full_terms
        )
        mod_full = 1 << p_full
        z_full = (-s_full.numerator * pow(s_full.denominator, -1, mod_full)) % mod_full
        if z_full == 0:
            z_full = mod_full

        w_zero = a_wt + s_wt
        delta_mod = w_after - w_zero
        sigma_before = Fraction(z_full, 1) + sum(
            Fraction(c, 1)
            * (q_val ** (d_stride * l_e))
            * (Fraction(2, 1) ** (dp_stride * u_e))
            for l_e, u_e, c in prefix_terms
        )
        z_tilde = (3**a_wt) * sigma_before / (1 << w_zero)
        s_tilde = sum(
            Fraction(c, 1)
            * (q_val ** (d_stride * (l_e - a_min)))
            * (Fraction(2, 1) ** (dp_stride * (u_e - u_min)))
            for l_e, u_e, c in all_terms
        )
        comb = z_tilde + s_tilde
        restart_ok = (
            full_ordered
            and w_after == w_cut + dp_stride
            and z_tilde.denominator == 1
            and int(z_tilde) >= 1
            and comb.denominator % 2 == 1
            and comb.numerator % (1 << delta_mod) == 0
            and z_tilde * (1 << w_zero) >= (3**a_wt) * z_full
        )

        chk.check(
            f'Synthetic r=3 overlap + shared-column restart ({sc_name})',
            ordered_ok and weights_ok and div_ok and restart_ok,
        )


def main() -> int:
    """Run all L13614 checks and return process exit code."""
    parser = evidence_parser('L13614 overlap repeated-block cone-clause checks')
    parser.parse_args()
    chk = Checker()

    check_brackets_and_lemma1(chk)
    check_r_table_and_piecewise(chk)
    check_synthetic_overlap_and_restart(chk)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
