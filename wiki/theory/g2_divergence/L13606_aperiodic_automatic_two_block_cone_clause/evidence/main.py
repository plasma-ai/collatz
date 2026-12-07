"""Evidence for L13606: aperiodic automatic two-block cone-clause floors."""

from __future__ import annotations

import math
from fractions import Fraction

from tools import Checker, evidence_parser

ALPHA_LO = Fraction(1054, 665)
ALPHA_HI = Fraction(485, 306)
DELTA_LO = ALPHA_LO - 1
DELTA_HI = ALPHA_HI - 1


def check_table_certification(chk: Checker, quick: bool) -> None:
    """Certify Case 1 and Case 2 (v >= 1 and v < 1) across all r >= r_min."""
    chk.check(
        'rational brackets 2^1054 < 3^665 and 3^306 < 2^485',
        (1 << 1054) < 3**665 and 3**306 < (1 << 485),
    )

    r_cap = 400 if quick else 2000
    specs = [
        ('Thue-Morse', 3, 6, 0, 1, 25, 15),
        ('Period-Doubling', 6, 12, 1, 1, 49, 29),
        ('Regular Paperfolding', 6, 10, 1, 2, 160, 81),
    ]
    table_checks = {
        'Thue-Morse': (
            Fraction(1675, 100),
            Fraction(2845, 100),
            Fraction(345, 10000),
            Fraction(586, 10000),
            Fraction(8505, 100),
            Fraction(13580, 100),
            Fraction(67, 10000),
            Fraction(107, 10000),
        ),
        'Period-Doubling': (
            Fraction(1276, 100),
            Fraction(2121, 100),
            Fraction(465, 10000),
            Fraction(773, 10000),
            Fraction(6386, 100),
            Fraction(10222, 100),
            Fraction(91, 10000),
            Fraction(146, 10000),
        ),
        'Regular Paperfolding': (
            Fraction(12944, 100),
            Fraction(20814, 100),
            Fraction(41, 10000),
            Fraction(66, 10000),
            Fraction(37928, 100),
            Fraction(60215, 100),
            Fraction(10, 10000),
            Fraction(16, 10000),
        ),
    }

    err_std = Fraction(129, 125000)
    for name, d_c, o_c, eps_o, m1, r_min_all, r_min_crit in specs:
        worst_all_c0 = Fraction(0)
        worst_all_c1 = Fraction(0)
        worst_crit_c0 = Fraction(0)
        worst_crit_c1 = Fraction(0)
        pos_ok = True
        for r in range(r_min_crit, r_cap + 1):
            k0 = 0
            while o_c * (1 << (k0 + 2)) - eps_o <= r - 1:
                k0 += 1
            if not (
                o_c * (1 << (k0 + 1)) - eps_o <= r - 1 < o_c * (1 << (k0 + 2)) - eps_o
            ):
                pos_ok = False
            for j in (k0, k0 + 1):
                oj = o_c * (1 << j) - eps_o
                dj = d_c * (1 << j) - 1
                gamma2 = (
                    ALPHA_HI + (dj + 1) * (ALPHA_HI + Fraction(DELTA_HI, r - 2))
                ) / (r - 2)
                mu_crit = (oj - dj - 2) * ALPHA_LO
                if gamma2 >= 1 or mu_crit <= 0:
                    pos_ok = False
                c0_c2 = (1 + Fraction(dj + 1, r - 2)) / (1 - gamma2)
                c1_c2 = (1 + ALPHA_HI) / (1 - gamma2)
                worst_crit_c0 = max(worst_crit_c0, c0_c2, 1 + (ALPHA_HI * r) / mu_crit)
                worst_crit_c1 = max(
                    worst_crit_c1, c1_c2, 1 + ALPHA_HI + (ALPHA_HI**2 * r) / mu_crit
                )

                if r >= r_min_all:
                    gamma2_lt = (
                        ALPHA_HI * (dj + 2) + Fraction(m1, m1 + 1) * DELTA_HI
                    ) / (r - 2)
                    mu_all = oj - ALPHA_HI * (dj + 2)
                    if gamma2_lt >= 1 or mu_all <= 0:
                        pos_ok = False
                    c0_c2_lt = Fraction(1) / (1 - gamma2_lt)
                    c1_c2_lt = (1 + ALPHA_HI) / (1 - gamma2_lt)
                    worst_all_c0 = max(
                        worst_all_c0, c0_c2, c0_c2_lt, 1 + (ALPHA_HI * r) / mu_all
                    )
                    worst_all_c1 = max(
                        worst_all_c1,
                        c1_c2,
                        c1_c2_lt,
                        1 + ALPHA_HI + (ALPHA_HI**2 * r) / mu_all,
                    )

        r0 = r_cap + 1
        g2_tail = (
            ALPHA_HI
            + (Fraction(d_c, o_c) * r0) * (ALPHA_HI + Fraction(DELTA_HI, r0 - 2))
        ) / (r0 - 2)
        g2_lt_tail = (
            ALPHA_HI * (Fraction(d_c, o_c) * r0 + 1) + Fraction(m1, m1 + 1) * DELTA_HI
        ) / (r0 - 2)
        mu_crit_tail = (
            Fraction(o_c - d_c, 4 * o_c) - Fraction(1 + eps_o, r0)
        ) * ALPHA_LO
        mu_all_tail = (o_c - ALPHA_HI * d_c) / (4 * o_c) - Fraction(
            eps_o + ALPHA_HI, r0
        )
        if g2_tail >= 1 or g2_lt_tail >= 1 or mu_crit_tail <= 0 or mu_all_tail <= 0:
            pos_ok = False

        c0_c2_tail = (1 + Fraction(d_c, o_c) * Fraction(r0, r0 - 2)) / (1 - g2_tail)
        c1_c2_tail = (1 + ALPHA_HI) / (1 - g2_tail)
        c0_c2_lt_tail = Fraction(1) / (1 - g2_lt_tail)
        c1_c2_lt_tail = (1 + ALPHA_HI) / (1 - g2_lt_tail)

        c0_crit_uni = max(worst_crit_c0, c0_c2_tail, 1 + ALPHA_HI / mu_crit_tail)
        c1_crit_uni = max(
            worst_crit_c1, c1_c2_tail, 1 + ALPHA_HI + (ALPHA_HI**2) / mu_crit_tail
        )
        c0_all_uni = max(
            worst_all_c0, c0_c2_tail, c0_c2_lt_tail, 1 + ALPHA_HI / mu_all_tail
        )
        c1_all_uni = max(
            worst_all_c1,
            c1_c2_tail,
            c1_c2_lt_tail,
            1 + ALPHA_HI + (ALPHA_HI**2) / mu_all_tail,
        )

        zp_crit_gen = (1 - c0_crit_uni * err_std) / c1_crit_uni
        zp_crit_a0 = (1 - c0_crit_uni * err_std) / c0_crit_uni
        zp_all_gen = (1 - c0_all_uni * err_std) / c1_all_uni
        zp_all_a0 = (1 - c0_all_uni * err_std) / c0_all_uni

        chk.check(
            f'{name}: all gamma_2 < 1 and mu > 0 on [{r_min_crit}, {r_cap}] + tail',
            pos_ok,
        )
        if not quick:
            tc0c, tc1c, tgc, tac, tc0a, tc1a, tga, taa = table_checks[name]
            chk.check(
                f'{name}: v>=1 table entries certified for all r >= {r_min_crit}',
                c0_crit_uni <= tc0c
                and c1_crit_uni <= tc1c
                and zp_crit_gen > tgc
                and zp_crit_a0 > tac,
            )
            chk.check(
                f'{name}: all-v table entries certified for all r >= {r_min_all}',
                c0_all_uni <= tc0a
                and c1_all_uni <= tc1a
                and zp_all_gen > tga
                and zp_all_a0 > taa,
            )
        else:
            chk.check(
                f'{name}: positive standard-modulus z/P floors in quick range',
                zp_crit_gen > 0 and zp_crit_a0 > 0 and zp_all_gen > 0 and zp_all_a0 > 0,
            )


