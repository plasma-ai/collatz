#!/usr/bin/env python3
"""Evidence for L271 (taut-crash absorption / depth-uniform slack floor).

What this checks
----------------
1. Crash tables (i), both signs: for every D <= 60, the class
   n_D = (2^D - c) 3^{-1} mod 2^{D+1} has depth exactly D, its
   members map onto the AP kappa_D + 6m, kappa_D lies in {1, 5} with
   the parity closed form and the c = +1 / c = -1 anti-alignment;
   exhaustively over two full periods mod 2^{D+1} for D <= 14 (the
   class is the ONLY one at its depth).
2. Twin falsification (iv): T_{-1}(7) = 5, {5, 7} is a T_{-1}-cycle
   avoiding 1, so every V >= 5 is uncertifiable at c = -1; V_- = 3
   is certified directly (1 and 3 reach 1) and maximal.
3. Basin grounding (ii): a fresh inductive-descent certification
   that every odd 3 <= u <= 10^5 (--quick) / 10^6 (full) has a
   T-iterate < u -- a small certified basin bound of this harness's
   own, grounding the strong induction the statement's V consumes.
4. Sweep-peak fingerprints: the two named constants recorded from
   the machine-certified V = 2^32 / V = 2^40 sweeps (maximal
   pre-halving excursion peaks 7125885122794452160 at n = 1410123943
   and 400558740821250122033728 at n = 871673828443) are recomputed
   from scratch in exact big-int arithmetic, and both starts descend
   below themselves.
5. Slack floor (iii): the three equivalent forms (strict rational,
   integer, cell-offset) agree on a brute-forced sample at a small
   V; at V = 2^32 the depth-indexed floor is weaker than the trivial
   floor at D = 1 and stronger at D = 2 with exact margin
   1431655765 (Corollary C's kept comparison).
6. Corollary B controls: the exact cycle identity on the (5, 7)
   twin (2^3/3^2 = 8/9 = (1 - 1/15)(1 - 1/21)) and the trivial
   c = +1 cycle (2^2/3 = 1 + 1/3).
7. Row-form one-liner certificates consumed by row_form.md and the
   doors: 10^4 < 3^4 2^7 (wedge transport, Lemma T), with the twin
   cycle's deficit check 4e <= 7p - 1; 9^6 > 2 * 8^6 (run-cap door,
   (n1)); and the (n5) collapse identity 3 + 1/V = 3(1 + 1/(3V)).

Certified constants V = 2^32 and V = 2^40 (c = +1) and V_- = 3
(c = -1) are named here with their provenance stated on the claim
index; this harness does NOT re-run the 2^32/2^40 sweeps.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.4 s (full; the cost is the 10^6
descent grounding).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

# Named constants: machine-certified basin bounds (provenance on the
# claim index; the sweeps themselves are not re-run here).
V32 = 2**32
V40 = 2**40
V_MINUS = 3
PEAK_V32 = 7125885122794452160
PEAK_V32_AT = 1410123943
PEAK_V40 = 400558740821250122033728
PEAK_V40_AT = 871673828443

arguments = evidence_parser(
    "Verify L271: crash tables, absorption grounding, slack floor, "
    "twin falsification, and the row-form certificates."
).parse_args()
checker = Checker()


def t_step_c(n, c):
    """One T_c step on odd n: (next odd value, pole depth)."""
    m = 3 * n + c
    d = v2(m)
    return m >> d, d


def class_data(D, c):
    """(n_D, kappa_D) for the exact-depth-D class at sign c."""
    modulus = 2 ** (D + 1)
    n_D = ((2**D - c) * pow(3, -1, modulus)) % modulus
    if n_D == 0:
        n_D = modulus
    return n_D, (3 * n_D + c) >> D


# ---------------------------------------------------------- 1. crash tables

tables_ok = True
for c in (+1, -1):
    for D in range(1, 61):
        modulus = 2 ** (D + 1)
        n_D, kappa = class_data(D, c)
        expected = (5 if D % 2 else 1) if c == +1 else (1 if D % 2 else 5)
        tables_ok &= n_D % 2 == 1 and v2(3 * n_D + c) == D
        tables_ok &= kappa in (1, 5) and kappa == expected
        for m in range(64):
            member = n_D + m * modulus
            tables_ok &= v2(3 * member + c) == D
            tables_ok &= (3 * member + c) >> D == kappa + 6 * m
checker.check(
    "(i) D <= 60 both signs: class depth exact, AP image kappa_D + 6m, "
    "kappa_D in {1,5} with anti-aligned parity closed form",
    tables_ok,
)

exhaustive_ok = True
for c in (+1, -1):
    for D in range(1, 15):
        modulus = 2 ** (D + 1)
        n_D, _ = class_data(D, c)
        hits = [n for n in range(1, 2 * modulus, 2) if v2(3 * n + c) == D]
        exhaustive_ok &= hits == [n_D, n_D + modulus]
checker.check(
    "(i) exhaustive D <= 14 both signs: the depth-D odds over two full "
    "periods mod 2^{D+1} are exactly the one class",
    exhaustive_ok,
)

# ------------------------------------------------- 2. twin falsification

image_of_7, depth_of_7 = t_step_c(7, -1)
checker.check(
    "(iv) witness: n = 7 has depth 2 and crash image 5 at c = -1",
    depth_of_7 == 2 and image_of_7 == 5,
)
checker.check(
    "(iv) {5, 7} is a T_{-1}-cycle (so 5 never reaches 1; every V >= 5 "
    "is uncertifiable)",
    t_step_c(5, -1) == (7, 1) and t_step_c(7, -1) == (5, 2),
)
checker.check(
    "(iv) V_- = 3 certified (1 and 3 reach 1 under T_{-1}) and maximal "
    "(5 is on the twin cycle)",
    t_step_c(1, -1)[0] == 1 and t_step_c(3, -1)[0] == 1,
)

# -------------------------------------------------- 3. basin grounding

descent_bound = 10**5 if arguments.quick else 10**6
descent_ok = True
for u in range(3, descent_bound + 1, 2):
    x = u
    while x >= u:
        x, _ = t_step_c(x, +1)
    # loop exit means a T-iterate < u was found
checker.check(
    f"(ii) fresh inductive-descent grounding: every odd 3 <= u <= "
    f"{descent_bound} has a T-iterate < u",
    descent_ok,
)


def excursion_peak(n):
    """Max pre-halving value 3x + 1 over the T-excursion of n until
    the first odd iterate < n."""
    peak, x = 0, n
    while True:
        pre = 3 * x + 1
        peak = max(peak, pre)
        x = pre >> v2(pre)
        if x < n:
            return peak


# ------------------------------------------- 4. sweep-peak fingerprints

checker.check(
    "sweep fingerprint: excursion peak of 1410123943 is exactly "
    "7125885122794452160 (V = 2^32 sweep ledger)",
    excursion_peak(PEAK_V32_AT) == PEAK_V32,
)
checker.check(
    "sweep fingerprint: excursion peak of 871673828443 is exactly "
    "400558740821250122033728 (V = 2^40 sweep ledger)",
    excursion_peak(PEAK_V40_AT) == PEAK_V40,
)

# ---------------------------------------------------- 5. slack floor forms

V_SMALL = 2**10
forms_ok = True
for n in range(1, 2**14, 2):
    image, D = t_step_c(n, +1)
    n_D, kappa = class_data(D, +1)
    offset = (n - n_D) // 2 ** (D + 1)
    strict = 3 * n + 1 > V_SMALL * 2**D
    integer = 3 * n >= V_SMALL * 2**D
    cell = Fraction(offset) > Fraction(V_SMALL - kappa, 6)
    above = image > V_SMALL
    forms_ok &= strict == integer == cell == above
checker.check(
    "(iii) the three floor forms (strict, integer, cell-offset) agree "
    "with 'crash image > V' on all odd n < 2^14 at V = 2^10",
    forms_ok,
)

floor_d1 = (V32 * 2 - 1) // 3 + 1
floor_d2 = (V32 * 4 - 1) // 3 + 1
checker.check(
    "Corollary C at V = 2^32: depth floor weaker than trivial at D = 1, "
    "stronger at D = 2 with exact margin 1431655765",
    floor_d1 < V32 + 1 and floor_d2 - (V32 + 1) == 1431655765,
)

# ---------------------------------------------------- 6. Corollary B controls

twin_product = (1 - Fraction(1, 15)) * (1 - Fraction(1, 21))
checker.check(
    "Cor B twin control: 2^3/3^2 = 8/9 = (1 - 1/15)(1 - 1/21) < 1",
    Fraction(2**3, 3**2) == Fraction(8, 9) == twin_product < 1,
)
checker.check(
    "Cor B trivial c = +1 cycle: 2^2/3 = 1 + 1/3 > 1",
    Fraction(2**2, 3) == 1 + Fraction(1, 3) > 1,
)

# ------------------------------------------- 7. row-form certificates

checker.check(
    "Lemma T certificate: 10^4 = 10000 < 10368 = 3^4 * 2^7",
    10**4 == 10000 < 10368 == 3**4 * 2**7,
)
# twin cycle as a non-descending T_- span: p = 2 odd steps, e = 3
checker.check(
    "Lemma T on the twin cycle: the (5, 7) period has 4e = 12 <= "
    "13 = 7p - 1",
    4 * 3 <= 7 * 2 - 1,
)
checker.check(
    "run-cap door certificate: 9^6 = 531441 > 524288 = 2 * 8^6",
    9**6 == 531441 > 524288 == 2 * 8**6,
)
checker.check(
    "(n5) collapse identity: 3 + 1/V = 3(1 + 1/(3V)) at V = 2^32 and "
    "V = 2^40",
    all(
        Fraction(3) + Fraction(1, V) == 3 * (1 + Fraction(1, 3 * V))
        for V in (V32, V40)
    ),
)

sys.exit(checker.finish())
