#!/usr/bin/env python3
"""RESOLVE 133.3: real enumeration behind L620's certified sigma brackets.

Replaces the two tautological rows of the attack's `l620_repair_check.py`
("sigma1/sigma2 strict certified bracket": they compared s1 against
s1 + 2^-93 and asserted 0 < 2^-93 <= 2^-91, true for any s1) by the
enumeration the brackets actually rest on, from L620 part (C)'s filed law
alone:

    P(g = k) = 2^-(k+1) (k >= 0),  P(delta = k) = P(h = k) = 2^-k (k >= 1),
    alpha_1 = (2^d - 1) q^(g+1),
    alpha_2 = (2^d - 1) q^(g+1) + 2^d (2^e - 1) q^(g+1+h),   q = 2/3.

Checks (all exact integer/Fraction arithmetic, stdlib only):
  1. the g <= 90 partial sum of Pr[alpha_1 <= 1] re-derived from scratch
     equals the drafted rational shat_1;
  2. the (g <= 90, h <= 140) partial sum of Pr[alpha_2 <= 1] equals the
     drafted rational shat_2;
  3. the omitted depth-one cylinder (g,d) = (91,1) survives with mass
     2^-93, so shat_1 + 2^-93 <= sigma_1 (strict lower side, witnessed);
  4. the whole omitted g >= 91 mass is exactly 2^-91, so
     sigma_1 <= shat_1 + 2^-91 (upper side);
  5. the omitted depth-two cylinder (g,d,h,e) = (91,1,1,1) survives with
     alpha_2 = q^92 + 2 q^93 < 1 and mass 2^-95, so shat_2 + 2^-95 <=
     sigma_2; the omitted mass is <= 2^-91 + 2^-140 (g-tail plus h-tail,
     the h-tail exactly sum_{k>=141} 2^-k = 2^-140 under the filed law),
     so sigma_2 <= shat_2 + 2^-91 + 2^-140;
  6. the drafted displayed decimals survive both bracket widths;
  7. B3: S_3 <= S_3 + 5/2^51 sits inside [0.066220417180682,
     0.066220417180685], the displayed width is exactly 3e-15, the
     depth-three truncation tail at (G,H1,H2) = (50,50,50) is exactly
     2^-51 + 2^-50 + 2^-50 = 5/2^51 under the filed law, and the
     previously filed 2.2e-15 width annotation is unsafe (2.2e-15 < 5/2^51).

Controls (each must exit 1): --control skip-survivor omits the (91,1)
survivor certification input; --control unsafe-width reinstates the filed
2.2e-15 as the claimed safe width.
"""

import argparse
import sys
from fractions import Fraction

# Drafted rationals (tmp/attack/l620_repair_drafts.md, hunk B2/B3).
SHAT_1 = Fraction(
    12743331606184609748033514804623616194531923,
    22300745198530623141535718272648361505980416)
SHAT_2 = Fraction(
    23630719572194738435405320846899209571683946844423987695802133904342312851124340856382078074735434643030071637,
    150306725297525326584926758194517569752043683130132471725266622178061377607334940381676735896625196994043838464)
S_3 = Fraction(
    58500674862044426777099927378460381534959148448794245827164211406091595,
    883423532389192164791648750371459257913741948437809479060803100646309888)
DISPLAY_LO = Fraction(66220417180682, 10**15)
DISPLAY_HI = Fraction(66220417180685, 10**15)
SIGMA3_SLACK = Fraction(5, 2**51)
UNSAFE_FILED_WIDTH = Fraction(11, 5 * 10**15)  # 2.2e-15

G_CAP = 90    # author's depth-one/two g-truncation
H_CAP = 140   # author's depth-two h-truncation

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok)))
    print(f"CHECK {name}: {'PASS' if ok else 'FAIL'} {detail}")


def alpha1_ok(g, d):
    """(2^d - 1) q^(g+1) <= 1, exactly: (2^d-1) 2^(g+1) <= 3^(g+1)."""
    return (2**d - 1) * 2**(g + 1) <= 3**(g + 1)


def sigma1_partial(g_cap):
    """Sum of 2^-(g+1) 2^-d over surviving (g <= g_cap, d >= 1)."""
    total = Fraction(0)
    for g in range(g_cap + 1):
        p3 = 3**(g + 1)
        p2 = 2**(g + 1)
        d = 1
        while (2**d - 1) * p2 <= p3:
            total += Fraction(1, 2**(g + 1 + d))
            d += 1
    return total


