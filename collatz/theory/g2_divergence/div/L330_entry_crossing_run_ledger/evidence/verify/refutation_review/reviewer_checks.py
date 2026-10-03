#!/usr/bin/env python3
"""Reviewer's independent checks for L330 (fresh-context review, 2026-09-18).

Routes deliberately differ from the author's evidence/main.py:
  * (a) bracket: regroup by block counts V_j (not by runs) and check the
    run mass equals sum V_j 2^-j; check strict-left on partial sums.
  * (b) landing SET construction: enumerate the actual v=1 images of odd
    x_0 < 2^j that land >= 2^j, compare to the author's integer-band count
    and to the claimed bound; exact residue-2-mod-3 characterization.
  * (b) corollary integer bracketing: true integer count of the bottom band
    vs the proof's "(2^j+1)/2"; the "+2 boundary" and "+1" terms.
  * (c) crossings from the RUN decomposition (entries-from-below) vs the
    threshold-crossing count, on many finite orbits, all thresholds up to
    the orbit maximum (not just the seed's block).
  * (d) congruence for all v up to 64 and all residues; entries-from-below
    are == 2 mod 3.
  * (e) exact-rational exponent arithmetic and the all-j display's RHS.
  * L327(b) discharge: exact coprime-3 odd count in B_j vs 2^j/3.
Exact integers/Fractions only.
"""
from fractions import Fraction
import sys

