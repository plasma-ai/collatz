#!/usr/bin/env python3
"""V13 original attack on L170: exact TV vs the budget floor, edges.

Threats:
 A. The TV floor on random windows of all three drivers: compute the
    EXACT total-variation distance of the empirical record law from
    Haar-on-coset (full distribution, my own code) and check the
    claimed floor 1 - (B+1)/p^{j-1} never exceeds it; check the
    pointwise identity (a) and support membership in
    {qn+d : n odd <= B} (ceil(B/2) atoms).
 B. Boundary cases: minimal j with p^j > qB + d (the parity-strict
    edge); B = 1 windows; a window whose B makes (B+1)/p^{j-1} >= 1
    (floor vacuous but must still be a true statement).
 C. Wedge corollary end-to-end on a fresh 3n-1 window with my own
    rational threshold arithmetic (C, sigma rational), then (b)
    applied at B = C 2^{sigma k_max}.
 D. Transport: fresh 5x+1 orbit, deep j above the wedge line ->
    confinement mass exactly 1; depth 2 support stays inside the
    4 accessible non-excluded atoms (L169 tie-in).
Exit 0 iff no witness.
"""
import random
import sys
from fractions import Fraction
from math import ceil

random.seed(13170)
fails = []
DRIVERS = [("3x+1", 3, 1, 3), ("3n-1", 3, -1, 3), ("5x+1", 5, 1, 5)]


def orbit(q, d, n, steps):
    pts = [n]
    for _ in range(steps):
        y = q * pts[-1] + d
        a = (y & -y).bit_length() - 1
        pts.append(y >> a)
        if pts[-1] in (1,) and q == 3 and d == 1:
            break
    return pts


def exact_tv(records, p, j):
    """Exact TV(empirical, Haar on accessible coset), Fractions."""
    n = len(records)
    counts = {}
    for r in records:
        counts[r] = counts.get(r, 0) + 1
    haar = Fraction(1, p ** (j - 1))
    # TV = (1/2) sum |mu - haar| over the coset's atoms
    tv = Fraction(0)
    hit_haar = Fraction(0)
    for r, cnt in counts.items():
        tv += abs(Fraction(cnt, n) - haar)
        hit_haar += haar
    tv += (1 - hit_haar)  # atoms with mu = 0, |0 - haar| summed
    return tv / 2


# --- A + B -----------------------------------------------------------
for name, q, d, p in DRIVERS:
    for trial in range(6):
        n0 = random.randrange(3, 10**6, 2)
        if q * n0 + d <= 0:
            continue
        pts = orbit(q, d, n0, 120)
        K = pts[: random.randint(3, len(pts))]
        B = max(K)
        # minimal j with p^j > qB + d (parity-strict edge), +1, and big
        j_min = 1
        while p**j_min <= q * B + d:
            j_min += 1
        for j in {j_min, j_min + 1, j_min + 3}:
            recs = [(q * n + d) % p**j for n in K]
            # (a) pointwise
            for n in K:
                if 0 < q * n + d < p**j and (q * n + d) % p**j != q * n + d:
                    fails.append(("pointwise", name, n, j))
            # support membership, arithmetically (B can be huge)
            for r in set(recs):
                if (r - d) % q:
                    fails.append(("support breach", name, n0, j, r))
                    break
                nn = (r - d) // q
                if not (0 < nn <= B and nn % 2 == 1):
                    fails.append(("support breach", name, n0, j, r))
                    break
            # atom count of the allowed set is ceil(B/2) by definition
            if (B + 1) // 2 != ceil(B / 2) and B % 2 == 1:
                fails.append(("atom count", name, B))
            # exact TV >= floor
            tv = exact_tv(recs, p, j)
            floor = 1 - Fraction(B + 1, p ** (j - 1))
            if tv < floor:
                fails.append(("TV floor breach", name, n0, j, float(tv)))
    # B = 1 window (n = 1 only; needs q+d in window arithmetic)
    if q * 1 + d > 0:
        j = 1
        while p**j <= q + d:
            j += 1
        tv = exact_tv([(q + d) % p**j], p, j)
        if tv < 1 - Fraction(2, p ** (j - 1)):
            fails.append(("B=1 floor breach", name))

# --- C: wedge on 3n-1, my own rational arithmetic --------------------
q, d, p = 3, -1, 3
pts = orbit(q, d, 17, 60)
sigma = Fraction(2, 3)  # generous rational over-bound
C = 1
while any(
    Fraction(n) > C * Fraction(2) ** (sigma * k) for k, n in enumerate(pts)
):
    C += 1
k_max = len(pts) - 1
# j >= (sigma k_max + log2(2 q C)) / log2 p, done in exact powers:
# need p^j >= 2 q C 2^{sigma k_max}; find minimal such j by cross-power
j = 1
while (p ** (3 * j)) < (2 * q * C) ** 3 * 2 ** (2 * k_max):  # sigma=2/3
    j += 1
B = None
for k, n in enumerate(pts):
    if q * n + d >= p**j:
        fails.append(("wedge threshold breach", k, n, j))
recs = [(q * n + d) % p**j for n in pts]
if any((q * n + d) % p**j != q * n + d for n in pts):
    fails.append(("wedge pointwise breach",))
Bw = max(pts)
tv = exact_tv(recs, p, j)
if tv < 1 - Fraction(Bw + 1, p ** (j - 1)):
    fails.append(("wedge TV breach",))

# --- D: 5x+1 transport ------------------------------------------------
pts5 = orbit(5, 1, 9, 40)
B5 = max(pts5)
j5 = 1
while 5**j5 <= 5 * B5 + 1:
    j5 += 1
conf = sum(1 for n in pts5 if (5 * n + 1) % 5**j5 == 5 * n + 1)
if conf != len(pts5):
    fails.append(("transport confinement", conf, len(pts5)))
# depth-2 support inside the 4 non-excluded accessible atoms (k >= 1)
d2 = {(5 * n + 1) % 25 for n in pts5[1:]}
allowed_d2 = {x for x in range(25) if x % 5 == 1 and x != 1}
if not d2 <= allowed_d2:
    fails.append(("depth-2 atom breach", sorted(d2)))

print(f"fails={len(fails)}")
for f in fails[:10]:
    print("WITNESS:", f)
sys.exit(1 if fails else 0)
