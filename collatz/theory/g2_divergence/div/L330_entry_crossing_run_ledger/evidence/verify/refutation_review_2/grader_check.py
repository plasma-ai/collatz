#!/usr/bin/env python3
"""Grader's third-route spot-checks for L330 as of 2026-09-18.

Routes chosen to differ from both the author's main.py and the reviewer's
legs.py:
  (b) corollary: the band's odd coprime-to-3 count by INCLUSION-EXCLUSION
      (odd count minus odd-multiple-of-3 count, closed form), j = 2..64,
      against the proof's (2^j+1)/6 + 2, the exact N/3 + 5/3, and +1 vs
      2^{j-1}/3 + 4; the residue-5-mod-6 supply for Finding 5.
  (c) U_j by RUN SEGMENTATION (entries whose previous odd point is < 2^j)
      equated with the pair-scan upward-crossing count and with
      #excursions - [end below], on random orbits; never-skip per entry.
  (e) tail constant by 60-digit Decimal (a third primitive after the
      author's integer product and the reviewer's Fraction powering):
      1/(1 - 2^{-1/50}) < 80, and the beta = 7/10 series sum from j_1 = 2
      evaluated to a finite value below 6 2^{7/25} 80 2^{-2/50}.
  (a) strictness edge: partial sums on the orbit reaching 1, and the
      finite-total strictness argument checked on random orbits (M - 2S > 0
      termwise sum of positives).
Exact integers/Fractions except the Decimal leg, which is a bound check.
"""
import random, sys
from fractions import Fraction
from decimal import Decimal, getcontext

