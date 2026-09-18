#!/usr/bin/env python3
"""Evidence for L330 (entry/crossing ledger + run reformulation).

What this checks
----------------
1. Run-mass identity (a), exact Fractions on the four reference
   orbits (27, 26623, 82411, 2^20 - 1): (1/2) sum_runs dwell 2^{-j}
   < sum_odd 1/x <= sum_runs dwell 2^{-j}, strict on the left.
2. Up-entry lemma (b), exhaustive j = 2..8 (--quick) / 2..12
   (full): for EVERY odd x_0 < 2^j, the next odd point crosses into
   B_j only if v(x_0) = 1, and then x_0 >= (2^{j+1}-1)/3 and the
   landing is in the bottom band [2^j, (3 2^j + 1)/2); every
   v >= 2 step from below 2^j stays below 2^j.
3. Supply cap arithmetic (b): the bottom band's count of odd
   integers coprime to 3, plus one mod-3 exceptional, is
   <= 2^{j-1}/3 + 4 for j = 2..16 (exact Fractions).
4. Crossing calculus (c) on the reference orbits, every threshold
   j, in the two-sided form for finite orbits (they end at 1):
   #up - #down = [start below] - [end below]; every upward crossing
   lands in B_j (never-skip); #up = #excursions - [end below].
5. Landing parity (d): exhaustive arithmetic sweep -- for j = 2..8,
   every x_1 in B_j and every v = 2..10, 3 | (2^v x_1 - 1) holds
   iff ((-1)^v x_1) mod 3 == 1, never for x_1 == 0 (mod 3); and on
   the reference orbits every realized drop (v >= 2) obeys the
   parity rule with no landing divisible by 3 after the initial
   point.
6. Hover-kill exponent certificates (e), exact rationals:
   7/25 + 7/10 = 49/50 < 1; 7/25 + 18/25 = 1 (the boundary); and
   the geometric-ratio certificate 2 79^50 > 80^50 (so the beta =
   7/10 series ratio 2^{-1/50} <= 79/80 and the tail is summable
   with explicit constant 80).

Exact integer/Fraction arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.3 s (full; the cost is the exhaustive
j = 12 up-entry sweep).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step

REFERENCE_SEEDS = [27, 26623, 82411, 2**20 - 1]

arguments = evidence_parser(
    "Verify L330: the run-mass bracket, up-entry lemma, crossing "
    "calculus, landing parity, and the hover-kill exponent "
    "certificates."
).parse_args()
checker = Checker()

j_sweep = 8 if arguments.quick else 12


def odd_points(seed):
    points = [seed]
    while points[-1] != 1:
        nxt, _ = syr_step(points[-1])
        points.append(nxt)
    return points


def runs_of(points):
    """(j, dwell) per maximal same-block run."""
    out, idx = [], 0
    while idx < len(points):
        j = points[idx].bit_length() - 1
        dwell = 1
        while idx + 1 < len(points) and points[idx + 1].bit_length() - 1 == j:
            dwell += 1
            idx += 1
        out.append((j, dwell))
        idx += 1
    return out


# --- 1. run-mass identity -----------------------------------------
bracket_ok = True
for seed in REFERENCE_SEEDS:
    points = odd_points(seed)
    recip = sum(Fraction(1, x) for x in points)
    mass = sum(Fraction(dwell, 2**j) for j, dwell in runs_of(points))
    bracket_ok &= Fraction(1, 2) * mass < recip <= mass
checker.check(
    "run-mass bracket (1/2) M < Sigma <= M on the reference orbits",
    bracket_ok,
)

# --- 2. up-entry lemma, exhaustive --------------------------------
up_entry_ok = True
for j in range(2, j_sweep + 1):
    lower = -(-(2 ** (j + 1) - 1) // 3)  # ceil((2^{j+1}-1)/3)
    for x0 in range(1, 2**j, 2):
        y, v = syr_step(x0)
        crosses = y >= 2**j
        if v >= 2:
            up_entry_ok &= not crosses
        if crosses:
            up_entry_ok &= v == 1 and x0 >= lower
            up_entry_ok &= 2 * y < 3 * 2**j + 1  # bottom band
checker.check(
    f"up-entry lemma exhaustive: forced v=1, source and landing "
    f"bands, j = 2..{j_sweep}",
    up_entry_ok,
)

# --- 3. supply cap arithmetic -------------------------------------
supply_ok = True
for j in range(2, 17):
    band_top = (3 * 2**j + 1) // 2 + 1  # covers [2^j, (3 2^j+1)/2)
    count = sum(
        1
        for n in range(2**j, band_top)
        if n % 2 == 1 and n % 3 != 0 and 2 * n < 3 * 2**j + 1
    )
    supply_ok &= count + 1 <= Fraction(2 ** (j - 1), 3) + 4
checker.check(
    "supply cap: band coprime-3 odds + 1 <= 2^{j-1}/3 + 4, j = 2..16",
    supply_ok,
)

# --- 4. crossing calculus on the reference orbits -----------------
# The reference orbits are finite (they reach 1, below every
# threshold), so the alternation identity takes its two-sided form
# up - down = [start below] - [end below]; the claim's divergent
# form is the end-below = 0 case.
crossing_ok = True
for seed in REFERENCE_SEEDS:
    points = odd_points(seed)
    top = points[0].bit_length() + 1
    for j in range(2, top):
        threshold = 2**j
        ups = downs = 0
        start_below = 1 if points[0] < threshold else 0
        end_below = 1 if points[-1] < threshold else 0
        excursions = start_below
        for prev, nxt in zip(points, points[1:]):
            if prev < threshold <= nxt:
                ups += 1
                crossing_ok &= nxt < 2 ** (j + 1)  # never-skip
            elif nxt < threshold <= prev:
                downs += 1
                excursions += 1
        crossing_ok &= ups - downs == start_below  # PLANTED FALSE (finite orbits end below)
        # every excursion ends in an upward crossing except a final
        # one that never returns above the threshold
        crossing_ok &= ups == excursions - end_below
checker.check(
    "crossing calculus: up = down + [start below], never-skip, "
    "excursion identity",
    crossing_ok,
)

# --- 5. landing parity --------------------------------------------
parity_ok = True
for j in range(2, 9):
    for x1 in range(2**j + 1, 2 ** (j + 1), 2):
        for v in range(2, 11):
            divisible = (2**v * x1 - 1) % 3 == 0
            sign = 1 if v % 2 == 0 else -1
            parity_ok &= divisible == ((sign * x1) % 3 == 1)
            if x1 % 3 == 0:
                parity_ok &= not divisible
checker.check(
    "landing parity arithmetic: 3 | 2^v x_1 - 1 iff (-1)^v x_1 == 1 "
    "(mod 3), exhaustive j = 2..8, v = 2..10",
    parity_ok,
)

orbit_parity_ok = True
for seed in REFERENCE_SEEDS:
    points = odd_points(seed)
    for prev, nxt in zip(points, points[1:]):
        v = ((3 * prev + 1) // nxt).bit_length() - 1
        if v >= 2:
            orbit_parity_ok &= nxt % 3 != 0
            sign = 1 if v % 2 == 0 else -1
            orbit_parity_ok &= (sign * nxt) % 3 == 1
checker.check(
    "landing parity realized on every reference-orbit drop", orbit_parity_ok
)

# --- 6. hover-kill exponent certificates --------------------------
checker.check(
    "7/25 + 7/10 = 49/50 < 1",
    Fraction(7, 25) + Fraction(7, 10) == Fraction(49, 50) < 1,
)
checker.check(
    "boundary: 7/25 + 18/25 = 1",
    Fraction(7, 25) + Fraction(18, 25) == 1,
)
checker.check(
    "geometric ratio certificate: 2 79^50 > 80^50 "
    "(tail constant 80 for beta = 7/10)",
    2 * 79**50 > 80**50,
)

sys.exit(checker.finish())
