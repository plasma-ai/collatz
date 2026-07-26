#!/usr/bin/env python3
"""Evidence for L326 (the mod-3 sieved packing cap).

What this checks
----------------
1. Scale closed forms: m_i (coprime-3 odds from 1) obeys the
   even/odd closed form and m_i >= 3i+1; m'_i (coprime-3 odds from
   41) obeys its closed form and m'_i >= 3i+40 -- exhaustive to
   10^4 terms (--quick) / 10^5 terms (full).
2. Certification inventory: the e-bracket e < 2232105163/821145600
   (recomputed from the factorial sum + tail), e^{1/3} < 1396/1000,
   (10/9)(1396/1000) < 1552/1000, e^{3/40} < 1078/1000 (and the
   recorded failure of the looser 1079/1000 for the display),
   ln(10/9) <= 461/4374 with (18/5)(461/4374 + 1/3) < 1581/1000,
   40 (135/136)^9 (1000/1078) >= 347/10 -- all exact integer
   cross-multiplications -- plus the LOWER brackets the cap legs
   consume: e_lo (factorial sum to 12) <= e and
   5389/5000 <= e^{3/40} (one integer comparison against e_lo^3).
3. Global cap, ninth-power exact form, on the extremal packing
   itself: for every k on a grid to 10^4 (every k <= 200 plus the
   grid; --quick caps at 2000), the exact Fraction product
   (10/9) prod_{i<k}(1 + 1/(3 m_i)) satisfies
   product^9 <= (10/9)^9 e_lo^3 (3k-2) with e_lo the rational
   LOWER e-bracket -- passing against the lower bracket verifies
   the true e-inequality with genuine margin, not merely up to
   the upper bracket's slack.
4. Peak-law count bound: O_max(M) <= (M-32)/3 for every odd M in
   [41, 3*10^4] ( --quick 10^4 ), where O_max counts odds in
   [41, M] coprime to 3 plus one possible 3-multiple.
5. Extremal minima, exact: unsieved >= 41 doubling price 1266;
   sieved 6247 (one 3-multiple) and 6676 (none); minimal
   dividend-2 peaks 2571 (unsieved) and 18775 (sieved); and the
   1266-value sieved dividend cap: exact Fraction product
   <= 1687/1000 (the computed value is 1.67637...).
6. Window form on the sieved extremal packing: for O on a grid,
   the exact product Q(O) satisfies the ninth-power window
   inequality Q^9 <= (136/135)^9 (5389/5000) ((3O+37)/40), using
   the certified LOWER bracket 5389/5000 <= e^{3/40} (note
   (e^{1/120})^9 = e^{3/40}) -- sharper than the stated
   e^{3/40} form.
7. In-vivo can-fail leg: the climb prefix of the Syracuse orbit of
   26623 (odd points until the first value < 41) has 109 odd
   points, all >= 41, at most one divisible by 3, and its exact
   dividend obeys the window cap's ninth-power form (again against
   the lower bracket).

Exact integer/Fraction arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~1 s (full; the cost is the 10^5-term
scale sweep and the denser cap grids).
"""

import sys
from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser, syr_step

arguments = evidence_parser(
    "Verify L326: sieved packing cap constants, extremal packing "
    "minima, peak-law count bound, and the in-vivo window check."
).parse_args()
checker = Checker()

scale_terms = 10**4 if arguments.quick else 10**5
grid_cap = 2000 if arguments.quick else 10**4
peak_cap = 10**4 if arguments.quick else 3 * 10**4

# The certified rational e-brackets: E_LO is the partial factorial
# sum to 12 (strictly below e); E_HI adds the tail bound
# sum_{n>=13} 1/n! < 1/(12! * 12).
E_LO = sum(Fraction(1, factorial(n)) for n in range(13))
E_HI = E_LO + Fraction(1, factorial(12) * 12)


def coprime3_odds(start):
    m = start
    while True:
        if m % 3:
            yield m
        m += 2


# --- 1. scale closed forms ---------------------------------------
scale_ok = prime_ok = True
for i, m in zip(range(scale_terms), coprime3_odds(1)):
    expected = 3 * i + 1 if i % 2 == 0 else 3 * i + 2
    scale_ok &= m == expected and m >= 3 * i + 1
for i, m in zip(range(scale_terms), coprime3_odds(41)):
    expected = 3 * i + 41 if i % 2 == 0 else 3 * i + 40
    prime_ok &= m == expected and m >= 3 * i + 40
checker.check(
    f"scale closed forms m_i / m'_i hold for {scale_terms} terms",
    scale_ok and prime_ok,
)