fails = []
def chk(name, ok, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(name)

def v2(n):
    return (n & -n).bit_length() - 1

def syr(x):
    y = 3 * x + 1
    v = v2(y)
    return y >> v, v

def odd_pts(seed):
    x = seed
    while x % 2 == 0:
        x //= 2
    pts = [x]
    while pts[-1] != 1:
        pts.append(syr(pts[-1])[0])
    return pts

def blk(x):
    return x.bit_length() - 1

# ---------- (a) run-mass bracket, regrouped by block ----------
ok = True
for seed in [27, 26623, 82411, 2**20 - 1, 7, 703, 871, 6171, 77031]:
    pts = odd_pts(seed)
    V = {}
    for x in pts:
        V[blk(x)] = V.get(blk(x), 0) + 1
    mass_blocks = sum(Fraction(c, 2**j) for j, c in V.items())
    # run mass via maximal consecutive same-block segments
    mass_runs = Fraction(0)
    i = 0
    while i < len(pts):
        j = blk(pts[i]); d = 1
        while i + 1 < len(pts) and blk(pts[i+1]) == j:
            d += 1; i += 1
        mass_runs += Fraction(d, 2**j)
        i += 1
    recip = sum(Fraction(1, x) for x in pts)
    ok &= mass_blocks == mass_runs
    ok &= Fraction(1, 2) * mass_runs < recip <= mass_runs
    # partial sums: strict-left holds at every prefix
    pm = Fraction(0); pr = Fraction(0)
    for x in pts:
        pm += Fraction(1, 2**blk(x)); pr += Fraction(1, x)
        ok &= pm / 2 < pr <= pm
chk("(a) run mass == block mass; strict-left bracket on every prefix (9 seeds)", ok)
# termwise: 1/x > 2^-(j+1) iff x < 2^(j+1) ; 1/x <= 2^-j iff x >= 2^j -- exact for all odd x < 2^24
ok = all(Fraction(1, 2**(blk(x)+1)) < Fraction(1, x) <= Fraction(1, 2**blk(x)) for x in range(1, 2**16, 2))
chk("(a) termwise dyadic bracket exact for all odd x < 2^16", ok)

# ---------- (b) up-entry lemma via landing-set construction ----------
ok_lemma = True; ok_cap = True; ok_res2 = True; ok_count = True
worst_slack = None
proof_count_off = []
for j in range(0, 23):
    lo_band = Fraction(2**(j+1) - 1, 3)
    landings = set()
    for x0 in range(1, 2**j, 2):
        x1, v = syr(x0)
        if x1 >= 2**j:
            # lemma: forced v=1, source band, landing bottom band
            ok_lemma &= (v == 1) and (Fraction(x0) >= lo_band) and (2 * x1 < 3 * 2**j + 1) and (x1 < 2**(j+1))
            landings.add(x1)
        else:
            pass
        if v >= 2:
            ok_lemma &= x1 < 2**j
    # every landing is odd, in bottom band, == 2 mod 3
    ok_res2 &= all(x1 % 3 == 2 for x1 in landings)
    # exact characterization: landings == {odd x1 in [2^j, (3 2^j+1)/2) : x1 == 2 mod 3}
    pred = {x1 for x1 in range(2**j, 2**(j+1)) if x1 % 2 == 1 and 2 * x1 < 3 * 2**j + 1 and x1 % 3 == 2}
    ok_res2 &= landings == pred
    # corollary bound: U_j <= |landings| + 1 (the +1 is the author's slack) <= 2^{j-1}/3 + 4
    bound = Fraction(2**j, 6) + 4
    ok_cap &= len(landings) + 1 <= bound
    slack = bound - (len(landings) + 1)
    if worst_slack is None or slack < worst_slack[0]:
        worst_slack = (slack, j)
    # proof's integer bracketing: bottom band integer count vs "(2^j+1)/2"
    n_int = sum(1 for n in range(2**j, 2**(j+1)) if 2 * n < 3 * 2**j + 1)
    if j >= 1:
        ok_count &= n_int == 2**(j-1) + 1
        if Fraction(n_int) != Fraction(2**j + 1, 2):
            proof_count_off.append((j, n_int, Fraction(2**j + 1, 2)))
    # author's band count (odd coprime-3 in bottom band) + 1 <= bound, and <= proof's "(2^j+1)/6 + 2 + 1"
    c = sum(1 for n in range(2**j, 2**(j+1)) if n % 2 == 1 and n % 3 != 0 and 2 * n < 3 * 2**j + 1)
    ok_cap &= c + 1 <= bound
    ok_cap &= c <= Fraction(2**j + 1, 6) + 2   # proof's intermediate, still true?
chk("(b) up-entry lemma: forced v=1, source band, bottom band, v>=2 stays below, j = 0..22", ok_lemma)
chk("(b) landing set == odd x1 == 2 (mod 3) in bottom band (all entries-from-below are 2 mod 3)", ok_res2)
chk("(b) corollary: |landings|+1 and band-count+1 <= 2^{j-1}/3 + 4 and proof's intermediate holds, j = 0..22", ok_cap)
chk("(b) bottom band has exactly 2^{j-1}+1 integers for j>=1 (proof says (2^j+1)/2, a non-integer)", ok_count and len(proof_count_off) == 22, str(proof_count_off[:3]))
print(f"      worst slack of the corollary bound over j<=22: {worst_slack[0]} at j={worst_slack[1]}")
for j in (1, 2, 3, 4):
    L = {syr(x0)[0] for x0 in range(1, 2**j, 2) if syr(x0)[0] >= 2**j}
    print(f"      j={j}: source band [{Fraction(2**(j+1)-1,3)}, {2**j}), landings from below = {sorted(L)}, bound {Fraction(2**j,6)+4}")

# ---------- L327(b) discharge: block coprime-3 odd capacity ----------
ok = True
for j in range(1, 26):
    cap = sum(1 for n in range(2**j + 1, 2**(j+1), 2) if n % 3 != 0)
    ok &= abs(Fraction(cap) - Fraction(2**j, 3)) <= Fraction(2, 3)
    ok &= cap <= Fraction(2**j, 3) + 2
chk("L327(b) discharge: #odd coprime-3 in B_j within 2/3 of 2^j/3 (and <= 2^j/3 + 2), j = 1..25", ok)

# ---------- (c) crossing calculus from the run decomposition ----------
ok = True
tested = 0
for seed in range(3, 20001, 2):
    pts = odd_pts(seed)
    top = max(pts).bit_length() + 1
    for j in range(0, top + 1):
        th = 2**j
        # entries-from-below via run decomposition: first point of a maximal B_j segment whose predecessor < 2^j
        U = 0
        for i in range(1, len(pts)):
            if blk(pts[i]) == j and blk(pts[i-1]) != j and pts[i-1] < th:
                U += 1
        ups = sum(1 for a, b in zip(pts, pts[1:]) if a < th <= b)
        downs = sum(1 for a, b in zip(pts, pts[1:]) if b < th <= a)
        # never-skip: every upward crossing lands in B_j
        ok &= all(b < 2**(j+1) for a, b in zip(pts, pts[1:]) if a < th <= b)
        ok &= U == ups
        # excursions: maximal segments of points < th
        exc = 0; inside = False
        for x in pts:
            if x < th and not inside:
                exc += 1; inside = True
            elif x >= th:
                inside = False
        # finite orbit form: ups = exc - [end below]
        ok &= ups == exc - (1 if pts[-1] < th else 0)
        ok &= ups - downs == (1 if pts[0] < th else 0) - (1 if pts[-1] < th else 0)
        tested += 1
chk(f"(c) U_j == #upward crossings == #excursions - [end below]; never-skip; alternation (seeds 3..19999 odd, all thresholds to orbit max; {tested} (orbit, j) pairs)", ok)
# descents skip: exhibit
x = 5; y, v = syr(x)
chk("(c) descents can skip: 5 -> 1 drops from B_2 to B_0 skipping B_1", blk(x) == 2 and blk(y) == 0)

# ---------- (d) landing parity, exact congruence ----------
ok = True
for v in range(1, 65):
    for r in range(3):
        # 2^v r == 1 mod 3  iff (-1)^v r == 1 mod 3
        ok &= ((pow(2, v, 3) * r) % 3 == 1) == ((((-1)**v) * r) % 3 == 1)
        if r == 0:
            ok &= (pow(2, v, 3) * r) % 3 != 1
# realized on orbits: every non-initial odd point x1 with drop v has (-1)^v x1 == 1 mod 3 and x1 % 3 != 0
for seed in range(3, 5001, 2):
    pts = odd_pts(seed)
    for a, b in zip(pts, pts[1:]):
        v = v2(3 * a + 1)
        ok &= b % 3 != 0 and (((-1)**v) * b) % 3 == 1
        ok &= (3 * a + 1) == (2**v) * b
chk("(d) 3 | 2^v x1 - 1 iff (-1)^v x1 == 1 (mod 3), v = 1..64, all residues; realized on seeds 3..4999", ok)

# ---------- (e) exponent arithmetic ----------
chk("(e) 7/25 + beta - 1 < 0 iff beta < 18/25 (boundary exact)", Fraction(7,25) + Fraction(18,25) - 1 == 0)
chk("(e) beta = 7/10: exponent 49/50 - 1 = -1/50", Fraction(7,25) + Fraction(7,10) - 1 == Fraction(-1, 50))
chk("(e) 2 * 79^50 > 80^50 (so 2^{-1/50} < 79/80)", 2 * 79**50 > 80**50)
chk("(e) planted control: 2 * 78^50 > 80^50 is FALSE (certificate is not vacuous)", not (2 * 78**50 > 80**50))
# the certificate in the claim's units: r = 2^{-1/50} <= 79/80 iff (79/80)^50 >= 1/2
chk("(e) (79/80)^50 > 1/2 exact Fraction", Fraction(79, 80)**50 > Fraction(1, 2))
# magnitude of the statement's all-j display RHS for beta = 7/10 (float, informational only):
import math
rhs_all_j = 6 * 2**(7/25) / (1 - 2**(-1/50))
rhs_from_2 = 6 * 2**(7/25) * 2**(-2/50) / (1 - 2**(-1/50))
print(f"      informational: statement's all-j RHS for beta=7/10 ~ {rhs_all_j:.1f} (from j=0), ~ {rhs_from_2:.1f} (from j=2); tail constant 80 * first term")
# L*(j) sanity: E_min(L) = (L-1) + floor((L-1)/2); L*(j) = min L with E_min >= j+1; hypothesis room 2^{beta j} >= L*(j)?
def Lstar(j):
    L = 1
    while (L-1) + (L-1)//2 < j + 1:
        L += 1
    return L
ok = all(Fraction(2)**0 <= 1 for _ in [0])
room = [(j, Lstar(j), 2**(Fraction(7,10)*j)) for j in (2, 5, 10, 20)]
print(f"      informational: (j, L*(j), 2^{{0.7 j}}) = {[(j, L, float(r)) for j, L, r in room]}")

print("FAILURES:" if fails else "ALL REVIEWER CHECKS PASS", fails if fails else f"({len(fails)} failures)")
sys.exit(1 if fails else 0)
