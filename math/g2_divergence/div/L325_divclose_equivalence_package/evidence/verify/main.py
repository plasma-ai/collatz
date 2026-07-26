#!/usr/bin/env python3
"""V13 original attack on L325 (c)(1)<=>(2) constants.

Certified log-bracket verification: on real Syracuse orbits, check
    3 ln P_p <= S_p <= (18/5) ln P_p,  S_p = sum_{j<p} 1/x_j,
equivalently  P_p^3 <= e^{S_p}  and  e^{5 S_p} <= P_p^{18},
using exact Fraction arithmetic and certified two-sided rational
enclosures of e^q (Taylor partial sum + geometric tail bound).
Neither the filed evidence nor the old drivers ever test the log
bracket itself (only the pointwise polynomial lemma) -- if the
constants 3 / (18/5) were wrong on the log scale, only a check of
this shape would see it.

Also: adversarial near-boundary synthetic families (all-small odd
values, mixed 1-heavy prefixes) where the bracket is tightest.
Exit 0 iff the bracket holds everywhere tested.
"""

import sys
from fractions import Fraction

from tools import syr_step


def exp_enclosure(q: Fraction, terms: int = 40):
    """Certified (lower, upper) rational bounds on e^q for q >= 0.

    Lower: Taylor partial sum to `terms`. Upper: partial sum plus
    tail bound q^(t+1)/(t+1)! * 1/(1 - q/(t+2)), valid when q < t+2.
    """
    assert q >= 0
    partial = Fraction(0)
    term = Fraction(1)
    for i in range(terms + 1):
        partial += term
        term = term * q / (i + 1)
    # term is now q^(terms+1)/(terms+1)!
    ratio = q / (terms + 2)
    assert ratio < 1
    tail = term / (1 - ratio)
    return partial, partial + tail


def check_bracket(values, label):
    """values = odd points x_0..x_{p-1}; check both log-bracket sides."""
    S = sum(Fraction(1, x) for x in values)
    P = Fraction(1)
    for x in values:
        P *= 1 + Fraction(1, 3 * x)
    # side 1: 3 ln P <= S  <=>  P^3 <= e^S
    lo, hi = exp_enclosure(S)
    p3 = P**3
    if p3 <= lo:
        side1 = True
    elif p3 > hi:
        side1 = False
    else:
        lo, hi = exp_enclosure(S, terms=120)
        side1 = p3 <= lo
        assert p3 <= lo or p3 > hi, f"{label}: side1 enclosure inconclusive"
    # side 2: S <= (18/5) ln P  <=>  e^{5S} <= P^18
    lo5, hi5 = exp_enclosure(5 * S, terms=max(40, int(5 * S) * 3 + 20))
    p18 = P**18
    if hi5 <= p18:
        side2 = True
    elif lo5 > p18:
        side2 = False
    else:
        lo5, hi5 = exp_enclosure(5 * S, terms=max(120, int(5 * S) * 4 + 40))
        side2 = hi5 <= p18
        assert hi5 <= p18 or lo5 > p18, f"{label}: side2 enclosure inconclusive"
    return side1, side2, S, P


failures = 0

# Leg 1: real orbits (the claim's own scope).
for seed in [27, 26623, 82411, 2**20 - 1, 7, 703, 26623, 2**16 + 1,
             123456789, 987654321, 3**10, 5**8]:
    if seed % 2 == 0:
        continue
    pts = [seed]
    while pts[-1] != 1 and len(pts) < 5000:
        nxt, _ = syr_step(pts[-1])
        pts.append(nxt)
    # prefixes: whole orbit + a few cuts (bracket must hold at every p)
    for p in [1, 2, 3, 5, len(pts) // 2, len(pts)]:
        if p < 1 or p > len(pts):
            continue
        s1, s2, S, P = check_bracket(pts[:p], f"orbit {seed} p={p}")
        if not (s1 and s2):
            failures += 1
            print(f"[FAIL] orbit {seed} p={p}: side1={s1} side2={s2} "
                  f"S={float(S):.6f} lnP~{float(S)/3:.6f}")

# Leg 2: adversarial synthetic value lists (bracket is a pointwise-sum
# consequence, so it must hold for ANY positive odd values; tightest
# at small x). Includes the boundary value x = 1 (t = 1/3).
synthetic = [
    [1],                       # single boundary point
    [1, 3, 5, 7, 9, 11],       # dense small odds
    [1] * 1,                   # duplicate-free boundary
    [3] * 50,                  # repeated small (bracket is per-term, dup ok)
    [1, 10**6],                # scale mix
    list(range(1, 200, 2)),    # all odds < 200
]
for i, vals in enumerate(synthetic):
    s1, s2, S, P = check_bracket(vals, f"synthetic {i}")
    if not (s1 and s2):
        failures += 1
        print(f"[FAIL] synthetic {i} ({vals[:4]}...): side1={s1} side2={s2}")

# Leg 3: NEGATIVE CONTROL -- corrupt constant: claim S <= 3.4 ln P
# must FAIL (per-term sup of S/lnP over odd x is 1/ln(4/3) = 3.4761 at
# x = 1, so 3.4 < sup while the claim's 18/5 = 3.6 > sup is safe).
control_vals = [1] * 20
S = sum(Fraction(1, x) for x in control_vals)
P = Fraction(1)
for x in control_vals:
    P *= 1 + Fraction(1, 3 * x)
# S <= 3.4 ln P <=> e^{5S} <= P^17
lo, hi = exp_enclosure(5 * S, terms=400)
if lo > P**17:
    import math
    print("[ok] negative control: constant 3.4 fails as expected "
          f"(S/lnP on all-1s = {float(S) / math.log(float(P)):.4f} > 3.4)")
else:
    failures += 1
    print("[FAIL] negative control: constant 3.4 not refuted (enclosure "
          f"lo<=P^17: {lo <= P**17})")

print(f"attack legs done, failures={failures}")
sys.exit(1 if failures else 0)
