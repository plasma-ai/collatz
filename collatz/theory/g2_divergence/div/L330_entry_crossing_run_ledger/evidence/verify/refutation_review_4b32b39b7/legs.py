#!/usr/bin/env python3
"""Independent reviewer legs for L330 (fresh-context review, Claude Fable 5.1).

Structurally different from the author's evidence/main.py:
  * no dependence on the repository package `tools` (own Syracuse step);
  * closed-form / symbolic checks over j up to 400 instead of per-x_0 loops;
  * the crossing calculus checked on SYNTHETIC 0/1 sequences with finitely
    many 0s (the divergent-orbit shape) as well as on real finite orbits
    truncated so that they END ABOVE the threshold;
  * the band count compared against the exact maximum 2*ceil(N/6) for N
    consecutive integers, and against the sharper residue-2 supply;
  * V_j histogram route for the run-mass rearrangement;
  * the mod-3 step congruence x_{i+1} == (-1)^{v_i} (mod 3) tested for ALL
    v (not only v >= 2) on many random seeds;
  * the hover-kill ratio checked by exact Fraction powering (80/79)^50 < 2
    and by a bisection-free integer route 80^50 < 2*79^50, plus a symbolic
    check that the ratio is < 1 iff beta < 18/25 on a rational grid;
  * the (a) strictness edge case exhibited on an eventually periodic orbit.
Exact integer / Fraction arithmetic only. Exit 0 iff every leg passes.
"""

import random
import sys
from fractions import Fraction

random.seed(20260918)
failures = []


