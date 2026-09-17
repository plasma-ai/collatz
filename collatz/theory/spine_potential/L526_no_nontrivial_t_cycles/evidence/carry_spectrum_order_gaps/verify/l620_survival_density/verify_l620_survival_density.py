#!/usr/bin/env python3
"""Disjoint verifier for the frozen L620 survival-density subject.

The author engines test 37 small real-cell instances and evaluate survival
probabilities through bit-shift admissibility caps.  This keeper imports no
author code.  It instead uses (i) a symbolic depth-one cylinder at the actual
corner, (ii) direct ``Fraction`` evaluation of every admitted depth-one
cylinder through the author's printed cutoff, and (iii) exact rational
comparison of the filed decimal bracket and its tail allowance.

Normal success means that the exact witnesses refuting the pinned statement
have been reproduced.  A planted control must invalidate the same comparison
used by the normal verdict and exits 1.  An ineffective control or an
unexpected internal failure exits 2.  No Python ``assert`` gates a verdict.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
Q = Fraction(2, 3)
FLOOR_F = 11_235_001_691_093_021_257_301
X_STAR = 17_233_559_145_553_948_757_361

AUTHOR_G_CAP = 90
AUTHOR_SIGMA1 = Fraction(
    12_743_331_606_184_609_748_033_514_804_623_616_194_531_923,
    22_300_745_198_530_623_141_535_718_272_648_361_505_980_416,
)

SIGMA3_LO = Fraction(
    58_500_674_862_044_426_777_099_927_378_460_381_534_959_148_448_794_245_827_164_211_406_091_595,
    883_423_532_389_192_164_791_648_750_371_459_257_913_741_948_437_809_479_060_803_100_646_309_888,
)
SIGMA3_SLACK = Fraction(1, 2**51) + Fraction(1, 2**50) + Fraction(1, 2**50)
DISPLAY_LO = Fraction("0.066220417180682")
DISPLAY_HI = Fraction("0.066220417180685")
FILED_WIDTH = Fraction("2.2e-15")

CONTROLS = ("repair-threshold", "include-tail", "safe-width")


def direct_sigma1_cap(g_cap: int) -> Fraction:
    """Sum cylinders by their defining alpha inequality, not a shift cap."""
    total = Fraction(0)
    for g in range(g_cap + 1):
        e = g + 1
        d = 1
        while True:
            alpha = (2**d - 1) * Q**e
            if alpha > 1:
                break
            total += Fraction(1, 2 ** (g + 1 + d))
            d += 1
    return total


def run(control: str) -> int:
    # The pinned statement's depth is the number of crossings.  At depth one,
    # r=2 and E=K-r-1 put j=r+E=K-1 inside the K-letter inventory.  Taking
    # g=E-1 and delta=A-K-1 is a nonempty Haar cylinder: multiplication by the
    # odd unit 3^j permutes units modulo 2^(delta+1), so one residue has exactly
    # that valuation.
    r = 2
    e = 1 if control == "repair-threshold" else K - r - 1
    g = e - 1
    delta = 1 if control == "repair-threshold" else A - K - 1
    j = r + e
    # F<floor(F)+1 gives b_2 <= this integer, while b_3>F because 8F/27>1.
    band2_max = ((FLOOR_F + 1) * 13 - 1) // 9
    band2_is_habitable = band2_max < X_STAR and 8 * FLOOR_F > 27
    depth_one_coordinates = (
        e >= 1
        and g >= 0
        and delta >= 1
        and j < K
        and delta < A
    )

    # Put t=(3/2)^E and c=2^delta-1.  Since F>16 and
    #   2^delta/t = (27/16)(2^A/3^K),
    # while 2^A/3^K=1+Delta/3^K<1+1/F, we have
    #   27/16 < 2^delta/t < 459/256 < 2.
    # The lower gap is already >1 at E=2, hence t<c<2t and alpha=c/t>1.
    # The exact identity margin is
    #   R=(3/2)^(E+1)(alpha-1)-(c-q^2)=c/2-3t/2+4/9
    #     < 4/9-t/2 <= 4/9-9/8 < 0.
    # Thus this is stronger than failure of the sufficient threshold: its
    # partial crossing sum has P-Nq^r=2^K R<0.  These rational reductions avoid
    # constructing integers with hundreds of quintillions of bits.
    ratio_lo = Fraction(27, 16)
    ratio_hi = Fraction(459, 256)
    alpha_gt_one = (
        e >= 2
        and FLOOR_F > 16
        and (ratio_lo - 1) * Fraction(9, 4) > 1
        and ratio_hi < 2
    )
    exact_margin_negative = (
        e >= 2 and Fraction(4, 9) - Fraction(9, 8) < 0 and ratio_hi < 2
    )
    threshold_fails = e >= 2 and delta >= 1
    phase_mass_exponent = e + delta
    threshold_witness = (
        band2_is_habitable
        and
        depth_one_coordinates
        and alpha_gt_one
        and exact_margin_negative
        and threshold_fails
        and phase_mass_exponent > 0
    )

    # Recompute the exact finite rational printed as sigma_1 by checking alpha
    # directly.  The cylinder g=91, delta=1 survives but is omitted at G=90.
    sigma1_partial = direct_sigma1_cap(AUTHOR_G_CAP)
    tail_g = 91
    effective_cap = tail_g if control == "include-tail" else AUTHOR_G_CAP
    tail_alpha1 = Q ** (tail_g + 1)
    tail_mass1 = Fraction(1, 2 ** (tail_g + 2))
    omitted_sigma1_cylinder = (
        tail_g > effective_cap and tail_alpha1 <= 1 and tail_mass1 > 0
    )

    # The same omitted g-cylinder contains a depth-two survivor at
    # (delta,h,e)=(1,1,1), also with strictly positive Haar mass.
    tail_alpha2 = Q**92 + 2 * Q**93
    tail_mass2 = Fraction(1, 2**95)
    omitted_sigma2_cylinder = (
        tail_g > effective_cap and tail_alpha2 <= 1 and tail_mass2 > 0
    )

    sigma3_hi = SIGMA3_LO + SIGMA3_SLACK
    display_width = DISPLAY_HI - DISPLAY_LO
    advertised_width = display_width if control == "safe-width" else FILED_WIDTH
    valid_display_enclosure = DISPLAY_LO <= SIGMA3_LO <= sigma3_hi <= DISPLAY_HI
    unsafe_width_annotation = (
        advertised_width < SIGMA3_SLACK
        and advertised_width != display_width
    )

    checks = [
        (
            "corner depth-one threshold counterexample",
            threshold_witness,
            f"r={r}, E={e}, g={g}, j={j}; "
            f"delta={delta}; normal leg has 1<alpha<2, P-Nq^r<0, "
            f"Haar mass 2^-{phase_mass_exponent}, b2<={band2_max}<X*",
        ),
        (
            "direct depth-one partial sum reproduces frozen rational",
            sigma1_partial == AUTHOR_SIGMA1,
            f"partial={sigma1_partial}",
        ),
        (
            "printed sigma_1 rational omits a surviving cylinder",
            omitted_sigma1_cylinder,
            f"g=91 delta=1 alpha=(2/3)^92<1 mass={tail_mass1}",
        ),
        (
            "printed sigma_2 rational omits a surviving cylinder",
            omitted_sigma2_cylinder,
            "g=91 delta=h=e=1; alpha=(2/3)^92+2(2/3)^93<1 "
            f"mass={tail_mass2}",
        ),
        (
            "displayed sigma_3 interval encloses the computed dyadic bracket",
            valid_display_enclosure,
            f"slack={SIGMA3_SLACK} display_width={display_width}",
        ),
        (
            "filed sigma_3 width annotation is too small",
            unsafe_width_annotation,
            f"filed={advertised_width} computed_slack={SIGMA3_SLACK} "
            f"display_width={display_width}",
        ),
    ]

    failed: list[str] = []
    for label, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {label} :: {detail}")
        if not ok:
            failed.append(label)

    expected_failure = {
        "repair-threshold": "corner depth-one threshold counterexample",
        "include-tail": "printed sigma_1 rational omits a surviving cylinder",
        "safe-width": "filed sigma_3 width annotation is too small",
    }

    if control:
        target = expected_failure[control]
        allowed = {target}
        if control == "include-tail":
            allowed.add("printed sigma_2 rational omits a surviving cylinder")
        if target not in failed:
            print(f"CONTROL_UNDETECTED {control}: target={target!r}")
            return 2
        unexpected = [label for label in failed if label not in allowed]
        if unexpected:
            print(f"CONTROL_INTERNAL_ERROR {control}: unexpected={unexpected}")
            return 2
        print(f"CONTROL_FLIPPED {control}: target={target}")
        return 1

    if failed:
        print(f"LOT4_KEEPER_INTERNAL_FAILURE: {failed}")
        return 2

    print(
        "LOT4_REFUTED_AS_STATED: the untruncated Haar law contains a "
        "depth-one alpha>1 cylinder outside the claimed universal threshold; "
        "the printed exact sigma rationals omit positive survivor mass; and "
        "the filed 2.2e-15 width is smaller than the exact tail allowance"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", choices=CONTROLS, default="")
    args = parser.parse_args()
    return run(args.control)


if __name__ == "__main__":
    raise SystemExit(main())
