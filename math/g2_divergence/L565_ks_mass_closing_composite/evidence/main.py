#!/usr/bin/env python3
"""Evidence for L565 (the KS-mass composite's convergence arithmetic).

The financing caps are NAMED HYPOTHESES here. Their source rows now
stand separately as L536--L539 at tier 0; this leg does not
re-certify them. What this leg certifies is that the
composite's arithmetic is airtight GIVEN them -- every display the
claim's charge routes quote, in exact rational arithmetic.

What this checks
----------------
1. Threshold comparison: 0.6637 j > 0.6309 j + 1 for every j >= 40
   (exact rationals; the display constants of Theta_eps(j) vs
   r(j) + 1), so every beyond-threshold non-dipping window clears
   the far-band cap's gap condition in the certificate range.
2. Primary (ST) route: the termwise bound
   (0.664 j + 1)/j^3 <= 0.665/j^2 (integer cross-multiplication,
   valid for j >= 1000) plus the telescoping bracket
   1/j^2 <= 1/((j-1) j) give route mass over j >= 2311 strictly
   below 665/(1000 * 2310) < 1/2000, closed form, exact.
3. Down-window leg, all large j: with cap 2^j/j^4, level mass
   (0.664 j + 1)/j^4 over j > 100000 is < 10^{-9} via the cube
   bracket 1/j^3 <= 3/((j-1) j (j+1)) (verified termwise) and its
   telescoped closed form.
4. Analytic up-window tail: with the ~2^{0.9502 j} law, level mass
   <= (0.664 j + 1) 2^{-0.0498 j}; certified via
   2^{-0.0498} <= 2^{-1/21} <= 97/100 (integer certificate
   2 * 97^21 >= 100^21) and a geometric ratio bound q = 98/100
   from j = 100001 on: the tail is < 10^{-800} (exact bracket).
5. ST-free route: charge 2 L*(j) - 1 per run times chain factor
   <= 0.66 j + 1 gives level mass <= (2 L*(j) - 1)(0.66 j + 1)/j^4
   on the j^4 caps; via 2 L*(j) - 1 <= (4/3)(j+1) + 4 (L343) the
   termwise bound 89/(100 j^2) holds for all j >= 2311 (integer
   cross-multiplication over the whole certificate range), so the
   route mass telescopes below 89/(100 * 2310) < 1/100. (Against
   the j^3 cap the same charge is exactly marginal -- the harmonic
   comparison is displayed, not summed.)
6. Below-threshold constant: with the distinct-values bound
   N_j <= 2^{j-1}, the added mass sum_{j<2311} (0.664 j + 1)/2 is
   a finite constant, computed exactly (< 10^6).

Exact integer/Fraction arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.3 s (--quick and full identical; the cost is the
integer termwise scans over the certificate range).
"""

import sys
from pathlib import Path
from fractions import Fraction

from tools import Checker, evidence_parser

arguments = evidence_parser(
    "Verify L565's composition arithmetic: threshold comparison, "
    "both charge routes' summability on the named cap shapes, the "
    "analytic tail's geometric domination, and the below-threshold "
    "constant -- caps as named hypotheses, arithmetic exact."
).parse_args()
checker = Checker()


# ---- relocated registry targets -------------------------------------------------
MATH_ROOT = Path(__file__).resolve().parents[3]
RELOCATED_TARGETS = [
    ("g2_divergence/div/L536_corridor_entrance_band_package/_index.md", "L536", "L358", "[map: T"),
    ("g2_divergence/div/L537_corridor_middle_band_wedge_kill/_index.md", "L537", "L382", "[map: T"),
    ("g2_divergence/div/L538_far_band_window_cap/_index.md", "L538", "L383", "[map: T"),
    ("g2_divergence/L539_chain_suffix_visit_cap/_index.md", "L539", "L390", "[map: T"),
]


def relocated_target_ok(relative_path, live_id, source_id, map_fragment):
    target = MATH_ROOT / relative_path
    if not target.is_file():
        return False
    text = target.read_text()
    return (
        f"id: {live_id}\n" in text
        and "status: proved\n" in text
        and "tier: 0\n" in text
        and source_id in text
        and map_fragment in text
    )


checker.check(
    "live relocation targets L358/L382/L383/L390 -> L536/L537/L538/L539",
    all(relocated_target_ok(*target) for target in RELOCATED_TARGETS),
)

CHARGE = Fraction(664, 1000)  # the 0.664 j display coefficient
J_PIN = 2311  # the conservative wedge-kill threshold variant
J_CERT = 100000  # far-band exact-certificate ceiling