def check_lambda_and_synthetic_cone(chk: Checker) -> None:
    """Check error-term Lambda(r) bounds and synthetic Thue-Morse two-block cone candidate."""
    err_ok = True
    for m_test in (100, 126, 127, 159, 255, 511, 1000, 10000):
        val = Fraction(1, 10 * m_test) + Fraction(
            2 * math.ceil(math.log2(m_test + 2)) + 2, 5000 * m_test
        )
        r_hi = m_test + 2
        if not (
            val <= Fraction(129, 125000)
            and Fraction(r_hi - 1, 4) + 4 < Fraction(r_hi, 4) + 6
            and Fraction(r_hi, 12) + 6 < Fraction(r_hi, 4) + 6
            and Fraction(r_hi, 5) + 5 < Fraction(r_hi, 4) + 6
            and Fraction(r_hi, 4) + 6 < m_test + 2
        ):
            err_ok = False
    chk.check(
        'standard error bound <= 129/125000 and Lambda(r) = log_2(r/4 + 6) < log_2(M + 2)',
        err_ok,
    )

    # Synthetic 26-block critical-density Thue-Morse cone candidate for P' > W and P' < W.
    k_b, t_b, a_b, s_b, r_b = 5, 3, 4, 2, 26
    lam_b = k_b + t_b
    v_b = Fraction(1 << lam_b, 3**k_b)
    u0 = Fraction(3 * (1 << (a_b + s_b)), 3 ** (a_b + 1)) + Fraction(
        5 * (1 << (a_b + s_b + 2)), 3 ** (a_b + k_b)
    )
    u1 = Fraction(7 * (1 << (a_b + s_b)), 3 ** (a_b + 2)) + Fraction(
        2 * (1 << (a_b + s_b + 3)), 3 ** (a_b + k_b)
    )
    tm_b = [(-1) ** (bin(m).count('1')) for m in range(r_b - 1)]
    w_b = a_b + s_b + (r_b - 1) * lam_b

    synth_ok = u0 != u1
    for p_test in (w_b + 10, w_b - 5):
        s_val = sum((u0 if fm == 1 else u1) * (v_b**m) for m, fm in enumerate(tm_b))
        mod_b = 1 << p_test
        z_b = (-s_val.numerator * pow(s_val.denominator, -1, mod_b)) % mod_b or mod_b
        u0_hat = (u0 * (3 ** (a_b + k_b))) / (1 << (a_b + s_b))
        u1_hat = (u1 * (3 ** (a_b + k_b))) / (1 << (a_b + s_b))
        if u0_hat.denominator != 1 or u1_hat.denominator != 1:
            synth_ok = False
        q_r = (1 << (a_b + s_b)) * (int(u0_hat) - int(u1_hat)) * (3**k_b - (1 << lam_b))
        p_r = -(3**k_b) * (
            2 * (3**a_b) * (3**k_b - (1 << lam_b)) * z_b
            + (1 << (a_b + s_b)) * (int(u0_hat) + int(u1_hat))
        )
        nonzero_hit = False
        for j in (1, 2):
            oj = 6 << j
            dj = (3 << j) - 1
            fk = sum(tm_b[m] * (v_b**m) for m in range(1 << j))
            pj_v = fk * (1 - 2 * (v_b ** (2 << j)))
            aj_v = 1 + (v_b ** (1 << j))
            ij_val = (3 ** (k_b * dj)) * (q_r * pj_v - p_r * aj_v)
            if ij_val.denominator != 1:
                synth_ok = False
            ij_int = int(ij_val)
            exp_req = min(p_test, a_b + s_b + oj * lam_b)
            if ij_int % (1 << exp_req) != 0:
                synth_ok = False
            if ij_int != 0:
                nonzero_hit = True
        if not nonzero_hit:
            synth_ok = False
    chk.check(
        "synthetic critical-density TM two-block cone check (P' > W and P' < W)",
        synth_ok,
    )


def main() -> int:
    """Run all L13606 verification checks."""
    args = evidence_parser(
        'L13606 aperiodic automatic two-block cone-clause floors'
    ).parse_args()
    chk = Checker()
    check_table_certification(chk, args.quick)
    check_lambda_and_synthetic_cone(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