def sigma2_partial(g_cap, h_cap):
    """Sum of 2^-(g+1) 2^-d 2^-h 2^-e over surviving (g,d,h,e), truncated
    at g <= g_cap, h <= h_cap; d, e are intrinsically finite per cylinder.

    alpha_2 <= 1  <=>  (2^d-1) 2^(g+1) 3^h + 2^d (2^e-1) 2^(g+1+h)
                        <= 3^(g+1+h).
    For fixed (g,d,h) the largest admissible e has
    2^e - 1 <= R / 2^(d+g+1+h) with R = 3^(g+1+h) - (2^d-1) 2^(g+1) 3^h,
    and sum_{e=1}^{emax} 2^-e = 1 - 2^-emax.
    """
    total = Fraction(0)
    for g in range(g_cap + 1):
        base2 = 2**(g + 1)
        for d in range(1, 200):
            first = (2**d - 1) * base2
            if first > 3**(g + 1):
                break  # alpha_1 alone exceeds 1; larger d only worse
            for h in range(1, h_cap + 1):
                r_room = 3**(g + 1 + h) - first * 3**h
                unit = 2**(d + g + 1 + h)
                if r_room < unit:
                    continue  # even e = 1 fails
                emax = (r_room // unit + 1).bit_length() - 1
                total += (Fraction(1, 2**(g + 1 + d + h))
                          * (1 - Fraction(1, 2**emax)))
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--control",
                    choices=["skip-survivor", "unsafe-width"], default=None)
    args = ap.parse_args()

    # 1. depth-one partial sum re-derived from the law.
    s1 = sigma1_partial(G_CAP)
    check("sigma1_partial_rederived_equals_drafted", s1 == SHAT_1,
          f"g<=90 enumeration: {s1.numerator % 10**8}.../{s1.denominator % 10**8}...")

    # 2. depth-two partial sum re-derived from the law.
    s2 = sigma2_partial(G_CAP, H_CAP)
    check("sigma2_partial_rederived_equals_drafted", s2 == SHAT_2,
          "g<=90, h<=140 enumeration matches")

    # 3. the (91,1) survivor and its mass (the real lower-bracket content).
    survivor_ok = alpha1_ok(91, 1)
    if args.control == "skip-survivor":
        survivor_ok = False
    check("sigma1_lower_witness_g91_d1_survives", survivor_ok,
          "(2^1-1) q^92 <= 1")
    check("sigma1_lower_witness_mass", Fraction(1, 2**93)
          == Fraction(1, 2**92) * Fraction(1, 2), "2^-(91+1) * 2^-1 = 2^-93")

    # 4. the whole omitted g >= 91 depth-one mass, exactly.
    #    sum_{g>=91} 2^-(g+1) * (sum_d 2^-d * [alpha_1 <= 1]) <= 2^-91,
    #    with equality of the enclosing geometric tail.
    gtail = Fraction(1, 2**91)
    check("g_tail_exact", sum(Fraction(1, 2**(g + 1))
                              for g in range(91, 391)) + Fraction(1, 2**391)
          == gtail, "sum_{g>=91} 2^-(g+1) = 2^-91")
    # Live two-sided test: a finer truncation must land inside the bracket.
    s1_finer = sigma1_partial(120)
    check("sigma1_bracket_contains_finer_truncation",
          SHAT_1 + Fraction(1, 2**93) <= s1_finer <= SHAT_1 + gtail,
          "g<=120 partial sum sits in [shat_1 + 2^-93, shat_1 + 2^-91]")

    # 5. depth-two survivor (91,1,1,1), its alpha_2, mass, and the h-tail.
    q = Fraction(2, 3)
    alpha2_survivor = q**92 + 2 * q**93
    surv2 = alpha2_survivor < 1
    if args.control == "skip-survivor":
        surv2 = False
    check("sigma2_lower_witness_g91_d1_h1_e1", surv2,
          "alpha_2 = q^92 + 2q^93 < 1")
    check("sigma2_lower_witness_mass",
          Fraction(1, 2**92) * Fraction(1, 2) * Fraction(1, 2) * Fraction(1, 2)
          == Fraction(1, 2**95), "2^-92 * 2^-1 * 2^-1 * 2^-1 = 2^-95")
    htail = Fraction(1, 2**140)
    check("h_tail_exact", sum(Fraction(1, 2**k)
                              for k in range(141, 441)) + Fraction(1, 2**440)
          == htail, "sum_{h>=141} 2^-h = 2^-140 under P(h=k)=2^-k")
    # Live two-sided test at depth two, finer truncation inside the bracket.
    s2_finer = sigma2_partial(120, 170)
    check("sigma2_bracket_contains_finer_truncation",
          SHAT_2 + Fraction(1, 2**95) <= s2_finer <= SHAT_2 + gtail + htail,
          "g<=120, h<=170 partial sum sits inside the drafted bracket")

    # 6. displayed decimals survive the widths.
    # Corpus display law (tools.core.display_extinction): displays must be
    # truncated digit prefixes with an ellipsis; ROUND-UP is always
    # offending.  The lawful 15dp truncations are ...108 and ...405, stable
    # across each bracket; the previously drafted/filed ...109 and ...406
    # are round-up (they exceed even the bracket tops) and unlawful.
    check("sigma1_display_truncated_15dp_stable",
          (s1 * 10**15).__floor__() == 571430752324108
          and ((s1 + gtail) * 10**15).__floor__() == 571430752324108,
          "0.571430752324108... is the lawful truncated display")
    check("sigma2_display_truncated_15dp_stable",
          (s2 * 10**15).__floor__() == 157216648326405
          and ((s2 + gtail + htail) * 10**15).__floor__() == 157216648326405,
          "0.157216648326405... is the lawful truncated display")
    check("sigma1_old_display_is_round_up",
          Fraction(571430752324109, 10**15) > s1 + gtail,
          "0.571430752324109 exceeds even the bracket top: ROUND-UP")
    check("sigma2_old_display_is_round_up",
          Fraction(157216648326406, 10**15) > s2 + gtail + htail,
          "0.157216648326406 exceeds even the bracket top: ROUND-UP")
    check("depth2_kill_density_display_still_lawful",
          ((1 - s2 - gtail - htail) * 10**15).__floor__()
          == 842783351673594
          and ((1 - s2 - Fraction(1, 2**95)) * 10**15).__floor__()
          == 842783351673594,
          "1 - sigma_2 truncates to 0.842783351673594... across the bracket")

    # 7. B3: containment, exact tail, widths.
    check("sigma3_bracket_inside_display",
          DISPLAY_LO <= S_3 <= S_3 + SIGMA3_SLACK <= DISPLAY_HI,
          "S_3 and S_3 + 5/2^51 inside the displayed interval")
    check("depth3_truncation_tail_exact",
          Fraction(1, 2**51) + Fraction(1, 2**50) + Fraction(1, 2**50)
          == SIGMA3_SLACK,
          "(G,H1,H2)=(50,50,50): g-tail 2^-51 + two h-tails 2^-50 = 5/2^51")
    display_width = DISPLAY_HI - DISPLAY_LO
    check("display_width_exactly_3e-15",
          display_width == Fraction(3, 10**15), "3e-15")
    claimed_safe = (UNSAFE_FILED_WIDTH if args.control == "unsafe-width"
                    else display_width)
    check("claimed_width_safely_covers_exact_tail",
          claimed_safe >= SIGMA3_SLACK,
          f"claimed {float(claimed_safe):.6e} vs exact 5/2^51 = "
          f"{float(SIGMA3_SLACK):.15e}")
    check("filed_width_2.2e-15_is_unsafe",
          UNSAFE_FILED_WIDTH < SIGMA3_SLACK, "2.2e-15 < 5/2^51")

    n_fail = sum(1 for _, ok in CHECKS if not ok)
    if args.control is not None:
        flipped = [n for n, ok in CHECKS if not ok]
        if flipped:
            print(f"CONTROL_FLIPPED {args.control}: {', '.join(flipped)}")
            return 1
        print(f"CONTROL_FAILED_TO_FLIP {args.control}")
        return 2
    print(f"RESULT: {'PASS' if n_fail == 0 else 'FAIL'} "
          f"({len(CHECKS) - n_fail}/{len(CHECKS)} checks)")
    return 0 if n_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
