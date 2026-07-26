#!/usr/bin/env python3
"""Evidence for L327 (occupancy criterion + capacity + exact residual).

What this checks
----------------
1. Capacity count, exhaustive: for every j <= 16 (--quick) / 20
   (full), the exact count of odd integers coprime to 3 in
   [2^j, 2^{j+1}) is <= 2^j/3 + 2 (integer comparison
   3 * count <= 2^j + 6), and the count is Theta(2^j): also
   >= 2^j/3 - 2.
2. Occupancy on the four reference orbits (27, 26623, 82411,
   2^20 - 1): values pairwise distinct; V_j <= 2^j/3 + 3 for every
   block, and V_j <= 2^j/3 + 2 for every block not containing the
   first odd point (the mod-3 lemma feeds this: at most one odd
   point divisible by 3).
3. Criterion (a) arithmetic on the reference orbits: the exact
   Fraction inequality sum_p 1/x_p <= sum_{j<j0} V_j 2^{-j}
   + sum_{j>=j0} a_j at j0 = 4 with a_j = V_j/2^j (the tautological
   instance -- checks the bracket split used in the proof).
4. Enemy-profile arithmetic (clause (c) examples, profile level):
   V_j = ceil(2^j/j) is within capacity for all 3 <= j <= 400 and
   its partial occupancy sums sum_{3<=j<=J} V_j/2^j stay above the
   rational harmonic sum sum_{3<=j<=J} 1/j minus 1/2 on a grid of J
   (non-summability at the harmonic rate), exact Fractions; and the
   sparse profile (V_j = floor(2^j/4) on j a power of 2, else 0) is
   within capacity with unbounded partial sums.
5. Localization density floor: for every modulus q <= 24, every
   residue r mod q, and every 5 <= j <= 14, the exact count of
   integers in [2^j, 2^{j+1}) congruent to r mod q is
   >= 2^j/q - 1 (integer comparison q * count >= 2^j - q): a
   nonempty allowed class set leaves Theta(2^j) admissible
   integers in every block.

Exact integer/Fraction arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.2 s (full; the cost is the exhaustive
j = 20 capacity count).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step

REFERENCE_SEEDS = [27, 26623, 82411, 2**20 - 1]

arguments = evidence_parser(
    "Verify L327: capacity counts, orbit occupancy within capacity, "
    "the criterion bracket, enemy-profile arithmetic, and the "
    "localization density floor."
).parse_args()
checker = Checker()

j_capacity = 16 if arguments.quick else 20

# --- 1. capacity count, exhaustive -------------------------------
capacity_ok = floor_ok = True
for j in range(0, j_capacity + 1):
    count = sum(
        1 for n in range(2**j, 2 ** (j + 1)) if n % 2 == 1 and n % 3 != 0
    )
    capacity_ok &= 3 * count <= 2**j + 6
    floor_ok &= 3 * count >= 2**j - 6
checker.check(
    f"coprime-3 odd count per block <= 2^j/3 + 2, j <= {j_capacity}",
    capacity_ok,
)
checker.check(
    f"coprime-3 odd count per block >= 2^j/3 - 2, j <= {j_capacity}",
    floor_ok,
)


def syracuse_odd_points(x):
    points = [x]
    while points[-1] != 1:
        nxt, _ = syr_step(points[-1])
        points.append(nxt)
    return points


def occupancy(points):
    v = {}
    for x in points:
        v[x.bit_length() - 1] = v.get(x.bit_length() - 1, 0) + 1
    return v


# --- 2. occupancy within capacity on the reference orbits --------
occupancy_ok = True
for seed in REFERENCE_SEEDS:
    points = syracuse_odd_points(seed)
    if len(set(points)) != len(points):
        occupancy_ok = False
        continue
    first_block = points[0].bit_length() - 1
    multiples = [x for x in points if x % 3 == 0]
    occupancy_ok &= len(multiples) <= 1 and all(x == points[0] for x in multiples)
    for j, v_j in occupancy(points).items():
        bound = 2**j + 9 if j == first_block else 2**j + 6
        occupancy_ok &= 3 * v_j <= bound
checker.check(
    "reference orbits: V_j <= 2^j/3 + 3 (+2 away from the first-odd "
    "block), distinct values, <= one 3-multiple (the first point)",
    occupancy_ok,
)

# --- 3. criterion bracket on the reference orbits ----------------
bracket_ok = True
j0 = 4
for seed in REFERENCE_SEEDS:
    points = syracuse_odd_points(seed)
    v = occupancy(points)
    reciprocal_sum = sum(Fraction(1, x) for x in points)
    low_part = sum(Fraction(v_j, 2**j) for j, v_j in v.items() if j < j0)
    high_part = sum(Fraction(v_j, 2**j) for j, v_j in v.items() if j >= j0)
    bracket_ok &= reciprocal_sum <= low_part + high_part
checker.check(
    "criterion split sum 1/x_p <= sum_(j<j0) V_j 2^-j + sum_(j>=j0) a_j "
    "(a_j = V_j/2^j), exact on reference orbits",
    bracket_ok,
)

# --- 4. enemy-profile arithmetic ---------------------------------
profile_ok = True
partial = Fraction(0)
harmonic = Fraction(0)
for j in range(3, 401):
    v_j = -((-(2**j)) // j)  # ceil(2^j / j)
    profile_ok &= 3 * v_j <= 2**j + 9
    partial += Fraction(v_j, 2**j)
    harmonic += Fraction(1, j)
    if j in (50, 100, 200, 400):
        profile_ok &= partial >= harmonic - Fraction(1, 2)
checker.check(
    "enemy profile V_j = ceil(2^j/j): within capacity for "
    "3 <= j <= 400, partial sums >= (harmonic tail sum) - 1/2 "
    "(non-summable at the harmonic rate)",
    profile_ok,
)
sparse_ok = True
sparse_partial = Fraction(0)
for exponent in range(2, 10):
    j = 2**exponent
    v_j = 2**j // 4
    sparse_ok &= 3 * v_j <= 2**j + 6
    sparse_partial += Fraction(v_j, 2**j)
sparse_ok &= sparse_partial >= 2  # 8 scales x 1/4 each, unbounded in J
checker.check(
    "sparse enemy profile (quarter occupancy on j = 2^t only): "
    "within capacity, partial sums grow without bound",
    sparse_ok,
)

# --- 5. localization density floor -------------------------------
density_ok = True
for q in range(1, 25):
    for r in range(q):
        for j in range(5, 15):
            count = len(range(2**j + ((r - 2**j) % q), 2 ** (j + 1), q))
            density_ok &= q * count >= 2**j - q
checker.check(
    "density floor: every residue class mod q <= 24 has >= 2^j/q - 1 "
    "members in every block j in [5, 14]",
    density_ok,
)

sys.exit(checker.finish())
