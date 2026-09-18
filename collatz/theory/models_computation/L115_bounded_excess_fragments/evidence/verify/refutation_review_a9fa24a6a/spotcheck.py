"""Grader spot-checks for the L115 report (own code, exact arithmetic).

Step A: Finding 1 — the (ii) upper clause at num/den = 3, E = 2, m = 3, L = 512.
Step B: Finding 2 inputs — J1 = 18409 crossing and L498 constant; share algebra.
Plus: certified-cell (ii) conclusions to k = 1500 from an own DP, and the
(v) horizon mismatch (statement k <= 16 vs evidence k <= 14).
"""
from fractions import Fraction
from pathlib import Path
import itertools, sys

def nu_list(m, kmax):
    out = [1]; a = 0; p = m
    for j in range(1, kmax + 1):
        while p <= (1 << j):
            a += 1; p *= m
        out.append(a + 1)
    return out

def S_E(m, E, kmax):
    nu = nu_list(m, kmax); s = [None] + [nu[j] - nu[j-1] for j in range(1, kmax+1)]
    g = [1] + [0]*E   # level 1: word "1", excess 0
    S = {1: 1}
    for j in range(2, kmax+1):
        if s[j] == 0:   # non-jump: even keeps e, odd raises e (drop from E)
            g = [g[0]] + [g[e] + g[e-1] for e in range(1, E+1)]
        else:           # jump: odd keeps e, even lowers e (drop from 0)
            g = [g[e] + (g[e+1] if e+1 <= E else 0) for e in range(E+1)]
        S[j] = sum(g)
    return S, s

ok = True
# ---- Step A: hand argument + exact numbers
# Each level matrix has column sums <= 2, so any 512-step product has column sums <= 2^512 < 3^512:
# hypothesis maxcol_2 * 1^512 < 3^512 holds without computing maxcol_2.
# Conclusion at k = 1: S_2(1) = 1 <= (2/3)^512 * 3 ?
S2, s3 = S_E(3, 2, 600)
assert S2[1] == 1
bound_k1 = Fraction(2, 3)**512 * 3
print("Step A: S_2(1) =", S2[1], "; bound 3*(2/3)^512 < 1:", bound_k1 < 1, "; conclusion false at k=1:", not (S2[1] <= bound_k1))
ok &= not (S2[1] <= bound_k1)
viol = [k for k in range(1, 601) if not (S2[k] * 3**512 <= 2**512 * 3**k)]
print("        violations in k<=600:", len(viol), "first", viol[:2], "last", viol[-2:])
ok &= len(viol) == 380
# also compute maxcol_2 directly over the actual windows of s (any window gives a block of B)
nu = nu_list(3, 5000); s = [None] + [nu[j] - nu[j-1] for j in range(1, 5001)]
def colsums(block, E):
    r = [1]*(E+1)
    for ch in reversed(block):
        if ch == 0: r = [r[e] + (r[e+1] if e+1 <= E else 0) for e in range(E+1)]
        else:       r = [r[e] + (r[e-1] if e >= 1 else 0) for e in range(E+1)]
    return r
mx = 0
for j in range(1, 2000):
    mx = max(mx, max(colsums(s[j+1:j+513], 2)))
print("        maxcol_2 over 2000 actual windows ^(1/512) ~", float(Fraction(mx)**Fraction(1,512)), "; < 3^512:", mx < 3**512, "; < 2^512:", mx < 2**512)
ok &= mx < 3**512
# the corrected chain: (2/q)^r (1/q) <= (2/q)^L iff q <= 2 (for r = 0, L = 512, q = 3 it fails)
q = Fraction(3); print("        q=3, r=0: (1/q) <= (2/q)^512 ?", Fraction(1,3) <= Fraction(2,3)**512)
# lower clause has no such gap: for k > L, S_E(k) >= mincol^t >= q^(tL) = q^(k-1-r) >= q^(k-L) since r <= L-1. fine.

# ---- certified-cell conclusions to k=1500 from own DP (upper and lower)
cells = {(3,512): {2:((5,3),(7,4)), 4:((9,5),(28,15)), 5:((28,15),(17,9)), 6:((15,8),(243,128)), 7:((15,8),(39,20)),
                   8:((17,9),(39,20)), 12:((19,10),(39,20)), 16:((19,10),(39,20)), 24:((19,10),(63,32)), 32:((19,10),(63,32)), 48:((19,10),(255,128))},
         (5,256): {2:((7,4),(9,5)), 4:((15,8),(39,20)), 8:((19,10),(63,32)), 16:((19,10),(255,128)), 32:((19,10),(2,1))}}
KM = 1500
for (m, L), d in cells.items():
    good = True
    for E, ((ln, ld), (un, ud)) in d.items():
        S, _ = S_E(m, E, KM)
        for k in range(1, KM+1):
            good &= S[k] * un**L * ud**k <= 2**L * ud**L * un**k
            good &= (S[k] * ld**(k-L) >= ln**(k-L)) if k >= L else (S[k] * ln**(L-k) >= ld**(L-k))
    print(f"(ii) conclusions for all recorded cells, m={m}, L={L}, k<={KM}:", good)
    ok &= good

# ---- Step B: J1 crossing and L498 constant
c = Fraction(10,19)**512; u = Fraction(19,20); v = Fraction(483,500)
P = lambda J: c * u**J >= 2 * v**(2*J)
lo, hi = 1, 40000
assert not P(lo) and P(hi)
while hi - lo > 1:
    mid = (lo+hi)//2
    if P(mid): hi = mid
    else: lo = mid
print("Step B: J1 =", hi, "; P(18408) =", P(18408), "; P(18409) =", P(18409))
ok &= hi == 18409
print("        integer form at J1:", 19**18409 * 10**512 * 500**(2*18409) >= 2 * 20**18409 * 19**512 * 483**(2*18409),
      "; at J1-1:", 19**18408 * 10**512 * 500**(2*18408) >= 2 * 20**18408 * 19**512 * 483**(2*18408))
print("        monotone step 19*500^2 > 20*483^2:", 19*500**2, ">", 20*483**2, 19*500**2 > 20*483**2)
print("        L498 constant 65^65 1000^65 < 1932^65 24^24 41^41:", 65**65 * 1000**65 < 1932**65 * 24**24 * 41**41)
print("        R^(1/65)/2 <= 483/500 given R < (1932/1000)^65:", Fraction(1932,2000) <= v)
# share-collapse: for E=6 (243/128 < 19/10), j in (J,2J], j-1 >= J: quotient bound
E, (n, d) = 6, (243, 128)
for J in (18409, 20000):
    for j in (J+1, 2*J):
        raw = Fraction(2*d, n)**512 * Fraction(n, d)**(j-1) * J / (2**j * (c/2) * u**J)
        stated = Fraction(2*d, n)**512 * Fraction(19,10)**512 * J * Fraction(10*n, 19*d)**J
        ok &= raw <= stated
print("        share algebra raw <= stated at J in {18409,20000}, j in {J+1, 2J}:", ok)
print("        share base 10*243/(19*128) < 1:", Fraction(10*243, 19*128) < 1, float(Fraction(10*243, 19*128)))

# ---- (v) horizon in main.py
import re
src = open(Path(__file__).resolve().parents[7] / 'collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/main.py').read()
print("main.py mentions k <= 16 anywhere:", bool(re.search(r'16', src)) and 'k <= 16' in src)
for line in src.splitlines():
    if 'semantic' in line.lower() and ('14' in line or '12' in line or 'kmax' in line.lower()):
        print("   ", line.strip()[:120])
print("ALL OK:", ok)
sys.exit(0 if ok else 1)
