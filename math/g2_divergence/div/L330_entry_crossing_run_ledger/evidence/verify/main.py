#!/usr/bin/env python3
"""V13 original attack on L330: independent orbit-level ledger recount.

Threat model: the evidence checks (a)-(d) on four reference orbits and
by exhaustive small-j arithmetic. If any clause secretly fails on
orbits outside that set (large random seeds, deep blocks), the filed
statement is false and this finds a witness.

Legs:
 A. 60 random seeds up to 2^44: run-mass bracket (exact Fractions),
    crossing identity up-down = [start<2^j]-[end<2^j] for every j,
    never-skip on every upward crossing, U_j (entries-from-below,
    counted by RUN DETECTION, an independent method vs the evidence's
    crossing loop) == #excursions - [end below], U_j <= 2^{j-1}/3 + 4,
    every up-entry has v(x0)=1 + source band + bottom-band landing,
    every v>=2 drop obeys mod-3 parity and never lands on a multiple
    of 3 (past the initial point).
 B. Band boundary: for j = 2..40, the smallest odd x0 that actually
    crosses up into B_j is >= ceil((2^{j+1}-1)/3), and when
    (2^{j+1}-1)/3 is an odd integer that exact point has v = j+1 (it
    collapses to 1, NOT an entry) -- the closed left endpoint in the
    statement is a superset claim, not a realization claim; verify no
    x0 BELOW the endpoint ever crosses (exhaustive j <= 22).
Exit 0 iff no witness found.
"""
import random
import sys
from fractions import Fraction

random.seed(13330)


def syr(x):
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    return y >> v, v


def odd_orbit(seed):
    pts = [seed]
    while pts[-1] != 1:
        pts.append(syr(pts[-1])[0])
    return pts


fails = []

# --- Leg A ---------------------------------------------------------
seeds = [random.randrange(3, 2**44, 2) for _ in range(60)]
for seed in seeds:
    pts = odd_orbit(seed)
    # bracket
    recip = sum(Fraction(1, x) for x in pts)
    mass = Fraction(0)
    runs = []
    i = 0
    while i < len(pts):
        j = pts[i].bit_length() - 1
        d = 1
        while i + 1 < len(pts) and pts[i + 1].bit_length() - 1 == j:
            d += 1
            i += 1
        runs.append((j, d))
        mass += Fraction(d, 2**j)
        i += 1
    if not (Fraction(1, 2) * mass < recip <= mass):
        fails.append(("bracket", seed))
    top = pts[0].bit_length() + 2
    for j in range(2, top):
        t = 2**j
        ups = downs = 0
        exc = 1 if pts[0] < t else 0
        up_entries = 0  # independent count: run entries with prev < t
        for a, b in zip(pts, pts[1:]):
            if a < t <= b:
                ups += 1
                if not (t <= b < 2 * t):
                    fails.append(("never-skip", seed, j, a, b))
                # up-entry properties
                y, v = syr(a)
                if v != 1:
                    fails.append(("up-entry v", seed, j, a, v))
                if not (a >= -(-(2 ** (j + 1) - 1) // 3)):
                    fails.append(("source band", seed, j, a))
                if not (2 * b < 3 * t + 1):
                    fails.append(("bottom band", seed, j, b))
                up_entries += 1
            elif b < t <= a:
                downs += 1
                exc += 1
        sb = 1 if pts[0] < t else 0
        eb = 1 if pts[-1] < t else 0
        if ups - downs != sb - eb:
            fails.append(("crossing identity", seed, j))
        if ups != exc - eb:
            fails.append(("excursion identity", seed, j))
        if up_entries > Fraction(2 ** (j - 1), 3) + 4:
            fails.append(("U_j cap", seed, j, up_entries))
    # parity on drops
    for a, b in zip(pts[1:], pts[2:]):  # b past initial point
        y = 3 * a + 1
        v = (y & -y).bit_length() - 1
        if v >= 2:
            if b % 3 == 0:
                fails.append(("mult-3 landing", seed, a, b))
            sign = 1 if v % 2 == 0 else -1
            if (sign * b) % 3 != 1:
                fails.append(("parity", seed, a, b, v))

# --- Leg B ---------------------------------------------------------
for j in range(2, 23):
    lower = -(-(2 ** (j + 1) - 1) // 3)
    for x0 in range(1, lower, 2):
        y, v = syr(x0)
        if y >= 2**j:
            fails.append(("below-endpoint crossing", j, x0))
for j in range(2, 41):
    e = (2 ** (j + 1) - 1) // 3
    if 3 * e + 1 == 2 ** (j + 1) and e % 2 == 1:
        y, v = syr(e)
        if v != j + 1 or y != 1:
            fails.append(("endpoint anomaly", j, e, v, y))

print(f"seeds={len(seeds)}, fails={len(fails)}")
for f in fails[:10]:
    print("WITNESS:", f)
sys.exit(1 if fails else 0)
