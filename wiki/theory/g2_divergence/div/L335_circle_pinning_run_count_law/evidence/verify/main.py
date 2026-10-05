#!/usr/bin/env python3
"""V13 original attack on L335: independent recount by different methods.

Threat model:
 1. If p_j(m) <= m+1 fails anywhere (the circle argument has a hole,
    e.g. arcs wrapping the seam or a second seam preimage), a direct
    itinerary census on rational sample points finds > m+1 distinct
    words. My census: subdivide C_j at ALL computed cut points, then
    sample every arc's left endpoint AND midpoint, iterate f in exact
    rationals, and count distinct words -- no reuse of the evidence's
    arc logic.
 2. If the law (c) fails on any block the evidence didn't scan
    (untested region j = 13, 14), a brute-force dwell census beats it.
    Also re-verify orbit-form on a fresh big seed.
 3. Boundary/degenerate probes: gamma_j itself for even j (dwell must
    be 1); x = 2^j (even, not odd -- excluded); the odd point just
    below gamma and just above (letters flip); j = 2 exception
    p_2(m) = 3 for m in 2..10.
Exit 0 iff no witness.
"""
import sys
from fractions import Fraction

fails = []


def gamma(j):
    return Fraction(2 ** (j + 2) - 1, 3)


def f_map(x, j):
    g = gamma(j)
    return (3 * x + 1) / 2 if x < g else (3 * x + 1) / 4


def letter(x, j):
    return 1 if x < gamma(j) else 2


# --- 1. itinerary census by sampling --------------------------------
def preimage(y, j):
    """Unique f-preimage of y in B_j, or None (image gap / outside)."""
    g = gamma(j)
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    # low branch image [(3*2^j+1)/2, 2^{j+1}): x = (2y-1)/3 in [2^j, g)
    x = (2 * y - 1) / 3
    if lo <= x < g and (3 * x + 1) / 2 == y:
        return x
    x = (4 * y - 1) / 3
    if g <= x < hi and (3 * x + 1) / 4 == y:
        return x
    return None


for j in range(2, 13):
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    max_m = 14 if j <= 10 else 10
    # build cut set S_m for the largest m; chain of gamma preimages
    chain = [gamma(j)]
    while len(chain) < max_m:
        p = preimage(chain[-1], j)
        if p is None:
            break
        chain.append(p)
    for m in range(1, max_m + 1):
        cuts = sorted(set([lo] + [c for c in chain[:m]]))
        # sample points: each cut (arc left end) + each arc midpoint
        samples = []
        for i, c in enumerate(cuts):
            nxt = cuts[i + 1] if i + 1 < len(cuts) else hi
            samples.append(c)
            samples.append((c + nxt) / 2)
        words = set()
        for s in samples:
            x, w = s, []
            for _ in range(m):
                w.append(letter(x, j))
                x = f_map(x, j)
                if not (lo <= x < hi):
                    fails.append(("f leaves block", j, s))
                    break
            words.add(tuple(w))
        if len(words) > m + 1:
            fails.append(("complexity breach", j, m, len(words)))
        if j == 2 and m >= 2 and len(words) != 3:
            fails.append(("j=2 exception", m, len(words)))
        # sharpness spot check on the fresh range (datum, j >= 3)
        if 3 <= j <= 12 and m <= max_m and len(words) != m + 1:
            fails.append(("sharpness miss", j, m, len(words)))

# --- 2. law (c) by brute-force dwell census, incl. untested j -------
def e_min(L):
    m = L - 1
    return m + m // 2


def dwell_j(x, j):
    lo, hi = 2**j, 2 ** (j + 1)
    d = 0
    while lo <= x < hi:
        d += 1
        y = 3 * x + 1
        v = (y & -y).bit_length() - 1
        x = y >> v
    return d


for j in [5, 9, 13, 14]:  # 13, 14 are outside the evidence's full scan
    census = {}
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        d = dwell_j(x, j)
        census[d] = census.get(d, 0) + 1
    max_d = max(census)
    for L in range(2, max_d + 2):
        n = sum(c for d, c in census.items() if d >= L)
        if n > 2 ** (j - e_min(L)) + L:
            fails.append(("law breach", j, L, n))
    # hover linearization
    Ls = 2
    while e_min(Ls) < j + 1:
        Ls += 1
    H = sum(c for d, c in census.items() if d >= Ls)
    if H > Ls:
        fails.append(("hover linearization breach", j, H, Ls))

# fresh big-seed orbit form
seed = 123456789012345677  # odd
pts = [seed]
for _ in range(20000):
    y = 3 * pts[-1] + 1
    v = (y & -y).bit_length() - 1
    pts.append(y >> v)
    if pts[-1] == 1:
        break
runs = {}
i = 0
while i < len(pts):
    j = pts[i].bit_length() - 1
    d = 1
    while i + 1 < len(pts) and pts[i + 1].bit_length() - 1 == j:
        d += 1
        i += 1
    runs.setdefault(j, []).append((pts[i - d + 1], d))
    i += 1
for j, rl in runs.items():
    if j < 2:
        continue
    for L in range(2, max(d for _, d in rl) + 1):
        r = sum(1 for _, d in rl if d >= L)
        if r > 2 ** max(j - e_min(L), -60) + L:
            fails.append(("orbit law breach", seed, j, L, r))
    for entry, d in rl:
        if dwell_j(entry, j) != d:
            fails.append(("dwell mismatch", j, entry, d))

# --- 3. boundary probes ---------------------------------------------
for j in range(2, 20, 2):  # even j: gamma integer
    g = (2 ** (j + 2) - 1) // 3
    if g % 2 != 1:
        fails.append(("gamma parity", j))
    if dwell_j(g, j) != 1:
        fails.append(("gamma dwell", j, dwell_j(g, j)))
    # letter dichotomy for CONTINUING points only (the claim's scope):
    # odd x != gamma whose next odd point stays in B_j has v = 1 iff
    # x < gamma (region letter), and the integer step equals f(x)
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        if x == g:
            continue
        y = 3 * x + 1
        v = (y & -y).bit_length() - 1
        nxt = y >> v
        if 2**j <= nxt < 2 ** (j + 1):
            if (v == 1) != (x < g):
                fails.append(("letter dichotomy", j, x, v))
            if Fraction(nxt) != f_map(Fraction(x), j):
                fails.append(("step != f", j, x))

print(f"fails={len(fails)}")
for f in fails[:10]:
    print("WITNESS:", f)
sys.exit(1 if fails else 0)