# --- 2. certification inventory ----------------------------------
checker.check(
    "e-bracket matches the recorded rational 2232105163/821145600",
    E_HI == Fraction(2232105163, 821145600),
)
checker.check("e^{1/3} < 1396/1000", E_HI < Fraction(1396, 1000) ** 3)
checker.check(
    "(10/9)(1396/1000) < 1552/1000",
    Fraction(10, 9) * Fraction(1396, 1000) < Fraction(1552, 1000),
)
checker.check("e^{3/40} < 1078/1000", E_HI**3 < Fraction(1078, 1000) ** 40)
checker.check(
    "display needs the tight bracket: 40 (135/136)^9 / (1079/1000) "
    "< 347/10 (the loose bracket fails the display)",
    40 * Fraction(135, 136) ** 9 * Fraction(1000, 1079) < Fraction(347, 10),
)
LN_10_9_HI = Fraction(1, 9) - Fraction(1, 162) + Fraction(1, 2187)
checker.check(
    "ln(10/9) alternating-series bound is the recorded 461/4374",
    LN_10_9_HI == Fraction(461, 4374),
)
checker.check(
    "(18/5)(461/4374 + 1/3) < 1581/1000",
    Fraction(18, 5) * (LN_10_9_HI + Fraction(1, 3)) < Fraction(1581, 1000),
)
checker.check(
    "40 (135/136)^9 (1000/1078) >= 347/10",
    40 * Fraction(135, 136) ** 9 * Fraction(1000, 1078) >= Fraction(347, 10),
)
checker.check(
    "lower bracket 5389/5000 <= e^{3/40} (against e_lo^3)",
    Fraction(5389, 5000) ** 40 <= E_LO**3,
)

# --- 3. global cap on the extremal packing (9th-power form) ------
grid = set(range(1, 201)) | {k for k in range(200, grid_cap + 1, 100)}
product = Fraction(10, 9)
cap_ok = True
for i, m in zip(range(max(grid)), coprime3_odds(1)):
    product *= 1 + Fraction(1, 3 * m)
    k = i + 1
    if k in grid:
        cap_ok &= product**9 <= Fraction(10, 9) ** 9 * E_LO**3 * (3 * k - 2)
checker.check(
    f"global cap 9th-power form on the extremal packing, k grid to {grid_cap}",
    cap_ok,
)

# --- 4. peak-law count bound -------------------------------------
count_ok = True
coprime_count = has_multiple = 0
for M in range(41, peak_cap + 1, 2):
    if M % 3:
        coprime_count += 1
    else:
        has_multiple = 1
    count_ok &= 3 * (coprime_count + has_multiple) <= M - 32
checker.check(
    f"peak-law count bound O_max(M) <= (M-32)/3 for odd M in [43, {peak_cap}]",
    count_ok,
)

# --- 5. extremal minima ------------------------------------------
def doubling_price(values):
    product, count = Fraction(1), 0
    for m in values:
        product *= 1 + Fraction(1, 3 * m)
        count += 1
        if product >= 2:
            return count, m
    raise AssertionError("packing never reached dividend 2")


def odds_from_41():
    m = 41
    while True:
        yield m
        m += 2


def sieved_from_41():
    yield 45  # the single admissible 3-multiple, value-minimal
    yield from coprime3_odds(41)


unsieved_count, unsieved_peak = doubling_price(odds_from_41())
sieved_count, sieved_peak = doubling_price(sieved_from_41())
no3_count, _ = doubling_price(coprime3_odds(41))
checker.check(
    "unsieved >= 41 doubling price 1266, peak 2571",
    unsieved_count == 1266 and unsieved_peak == 2571,
)
checker.check(
    "sieved doubling price 6247, peak 18775",
    sieved_count == 6247 and sieved_peak == 18775,
)
checker.check("no-3-multiple doubling price 6676", no3_count == 6676)

dividend_1266 = Fraction(1)
for _, m in zip(range(1266), sieved_from_41()):
    dividend_1266 *= 1 + Fraction(1, 3 * m)
checker.check(
    "1266 sieved values >= 41 cap at dividend <= 1687/1000 < 2",
    dividend_1266 <= Fraction(1687, 1000) and dividend_1266 < 2,
)

# --- 6. window form on the sieved extremal packing ---------------
window_grid = set(range(1, 201)) | {k for k in range(200, grid_cap + 1, 100)}
window_ok = True
product = Fraction(1)
values = sieved_from_41()
for count in range(1, max(window_grid) + 1):
    product *= 1 + Fraction(1, 3 * next(values))
    if count in window_grid:
        # Q^9 <= (136/135)^9 e^{3/40} (3O+37)/40, verified against
        # the certified LOWER bracket 5389/5000 <= e^{3/40}.
        window_ok &= product**9 <= (
            Fraction(136, 135) ** 9
            * Fraction(5389, 5000)
            * Fraction(3 * count + 37, 40)
        )
checker.check(
    f"window-form 9th-power cap on the sieved extremal packing, O grid to {grid_cap}",
    window_ok,
)

# --- 7. in-vivo can-fail leg: the 26623 climb prefix -------------
climb = [26623]
while True:
    nxt, _ = syr_step(climb[-1])
    if nxt < 41 or nxt == 1:
        break
    climb.append(nxt)
    if len(climb) > 500:
        break
multiples_of_3 = sum(1 for x in climb if x % 3 == 0)
dividend = Fraction(1)
for x in climb:
    dividend *= 1 + Fraction(1, 3 * x)
climb_count = len(climb)
checker.check(
    "26623 climb prefix: 109 odd points, all >= 41, <= one 3-multiple",
    climb_count == 109
    and all(x >= 41 for x in climb)
    and len(set(climb)) == climb_count
    and multiples_of_3 <= 1,
)
checker.check(
    "26623 climb prefix obeys the window cap (can-fail leg)",
    dividend**9
    <= Fraction(136, 135) ** 9
    * Fraction(5389, 5000)
    * Fraction(3 * climb_count + 37, 40),
)

sys.exit(checker.finish())