random.seed(0x4b32b39b7)
bad = []
def leg(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok: bad.append(name)

def odd_next(x):
    y = 3*x + 1; v = (y & -y).bit_length() - 1
    return y >> v, v
def orbit(s):
    p = [s]
    while p[-1] != 1: p.append(odd_next(p[-1])[0])
    return p
def blk(x): return x.bit_length() - 1

# ---- (b) corollary band count by inclusion-exclusion ------------------
def count_cong(lo, hi, m, r):  # #{n in [lo,hi] : n == r mod m}
    return (hi - r)//m - (lo - 1 - r)//m
ok = True; ok5 = True
for j in range(2, 65):
    lo, hi = 2**j, 3*2**(j-1)          # integers of [2^j, (3 2^j+1)/2)
    N = hi - lo + 1
    assert N == 2**(j-1) + 1
    odd = count_cong(lo, hi, 2, 1)
    odd_mult3 = count_cong(lo, hi, 6, 3)
    coprime_odd = odd - odd_mult3
    # brute-force cross-check for small j
    if j <= 14:
        ok &= coprime_odd == sum(1 for n in range(lo, hi+1) if n % 2 and n % 3)
    ok &= coprime_odd <= Fraction(N, 3) + Fraction(5, 3)
    ok &= Fraction(N, 3) + Fraction(5, 3) <= Fraction(2**j + 1, 6) + 2        # proof's intermediate
    ok &= Fraction(2**j + 1, 6) + 2 + 1 <= Fraction(2**(j-1), 3) + 4          # proof's final step
    ok &= coprime_odd + 1 <= Fraction(2**(j-1), 3) + 4
    ok5 &= count_cong(lo, hi, 6, 5) <= Fraction(2**(j-1), 6) + 1              # Finding 5 supply
leg("(b) band coprime-odd count (incl-excl) <= N/3+5/3 <= (2^j+1)/6+2; +1 <= 2^{j-1}/3+4, j=2..64", ok)
leg("(b) Finding 5: residue-5-mod-6 supply <= 2^{j-1}/6 + 1, j=2..64", ok5)
# forced v=1 and band edges symbolically for j=2..64
ok = True
for j in range(2, 65):
    ok &= 3*(2**j - 1) + 1 < 2**(j+2)                 # v>=2 step stays below 2^j
    ok &= 2*(3*2**(j-1) - 1) < 3*2**j + 1             # max v=1 landing inside bottom band
    ok &= 3*2**(j-1) - 1 < 2**(j+1)                   # never-skip
leg("(b)/(c) forced v=1, bottom-band and never-skip inequalities, j=2..64", ok)

# ---- (c) U_j by run segmentation vs upward crossings --------------------
ok = True
seeds = [27, 26623, 82411, 2**20 - 1, 837799] + [random.randrange(1, 2**34) | 1 for _ in range(40)]
for s in seeds:
    p = orbit(s)
    # run segmentation: (j, first_index, dwell)
    runs = []; i = 0
    while i < len(p):
        j = blk(p[i]); k = i
        while k + 1 < len(p) and blk(p[k+1]) == j: k += 1
        runs.append((j, i, k - i + 1)); i = k + 1
    for j in range(2, blk(p[0]) + 2):
        thr = 2**j
        U_runs = sum(1 for (jj, i0, d) in runs if jj == j and i0 > 0 and p[i0-1] < thr)
        ups = sum(1 for a, b in zip(p, p[1:]) if a < thr <= b)
        downs = sum(1 for a, b in zip(p, p[1:]) if b < thr <= a)
        sb = int(p[0] < thr); eb = int(p[-1] < thr)
        exc = sb + downs                      # maximal segments below thr
        ok &= U_runs == ups == exc - eb
        ok &= ups - downs == sb - eb
        for (jj, i0, d) in runs:
            if jj == j and i0 > 0 and p[i0-1] < thr:
                x0, x1 = p[i0-1], p[i0]
                y, v = odd_next(x0)
                ok &= v == 1 and y == x1 and 2*x1 < 3*thr + 1 and x1 % 3 == 2
leg("(c) U_j (run segmentation) == #upward crossings == #excursions - [end below]; alternation; v=1 landings, 45 orbits", ok)

# ---- (d) congruence, own route: x_1 = (3x_0+1)/2^v => 2^v x_1 == 1 mod 3
ok = all(((pow(2, v, 3) * r) % 3 == 1) == (((-1)**v * r) % 3 == 1) for v in range(1, 40) for r in range(3))
ok &= all((pow(2, v, 3) * 0) % 3 != 1 for v in range(1, 40))
leg("(d) 2^v x == 1 (mod 3) iff (-1)^v x == 1 (mod 3); never for x == 0 (mod 3)", ok)

# ---- (e) tail constant by Decimal, third primitive ------------------------
getcontext().prec = 60
two = Decimal(2)
r = two ** (Decimal(-1) / Decimal(50))               # 2^{-1/50}
tail_const = 1 / (1 - r)
leg(f"(e) 1/(1 - 2^(-1/50)) = {tail_const:.6f} < 80 (Decimal, 60 digits)", tail_const < 80)
# exponent gap: ratio 2^{7/25 + beta - 1} < 1 iff beta < 18/25, on a 1/1000 grid
ok = all(((Fraction(7,25) + Fraction(b,1000) - 1) < 0) == (Fraction(b,1000) < Fraction(18,25)) for b in range(0, 1001))
leg("(e) 7/25 + beta - 1 < 0 iff beta < 18/25 on the 1/1000 grid", ok)
# the displayed series for beta = 7/10 from j_1 = 2, summed far and bounded
j1 = 2
S = sum(6 * two ** (Decimal(7*(j+1))/25) * two ** (Decimal(-3*j)/10) for j in range(j1, 20000))
bound = 6 * two ** (Decimal(7)/25) * 80 * two ** (Decimal(-j1)/50)
leg(f"(e) sum_{{j>=2}} 6 2^{{(7/25)(j+1)}} 2^{{(7/10)j}} 2^{{-j}} ~ {S:.4f} <= 6 2^{{7/25}} 80 2^{{-2/50}} = {bound:.4f}", S <= bound)

# ---- (a) strictness: partial sums and finite-total strictness ------------
p = [1]*500
leg("(a) orbit reaching 1: partial sums S_n == M_n (both -> infinity; strict '<' on totals fails as written)",
    sum(Fraction(1,x) for x in p) == sum(Fraction(1, 2**blk(x)) for x in p))
ok = True
for s in [random.randrange(1, 2**30) | 1 for _ in range(200)]:
    p = orbit(s)
    S = sum(Fraction(1,x) for x in p); M = sum(Fraction(1, 2**blk(x)) for x in p)
    ok &= Fraction(1,2)*M < S <= M
    ok &= all(Fraction(1, 2**(blk(x)+1)) < Fraction(1,x) <= Fraction(1, 2**blk(x)) for x in p)
leg("(a) per-point bracket and (1/2)M < S <= M on every finite prefix, 200 orbits", ok)

print("GRADER FAILURES:", bad) if bad else print("ALL GRADER CHECKS PASS")
sys.exit(1 if bad else 0)
