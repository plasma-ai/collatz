#!/usr/bin/env python3
"""RESOLVE 133.3: the honest composition-forcing check for clause 2'.

Certifies, in exact integer arithmetic, the corrected form of the CONVERGE
SS8 composition argument:

  Under the collapse-universality replacement clause, with the HONEST
  trivial charge M_r(x) per exceptional start (I_x <= M_r(x); the I_x <= 1
  charge is lawful only under collapse, which is exactly what fails on E_r)
  and the bar's own decay normalisation |R_r| (not |X_r|), both clause-3
  routes still force E_r = emptyset at every band r >= r_2:

  - outright kill: the composed bound is (interval count) + sum_{E_r} M_r(x)
    with M_r(x) >= 1, so certifying N_r = 0 needs E_r empty;
  - decay: the allowance C*Theta^r*|R_r| with Theta < 1/46 and
    |R_r| = sum_x M_r(x) <= |X_r| * 2^(A-2r) is certified below 2^(-9e19)
    at r = r_2 (and decreasing in r), so any single exceptional start's
    charge >= 1 overshoots it.

  Load-bearing input: a_r <= A - 2r (each crossing block spends s_nu >= 1
  ones and d_nu >= 1 excess halvings -- the page's own C proof).  The
  planted control drops that refinement (M_r <= 2^A only, section D's lossy
  bound) and the forcing check must then FAIL and exit 1: without the
  block-length input the allowance's certified upper bound exceeds 1.

Also certifies the band-headroom arithmetic (CONVERGE SS8): the kill band
may be chosen anywhere in [r_2, floor(K/3.5937)] and still cover every
lambda the bar admits.

Constants are the corner cell's own, from the mcld_program page; every
check is an exact integer/Fraction comparison.  Exit 0 iff all checks pass.
"""

import argparse
import sys
from fractions import Fraction

# Corner cell (mcld_program.md / L620 statement block).
A = 325919355854421968365
K = 205632218873398596256
TWO_A_MINUS_K_PAGE = 446206492835445340474
R2_PAGE = 55775811604430667560
HALF_K_PAGE = 102816109436699298128
LIVE_MINIMA = 2999134612042387894158  # the door index's live odd minima
LAMBDA_CAP = Fraction(35937, 10000)   # section L's one-bit cap 3.5937

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok)))
    print(f"CHECK {name}: {'PASS' if ok else 'FAIL'} {detail}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--control", choices=["lossy-M"], default=None)
    args = ap.parse_args()

    # -- constants reproduce the page --------------------------------------
    two_a_minus_k = 2 * A - K
    check("2A_minus_K_matches_page", two_a_minus_k == TWO_A_MINUS_K_PAGE,
          f"{two_a_minus_k}")
    r2 = -((-two_a_minus_k) // 8)  # ceil
    check("r2_matches_page", r2 == R2_PAGE, f"{r2}")
    check("half_K_matches_page", K // 2 == HALF_K_PAGE, f"{K // 2}")
    h_bands = A - K
    check("H_bands_matches_page", h_bands == 120287136981023372109,
          f"{h_bands}")

    # -- certified rational bounds on log2(46) -----------------------------
    # 46^q >= 2^p  <=>  log2(46) >= p/q.  q = 100000 gives five decimals.
    q = 100000
    pow46 = pow(46, q)
    lo_p = 552356   # 5.52356
    hi_p = 552357   # 5.52357
    check("log2_46_lower_bound", pow46 >= 1 << lo_p,
          f"log2(46) >= {lo_p}/{q}")
    check("log2_46_upper_bound", pow46 < 1 << hi_p,
          f"log2(46) < {hi_p}/{q}")

    # -- the decay-route allowance at r = r_2 -------------------------------
    # allowance <= Theta^r |R_r| < 46^{-r2} * |X_r| * 2^{a_r},
    # a_r <= A - 2*r2 honestly; the control uses the lossy a_r <= A.
    if args.control == "lossy-M":
        ar_bound = A          # section D's M_r <= 2^A, no block-length input
    else:
        ar_bound = A - 2 * r2  # the page's own C-proof refinement
    # |X_r| <= LIVE_MINIMA < 2^72.
    check("live_minima_below_2_72", LIVE_MINIMA < 1 << 72, "|X_r| < 2^72")
    # Need: r2*log2(46) > ar_bound + 72 + margin, margin = 9e19 bits.
    margin = 9 * 10**19 if args.control is None else 0
    lhs = r2 * lo_p              # r2*log2(46) >= lhs/q, certified
    rhs = (ar_bound + 72 + margin) * q
    forcing = lhs > rhs
    check("decay_allowance_below_2_minus_9e19" if args.control is None
          else "decay_allowance_below_1",
          forcing,
          f"r2*log2(46) >= {lhs}/{q} vs (a_r+72+margin)*1 = {rhs}/{q}")
    # The exponent -r*log2(46) + (A-2r) + 72 is decreasing in r (prose:
    # its r-derivative is -(log2 46 + 2) < 0); certify the far end of the
    # band range directly as a live second point.
    r_max_early = (K * LAMBDA_CAP.denominator) // LAMBDA_CAP.numerator
    if args.control is None:
        check("decay_allowance_below_2_minus_9e19_at_r_max",
              r_max_early * lo_p > (A - 2 * r_max_early + 72 + margin) * q,
              "the forcing holds across the whole band range [r_2, r_max]")

    # -- CONVERGE's variant (charge 1, normalise |X_r|), for the record ----
    # allowance <= 46^{-r2} * |X_r|: certified below 2^{-(3.04e20)}.
    var_margin = 304 * 10**18
    check("converge_variant_allowance_also_below_1",
          r2 * lo_p > (72 + var_margin) * q,
          "the SS8 reading's allowance is also << 1; both force E_r = empty")

    # Kill route (prose, no check row): the composed bound is
    # (interval count on X_r \ E_r) + sum_{E_r} M_r(x) with
    # M_r(x) = binom(a_r, k_r) >= 1 on admissible cells, so certifying
    # N_r = 0 through it forces E_r = empty with no arithmetic to test.

    # -- band headroom (SS8) -------------------------------------------------
    # r_max = floor(K / 3.5937); a kill at band r covers lambda <= K/r,
    # so every r in [r_2, r_max] covers the bar's whole admitted range.
    r_max = r_max_early
    check("r_max_value", r_max == 57220196141413750801, f"{r_max}")
    check("r_max_covers_lambda_cap",
          Fraction(K, r_max) >= LAMBDA_CAP,
          f"K/r_max = {float(Fraction(K, r_max)):.19f} >= 3.5937")
    check("r_max_plus_one_does_not",
          Fraction(K, r_max + 1) < LAMBDA_CAP,
          "r_max is the largest covering band")
    n_bands = r_max - r2 + 1
    check("headroom_band_count", n_bands == 1444384536983083242,
          f"{n_bands} valid kill bands (~1.44e18)")
    ratio = Fraction(r_max, r2)
    check("headroom_ratio_brackets",
          Fraction(102589, 100000) < ratio < Fraction(102590, 100000),
          f"r_max/r_2 = {float(ratio):.8f} (+2.589..%)")
    kr2 = Fraction(K, r2)
    check("K_over_r2_page_decimal",
          Fraction(3686763, 1000000) < kr2 < Fraction(3686764, 1000000),
          f"K/r_2 = {float(kr2):.8f} (page: 3.686763...)")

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