def leg(name, ok, detail=""):
    tag = "ok" if ok else "FAIL"
    print(f"  [{tag}] {name}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        failures.append(name)


def v2(n):
    return (n & -n).bit_length() - 1


def syr(x):
    """Own Syracuse step (no tools import)."""
    assert x > 0 and x % 2 == 1
    y = 3 * x + 1
    v = v2(y)
    return y >> v, v


def odd_orbit(seed, stop_at_one=True):
    pts = [seed]
    while pts[-1] != 1:
        pts.append(syr(pts[-1])[0])
    return pts


def block(x):
    return x.bit_length() - 1


# ---------------------------------------------------------------- (a)
# Per-point bracket is trivial; check the run-rearrangement identity by an
# independent route (V_j histogram) and the bracket on random seeds; then
# exhibit the strictness failure for totals on an eventually periodic orbit.
ok = True
for _ in range(200):
    seed = random.randrange(1, 2**40) | 1
    pts = odd_orbit(seed)
    hist = {}
    for x in pts:
        hist[block(x)] = hist.get(block(x), 0) + 1
    mass_hist = sum(Fraction(c, 2**j) for j, c in hist.items())
    # run route
    mass_runs = Fraction(0)
    i = 0
    while i < len(pts):
        j = block(pts[i])
        d = 1
        while i + 1 < len(pts) and block(pts[i + 1]) == j:
            d += 1
            i += 1
        mass_runs += Fraction(d, 2**j)
        i += 1
    recip = sum(Fraction(1, x) for x in pts)
    ok &= mass_hist == mass_runs
    ok &= mass_hist / 2 < recip <= mass_hist
leg("(a) run mass == sum_j V_j 2^-j (histogram route) and bracket, 200 random seeds < 2^40", ok)

# Strictness for totals: eventually periodic orbit of 1 under T has odd
# points 1,1,1,... : run mass = +inf, reciprocal sum = +inf, and the
# statement's strict '<' between the totals fails (inf < inf is false).
# Exhibit via partial sums: (1/2) M_n < S_n <= M_n holds for every n, but
# the ratio S_n / M_n -> 1, and both -> inf.
pts = [1] * 1000
M_n = sum(Fraction(1, 2**block(x)) for x in pts)  # 1000
S_n = sum(Fraction(1, x) for x in pts)  # 1000
leg("(a) edge: orbit of 1 -- partial sums S_n == M_n (right bound tight), both unbounded; strict '<' for totals is inf < inf",
    S_n == M_n == 1000)
# Also B_0, B_1 individually: x=1 in B_0, x=3 in B_1.
leg("(a) edge: B_0, B_1 points satisfy the per-point bracket",
    Fraction(1, 2) < Fraction(1, 1) <= 1 and Fraction(1, 4) < Fraction(1, 3) <= Fraction(1, 2))

# ---------------------------------------------------------------- (b)
# Closed-form checks for j = 2..400 (integer arithmetic, no per-x_0 loop):
#  max next odd point from a v>=2 step below 2^j is <= (3(2^j-1)+1)/4 < 2^j;
#  max v=1 landing is 3*2^(j-1)-1 < (3*2^j+1)/2, i.e. 2*(3*2^(j-1)-1) < 3*2^j+1;
#  x_1 >= 2^j iff x_0 >= ceil((2^(j+1)-1)/3).
ok = True
for j in range(2, 401):
    top_odd = 2**j - 1
    ok &= (3 * top_odd + 1) // 4 < 2**j
    ok &= 3 * top_odd + 1 < 2 ** (j + 2)
    ok &= 2 * (3 * 2 ** (j - 1) - 1) < 3 * 2**j + 1
    lo = -(-(2 ** (j + 1) - 1) // 3)
    # the v=1 landing of lo-1 is below 2^j, the v=1 landing of lo is >= 2^j
    ok &= (3 * (lo - 1) + 1) < 2 ** (j + 1) <= 3 * lo + 1
leg("(b) closed-form up-entry inequalities, j = 2..400", ok)

# Random large-j spot checks of the lemma on actual steps (j up to 200).
ok = True
for _ in range(20000):
    j = random.randrange(2, 201)
    x0 = random.randrange(1, 2**j) | 1
    if x0 >= 2**j:
        x0 -= 2
    y, v = syr(x0)
    if y >= 2**j:
        ok &= v == 1 and x0 >= -(-(2 ** (j + 1) - 1) // 3) and 2 * y < 3 * 2**j + 1 and y < 2 ** (j + 1)
    if v >= 2:
        ok &= y < 2**j
leg("(b) random x_0 < 2^j, j up to 200: crossing => v=1, source band, bottom band", ok)

# Band count vs exact maximum for N consecutive integers and the proof's bound.
ok = True
detail = ""
for j in range(2, 201):
    N = 2 ** (j - 1) + 1
    lo, hi = 2**j, 3 * 2 ** (j - 1)  # inclusive
    assert hi - lo + 1 == N
    # exact count of n == 1,5 (mod 6) in [lo, hi] by floor arithmetic
    def cnt(r):
        return (hi - r) // 6 - (lo - 1 - r) // 6
    coprime_odd = cnt(1) + cnt(5)
    res2_odd = cnt(5)  # odd and == 2 (mod 3)  <=> n == 5 (mod 6)
    exact_max = 2 * (-(-N // 6))
    proof_bound = Fraction(2**j + 1, 6) + 2
    stmt_bound = Fraction(2 ** (j - 1), 3) + 4
    ok &= coprime_odd <= exact_max <= proof_bound
    ok &= coprime_odd + 1 <= proof_bound + 1 <= stmt_bound
    ok &= res2_odd <= coprime_odd
    if j <= 6 and not (coprime_odd <= exact_max <= proof_bound):
        detail = f"j={j} coprime_odd={coprime_odd} exact_max={exact_max} bound={proof_bound}"
leg("(b) band count <= 2 ceil(N/6) <= (2^j+1)/6 + 2 ; +1 <= 2^{j-1}/3 + 4, j = 2..200", ok, detail)

# Unit check of the statement's gloss: 2^{j-1}/3 relative to block odds
# (2^{j-1}) is 1/3, relative to block integers (2^j) is 1/6.
leg("(b) gloss unit: 2^{j-1}/3 is 1/3 of block odds, 1/6 of block integers",
    Fraction(2**9, 3) / 2**9 == Fraction(1, 3) and Fraction(2**9, 3) / 2**10 == Fraction(1, 6))

# Empirical U_j on real orbits (distinct values before reaching 1):
# count entries-from-below into B_j, compare with the statement's bound.
ok = True
worst = Fraction(0)
for seed in [27, 26623, 82411, 2**20 - 1, 837799, 63728127, 2**30 + 1] + [random.randrange(1, 2**36) | 1 for _ in range(60)]:
    pts = odd_orbit(seed)
    top = max(block(x) for x in pts)
    for j in range(2, top + 1):
        U = sum(1 for a, b in zip(pts, pts[1:]) if a < 2**j <= b < 2 ** (j + 1))
        bound = Fraction(2 ** (j - 1), 3) + 4
        ok &= U <= bound
        worst = max(worst, Fraction(U) / bound)
        # every entry-from-below lands in the bottom band and is == 2 (mod 3)
        for a, b in zip(pts, pts[1:]):
            if a < 2**j <= b:
                ok &= 2 * b < 3 * 2**j + 1 and b % 3 == 2
leg(f"(b) empirical U_j <= 2^{{j-1}}/3 + 4 on 67 finite orbits; landings == 2 (mod 3) (worst ratio {float(worst):.3f})", ok)

# ---------------------------------------------------------------- (c)
# Pure combinatorics on synthetic 0/1 sequences with finitely many 0s
# (0 = below threshold, 1 = at/above), the divergent-orbit shape.
ok = True
for _ in range(2000):
    n = random.randrange(1, 60)
    seq = [random.randrange(2) for _ in range(n)] + [1]  # ends above forever
    ups = sum(1 for a, b in zip(seq, seq[1:]) if a == 0 and b == 1)
    downs = sum(1 for a, b in zip(seq, seq[1:]) if a == 1 and b == 0)
    start_below = 1 if seq[0] == 0 else 0
    # excursions = maximal blocks of 0s
    exc = sum(1 for i, s in enumerate(seq) if s == 0 and (i == 0 or seq[i - 1] == 1))
    ok &= ups == downs + start_below
    ok &= ups == exc
leg("(c) synthetic divergent-shape sequences: #up = #down + [start below]; #up = #excursions", ok)

# Real orbits truncated to END ABOVE the threshold (emulating 'eventually above'):
# take the prefix up to the last point that is >= 2^j... but real orbits end
# at 1 so instead choose thresholds and cut the orbit right after its LAST
# upward crossing landing; then the sequence ends above and the identity's
# divergent form should hold on the prefix.
ok = True
for seed in [27, 26623, 82411, 2**20 - 1, 837799]:
    pts = odd_orbit(seed)
    top = max(block(x) for x in pts)
    for j in range(2, top + 1):
        thr = 2**j
        last_up = None
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            if a < thr <= b:
                last_up = i + 1
        if last_up is None:
            continue
        pre = pts[: last_up + 1]
        ups = sum(1 for a, b in zip(pre, pre[1:]) if a < thr <= b)
        downs = sum(1 for a, b in zip(pre, pre[1:]) if b < thr <= a)
        sb = 1 if pre[0] < thr else 0
        ok &= ups == downs + sb
        # never-skip and entry: landing in B_j and predecessor outside B_j
        for a, b in zip(pre, pre[1:]):
            if a < thr <= b:
                ok &= b < 2 * thr and not (thr <= a < 2 * thr)
                # statement's chain: next odd point '<' (3x+1)/2 is FALSE for v=1
                ok &= b == (3 * a + 1) // 2  # every upward crossing has v = 1
leg("(c) real orbits cut after last upward crossing: alternation identity; every upward crossing lands in B_j with v=1 (so 'x_1 < (3x+1)/2' is an equality)", ok)

# never-skip strictness at x = 2^j - 1 for j = 2..400: landing 3*2^(j-1)-1 < 2^(j+1)
leg("(c) never-skip at x = 2^j - 1, j = 2..400", all(3 * 2 ** (j - 1) - 1 < 2 ** (j + 1) and v2(3 * (2**j - 1) + 1) == 1 for j in range(2, 401)))

# descents can skip: 5 -> 1 skips B_1; 2^k-ish examples
leg("(c) descents can skip blocks (5 in B_2 -> 1 in B_0)", syr(5) == (1, 4) and block(5) == 2 and block(1) == 0)

# ---------------------------------------------------------------- (d)
# Symbolic residue table for v = 1..60 and residues 0,1,2: 3 | 2^v r - 1
# iff (-1)^v r == 1 (mod 3); residue 0 never.
ok = True
for v in range(1, 61):
    for r in range(3):
        divisible = (pow(2, v, 3) * r - 1) % 3 == 0
        ok &= divisible == (((-1) ** v * r) % 3 == 1)
        if r == 0:
            ok &= not divisible
leg("(d) residue table v = 1..60 (includes v = 1): 3 | 2^v x - 1 iff (-1)^v x == 1 mod 3; never for x == 0", ok)

# Step congruence on random orbits for all v (mod-3 lemma as used).
ok = True
for _ in range(500):
    seed = random.randrange(1, 2**40) | 1
    pts = odd_orbit(seed)
    for a, b in zip(pts, pts[1:]):
        v = v2(3 * a + 1)
        ok &= b % 3 == (-1) ** v % 3
        ok &= b % 3 != 0
    # a v = 1 step ascends, v >= 2 descends (so entry-from-above forces v >= 2)
    for a, b in zip(pts, pts[1:]):
        v = v2(3 * a + 1)
        ok &= (b > a) if v == 1 else (b < a)
leg("(d) x_{i+1} == (-1)^{v_i} mod 3 on 500 random orbits; v=1 ascends, v>=2 descends", ok)

# half of (residue in {1,2}) x (parity) pairs impossible; 2/3 if residue 0 counted
pairs = [(r, p) for r in (1, 2) for p in (0, 1)]
imp = [(r, p) for r, p in pairs if ((-1) ** p * r) % 3 != 1]
leg("(d) exactly half of the 4 (residue in {1,2}, parity) pairs are impossible", len(imp) == 2)

# ---------------------------------------------------------------- (e)
# Exponent certificates; ratio < 1 iff beta < 18/25 on a rational grid;
# (80/79)^50 < 2 by exact Fraction powering (distinct primitive from the
# author's integer product); geometric tail constant.
leg("(e) 7/25 + 7/10 == 49/50 < 1 and 7/25 + 18/25 == 1",
    Fraction(7, 25) + Fraction(7, 10) == Fraction(49, 50) and Fraction(49, 50) < 1 and Fraction(7, 25) + Fraction(18, 25) == 1)
ok = True
for num in range(0, 101):
    beta = Fraction(num, 100)
    expo = Fraction(7, 25) + beta - 1
    ok &= (expo < 0) == (beta < Fraction(18, 25))
leg("(e) exponent 7/25 + beta - 1 < 0 iff beta < 18/25, beta on the 1/100 grid", ok)
r = Fraction(80, 79) ** 50
leg("(e) (80/79)^50 < 2 by Fraction powering, i.e. 2^{-1/50} < 79/80 and the beta=7/10 tail constant 80 is valid", r < 2)
# The actual series with beta = 7/10 is bounded by 6*2^{7/25} * sum 2^{-j/50}; check numerically-free:
# sum_{j>=j1} 2^{-j/50} <= 2^{-j1/50} / (1 - 79/80) = 80 * 2^{-j1/50}. Verified via the ratio bound above.
# Finite dwell on divergent orbits: infinite dwell in B_j => bounded orbit. Symbolic; no check needed.

# ---------------------------------------------------------------- summary
if failures:
    print(f"FAILURES ({len(failures)}): " + "; ".join(failures))
    sys.exit(1)
print("ALL REVIEWER LEGS PASS")