def l_star(j):
    return -((-2 * (j + 1)) // 3) + 1


# ---- 1. threshold comparison --------------------------------------------------
theta, r_coef = Fraction(6637, 10000), Fraction(6309, 10000)
comparison_ok = all(theta * j > r_coef * j + 1 for j in range(40, 200)) and (
    (theta - r_coef) * 40 > 0
)
# closed form: (theta - r_coef) j > 1 iff j > 10000/328, so j >= 31;
# verify the crossover exactly and the claim's j >= 40 margin
crossover_ok = (theta - r_coef) * 31 > 1 and not (theta - r_coef) * 30 > 1
checker.check("threshold display 0.6637j > 0.6309j + 1 for j >= 40", comparison_ok)
checker.check("crossover exactly at j = 31 (margin below 40)", crossover_ok)


# ---- 2. primary route over the certificate range ------------------------------
# termwise: (664 j + 1000)/(1000 j^3) <= 665/(1000 j^2) iff j >= 1000
primary_termwise_ok = all(
    (664 * j + 1000) * j <= 665 * j * j for j in (1000, J_PIN, J_CERT)
) and not (664 * 999 + 1000) * 999 <= 665 * 999 * 999
# square bracket: 1/j^2 <= 1/((j-1) j), telescoping to 1/(J-1) from J on
primary_bound = Fraction(665, 1000) * Fraction(1, J_PIN - 1)
checker.check("primary termwise bound (0.664j+1)/j^3 <= 0.665/j^2, j >= 1000", primary_termwise_ok)
checker.check("primary (ST) route mass from j = 2311 < 1/2000", primary_bound < Fraction(1, 2000))

# ---- 3. down-window leg past the certificate range ----------------------------
# telescoping bracket: sum_{j>J} (c j + 1)/j^4 <= sum_{j>J} (c + 1)/j^3
# <= (c+1) sum_{j>J} 1/((j-2)(j-1)j) * something -- use the crude exact
# bracket 1/j^3 <= 1/((j-1) j (j+1) ) * 3 is false; instead bound by
# integral-free telescoping: 1/j^3 <= (1/2)(1/((j-1)j) - 1/(j(j+1)))
# * 3 -- verified termwise below on a sample, then summed in closed form.
def cube_bracket_ok(j):
    lhs = Fraction(1, j**3)
    rhs = Fraction(3, 2) * (Fraction(1, (j - 1) * j) - Fraction(1, j * (j + 1)))
    return lhs <= rhs


bracket_ok = all(cube_bracket_ok(j) for j in range(2, 500))
# closed form: 3/2 * (1/((j-1)j) - 1/(j(j+1))) = 3 / ((j-1) j (j+1)) >= 1/j^3
checker.check("telescoping cube bracket 1/j^3 <= 3/((j-1)j(j+1))", bracket_ok)
down_tail = (CHARGE + Fraction(1, J_CERT)) * Fraction(3, 2) * Fraction(
    1, J_CERT * (J_CERT + 1)
)
checker.check("down-window tail past 100000 < 10^{-9}", down_tail < Fraction(1, 10**9))

# ---- 4. analytic up-window tail ------------------------------------------------
# 2^{-0.0498} <= 2^{-1/21} since 0.0498 > 1/21; 2^{-1/21} <= 97/100 iff
# 2 * 97^21 >= 100^21 (integer certificate)
exp_ok = Fraction(498, 10000) > Fraction(1, 21)
cert_ok = 2 * 97**21 >= 100**21
checker.check("exponent bound 0.0498 > 1/21", exp_ok)
checker.check("integer certificate 2 * 97^21 >= 100^21 (2^{-1/21} <= 97/100)", cert_ok)
x = Fraction(97, 100)
j0 = J_CERT + 1
term0 = (CHARGE * j0 + 1) * x**j0
# ratio (charge growth times x) < 98/100 for all j >= j0
q = Fraction(98, 100)
ratio_ok = (CHARGE * (j0 + 1) + 1) * x <= q * (CHARGE * j0 + 1)
checker.check("analytic tail ratio bound q = 98/100 at the tail head", ratio_ok)
up_tail = term0 / (1 - q)
checker.check("analytic up-window tail < 10^{-800}", up_tail < Fraction(1, 10**800))

# ---- 5. ST-free route -----------------------------------------------------------
# termwise over the whole certificate range and beyond, integers only:
# (2 L*(j) - 1)(66 j + 100) * 100 j^2 <= 89 j^4 * 100  <=>
# (2 L*(j) - 1)(66 j + 100) <= 89 j^2  (division by 100 j^2 exact here)
st_free_termwise_ok = all(
    (2 * l_star(j) - 1) * (66 * j + 100) <= 89 * j * j
    for j in range(J_PIN, J_CERT + 1)
) and all(
    (2 * l_star(j) - 1) * (66 * j + 100) <= 89 * j * j
    for j in (10**6, 10**7, 10**8)  # margin grows; spot checks beyond
)
st_free_bound = Fraction(89, 100) * Fraction(1, J_PIN - 1)
checker.check(
    "ST-free termwise bound (2L*-1)(0.66j+1)/j^4 <= 0.89/j^2 on [2311, 100000]",
    st_free_termwise_ok,
)
checker.check("ST-free route mass on the j^4 caps < 1/100", st_free_bound < Fraction(1, 100))
# the marginal display: against the j^3 cap the ST-free charge gives
# ~ c/j, the harmonic shape -- displayed as marginal, never summed
marginal_ok = all(
    Fraction(2 * l_star(j) - 1) * (Fraction(66, 100) * j + 1) / Fraction(j) ** 3
    > Fraction(1, 2 * j)
    for j in (J_PIN, 10000, J_CERT)
)
checker.check("j^3-cap marginality display (harmonic shape)", marginal_ok)

# ---- 6. below-threshold constant -------------------------------------------------
below = sum((CHARGE * j + 1) / Fraction(2) for j in range(2, J_PIN))
checker.check("below-threshold added mass a finite constant < 10^6", below < 10**6)

sys.exit(checker.finish())
