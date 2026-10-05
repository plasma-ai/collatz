#!/usr/bin/env python3
"""Evidence for L325 (DIV-CLOSE setup and the equivalence package).

What this checks
----------------
1. Mod-3 lemma (b), exhaustive: for every odd seed x_0 <= 2*10^4
   (--quick) / 2*10^5 (full), along the first 40 Syracuse odd points
   the congruence x_j == (-1)^{v_{j-1}} (mod 3) holds at every step
   and no odd point with j >= 1 is divisible by 3.
2. Mod-3 lemma (b), deep: the same identity at every position of the
   full Syracuse orbits of 27, 26623, 82411, and 2^20 - 1 down to 1.
3. Identity (I1) 2^{e_p} x_p = 3^p x_0 P_p and identity (I2)
   y_p = x_0 + (1/3) sum_{j<p} 1/R_j, exact in Fractions at every
   prefix p of the four reference orbits; strict monotonicity of y_p.
4. Pointwise inequality behind the (1)<=>(2) constants:
   t - t^2/2 - (5/6)t = t(1-3t)/6 >= 0, checked exactly on the
   rational grid t = k/3000, k = 0..1000, plus the symbolic
   expansion identity 6*(t - t^2/2 - (5/6)t) = t*(1-3t) on the grid.
5. Dyadic bracket in (c)(5): on each reference orbit prefix (values
   verified pairwise distinct), the exact Fraction comparison
   sum_j V_j 2^{-(j+1)} < sum_p 1/x_p <= sum_j V_j 2^{-j}.
6. Window ledger of (e): x_k 2^N = x_{s_0} 3^{O_k} P_win exactly on
   sampled T-clock windows of the reference orbits, and every W-tame
   time in the sample obeys x_k <= x_{s_0} 2^W P_win (checked at
   W = 0, 1, 5).

The statement's (a) is structural (pigeonhole) and carries no
machine-checkable computation beyond determinism; it is not checked.

Exact integer/Fraction arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.3 s (--quick), ~1 s (full; the cost is the exhaustive
mod-3 sweep).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step

REFERENCE_SEEDS = [27, 26623, 82411, 2**20 - 1]

arguments = evidence_parser(
    "Verify L325: mod-3 lemma, renormalization identities, five-way "
    "equivalence brackets, and the W-tame window ledger."
).parse_args()
checker = Checker()

sweep_bound = 2 * 10**4 if arguments.quick else 2 * 10**5


def syracuse_odd_points(x, max_points):
    """Odd points x_0, x_1, ... and valuations v_0, v_1, ... of the
    Syracuse orbit, stopping at 1 or after max_points points."""
    points, valuations = [x], []
    while points[-1] != 1 and len(points) < max_points:
        nxt, v = syr_step(points[-1])
        points.append(nxt)
        valuations.append(v)
    return points, valuations


# -- 1. mod-3 lemma, exhaustive sweep ---------------------------------
ok = True
for x0 in range(1, sweep_bound + 1, 2):
    points, valuations = syracuse_odd_points(x0, 40)
    for j in range(1, len(points)):
        expected = 1 if valuations[j - 1] % 2 == 0 else 2
        if points[j] % 3 != expected or points[j] % 3 == 0:
            ok = False
checker.check(
    f"(b) x_j == (-1)^(v_(j-1)) mod 3, all odd x_0 <= {sweep_bound}", ok
)

# -- 2. mod-3 lemma, deep orbits --------------------------------------
ok = True
deep_orbits = {}
for seed in REFERENCE_SEEDS:
    points, valuations = syracuse_odd_points(seed, 10**6)
    deep_orbits[seed] = (points, valuations)
    if points[-1] != 1:
        ok = False
    for j in range(1, len(points)):
        expected = 1 if valuations[j - 1] % 2 == 0 else 2
        if points[j] % 3 != expected:
            ok = False
checker.check("(b) congruence at every position, four full orbits", ok)

# -- 3. identities (I1) and (I2) --------------------------------------
ok_i1, ok_i2 = True, True
for seed in REFERENCE_SEEDS:
    points, valuations = deep_orbits[seed]
    e, product, y_prev = 0, Fraction(1), Fraction(seed)
    ratio_sum = Fraction(0)
    for p in range(1, len(points)):
        e += valuations[p - 1]
        product *= 1 + Fraction(1, 3 * points[p - 1])
        r_prev = Fraction(3 ** (p - 1), 2 ** (e - valuations[p - 1]))
        ratio_sum += 1 / r_prev
        # (I1): 2^e x_p = 3^p x_0 P_p
        if Fraction(2**e * points[p]) != Fraction(3**p) * seed * product:
            ok_i1 = False
        # (I2): y_p = x_0 + (1/3) sum_{j<p} 1/R_j, strictly increasing
        y_p = Fraction(points[p] * 2**e, 3**p)
        if y_p != seed + ratio_sum / 3 or y_p <= y_prev:
            ok_i2 = False
        y_prev = y_p
checker.check("(I1) 2^(e_p) x_p = 3^p x_0 P_p, exact, four orbits", ok_i1)
checker.check("(I2) y_p = x_0 + (1/3) sum 1/R_j, increasing", ok_i2)

# -- 4. pointwise inequality for the equivalence constants ------------
ok = True
for k in range(0, 1001):
    t = Fraction(k, 3000)
    if t - t * t / 2 - Fraction(5, 6) * t != t * (1 - 3 * t) / 6:
        ok = False
    if t * (1 - 3 * t) < 0:
        ok = False
checker.check("(c) t - t^2/2 >= (5/6)t on [0, 1/3], exact grid", ok)

# -- 5. dyadic occupancy bracket --------------------------------------
ok = True
for seed in REFERENCE_SEEDS:
    points, _ = deep_orbits[seed]
    if len(set(points)) != len(points):
        ok = False
    blocks = {}
    for x in points:
        blocks[x.bit_length() - 1] = blocks.get(x.bit_length() - 1, 0) + 1
    lower = sum(Fraction(count, 2 ** (j + 1)) for j, count in blocks.items())
    upper = sum(Fraction(count, 2**j) for j, count in blocks.items())
    reciprocal = sum(Fraction(1, x) for x in points)
    if not (lower < reciprocal <= upper):
        ok = False
checker.check("(c)(5) V_j 2^-(j+1) < sum 1/x <= V_j 2^-j, exact", ok)

# -- 6. window ledger and W-tameness ----------------------------------
ok_ledger, ok_tame = True, True
for seed in REFERENCE_SEEDS:
    # T-clock trajectory (not just odd points) from the seed.
    trajectory = [seed]
    while trajectory[-1] != 1 and len(trajectory) < 3000:
        x = trajectory[-1]
        trajectory.append((3 * x + 1) // 2 if x % 2 else x // 2)
    for s0 in range(0, len(trajectory) - 1, 97):
        for k in range(s0 + 1, min(s0 + 260, len(trajectory)), 13):
            window = trajectory[s0:k]
            odd_values = [x for x in window if x % 2]
            o_k, n_steps = len(odd_values), k - s0
            p_win = Fraction(1)
            for x in odd_values:
                p_win *= 1 + Fraction(1, 3 * x)
            if (
                Fraction(trajectory[k] * 2 ** (n_steps + 1))
                != trajectory[s0] * Fraction(3**o_k) * p_win
            ):
                ok_ledger = False
            for w in (0, 1, 5):
                if 3**o_k <= 2 ** (n_steps + w):  # k is W-tame
                    if trajectory[k] > trajectory[s0] * 2**w * p_win:
                        ok_tame = False
checker.check("(e) ledger x_k 2^N = x_(s0) 3^(O_k) P_win, exact", ok_ledger)
checker.check("(e) W-tame k obeys x_k <= x_(s0) 2^W P_win (W=0,1,5)", ok_tame)

sys.exit(checker.finish())
