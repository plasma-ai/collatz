#!/usr/bin/env python3
"""Grader spot-check for the L111 refutation review of 2026-09-18.

Independent of the reviewer's scripts and of the author's evidence.

1. Certificate bracket: 20 < e^3 < 21 exactly (series with tail bound).
2. Display (i) in the LOG domain (third route: neither the author's
   sixth-power integer form nor the reviewer's exact-rational chain):
   k ln 3 - e ln 2 >= -(ln n0 + 1/2 + (1/6) ln p) at every cut until
   the first repeated value, every n0 <= N, with 60-digit Decimal
   logarithms; the minimum slack is reported and is ~0.65 nats, far
   above rounding.  Then for n0 <= 300 the ride is continued past the
   repeat and the display must eventually fail (distinctness is
   load-bearing).
3. The card's Standing fence witness k_p = floor(alpha p - T ln(p+10)
   - sqrt(ln(p+10)) + 2): golden-mean increments, offset below the
   threshold line unbounded, and the two named failing cuts
   (n0 = 4, p = 1000) and (n0 = 20, p = 10^7) really violate (i).
4. Finding-4 arithmetic: max_k (ln C(k) - (1/6) ln k) = ln(4/3) at k = 1
   exactly (checked for k <= 2000 in exact rationals via C(k)^6 * ... ).
"""
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from math import factorial

getcontext().prec = 60
D = Decimal


def ln(x):
    return D(x).ln()


LN2, LN3, LN6 = ln(2), ln(3), ln(6)
ALPHA = LN2 / LN6
T = 1 / (6 * LN6)
fails = []

# 1. certificate bracket
e_lo = sum(Fraction(1, factorial(i)) for i in range(13))
e_hi = e_lo + Fraction(2, factorial(13))       # tail sum_{i>=13} 1/i! < 2/13!
ok1 = Fraction(20) < e_lo ** 3 and e_hi ** 3 < Fraction(21)
print("1. 20 < e^3 < 21 exactly:", ok1)
if not ok1:
    fails.append("certificate bracket")

# 2. display (i) in the log domain at every distinct-value cut
N = 3000
min_slack = None
cuts = 0
for n0 in range(1, N + 1):
    n, k, e, p, seen = n0, 0, 0, 0, {n0}
    while True:
        p += 1
        if n % 2 == 0:
            n, e = n // 2, e + 1
        else:
            n, k = 3 * n + 1, k + 1
        if n in seen:
            break
        seen.add(n)
        cuts += 1
        slack = (k * LN3 - e * LN2) + (ln(n0) + D("0.5") + ln(p) / 6)
        if slack <= 0:
            fails.append(("display (i) fails at distinct cut", n0, p, k, e))
        if min_slack is None or slack < min_slack[0]:
            min_slack = (slack, n0, p, k, e)
print(f"2. (i) in the log domain, n0 <= {N}: {cuts} distinct-value cuts, "
      f"min slack = {float(min_slack[0]):.6f} nats at (n0,p,k,e)={min_slack[1:]}"
      f"  [sixth-power ratio e^(6*slack) = {float((6 * min_slack[0]).exp()):.3f}]")
# continue past the repeat: the display must fail eventually
never = []
for n0 in range(1, 301):
    n, k, e, p, seen, repeated, failed = n0, 0, 0, 0, {n0}, False, False
    while p < 5000:
        p += 1
        if n % 2 == 0:
            n, e = n // 2, e + 1
        else:
            n, k = 3 * n + 1, k + 1
        if n in seen:
            repeated = True
        seen.add(n)
        if repeated:
            slack = (k * LN3 - e * LN2) + (ln(n0) + D("0.5") + ln(p) / 6)
            if slack < 0:
                failed = True
                break
    if not failed:
        never.append(n0)
print("   after a value repeat the display fails within 5000 steps for every n0 <= 300:",
      not never, never[:5])
if never:
    fails.append(("display never failed after repeat", never[:5]))

# 3. the card's Standing witness
def g(p):
    q = D(p + 10)
    return ALPHA * p - T * q.ln() - q.ln().sqrt() + 2


def kw(p):
    return int(g(p).to_integral_value(rounding="ROUND_FLOOR"))


# golden-mean: increments in {0,1}, no two consecutive 1s, over p <= 2*10^5;
# the analytic reason (0 < g(p+1)-g(p) < alpha and g(p+2)-g(p) < 2 alpha < 1) is
# recorded in grade.md.
prev_k, prev_inc, gm_ok = kw(0), 0, True
for p in range(1, 200_001):
    kp = kw(p)
    inc = kp - prev_k
    if inc not in (0, 1) or (inc == 1 and prev_inc == 1):
        gm_ok = False
        print("   golden-mean violation at p =", p)
        break
    prev_k, prev_inc = kp, inc
print("3. Standing witness golden-mean to p = 2*10^5:", gm_ok, "; k_0 =", kw(0))
if not gm_ok:
    fails.append("witness not golden-mean")
for p in (10, 10**2, 10**3, 10**4, 10**5, 10**6, 10**7):
    kp = kw(p)
    Dp = kp - ALPHA * p
    off = -T * ln(p) - Dp
    print(f"   p=10^{len(str(p))-1}: D_p={float(Dp):9.4f}  D_p/ln p={float(Dp/ln(p)):8.4f}"
          f"  offset below line={float(off):7.4f}  (sqrt(ln(p+10))-2={float(D(p+10).ln().sqrt()-2):7.4f})")
for n0, p in ((4, 1000), (20, 10**7)):
    kp = kw(p)
    Dp = kp - ALPHA * p
    bound = -(ln(n0) + D("0.5") + ln(p) / 6) / LN6
    print(f"   (i) at n0={n0}, p={p}: D_p={float(Dp):.4f} vs bound {float(bound):.4f}:",
          "VIOLATED (as the card states)" if Dp < bound else "holds (card wrong)")
    if not Dp < bound:
        fails.append(("card witness cut does not violate (i)", n0, p))

# 4. Finding-4 arithmetic: ln C(k) - (1/6) ln k is maximal at k = 1, i.e.
#    C(k)^6 / k <= (4/3)^6 for all k, exact rationals.
c, bad = Fraction(1), []
for k in range(1, 2001):
    c *= Fraction(3 * (2 * k - 1) + 1, 3 * (2 * k - 1))
    if c ** 6 > Fraction(4, 3) ** 6 * k:
        bad.append(k)
print("4. C(k)^6 <= (4/3)^6 k exactly for k <= 2000 (max at k=1):", not bad, bad[:3])
if bad:
    fails.append(("Finding-4 max", bad[:3]))

print("FAILS:", fails if fails else "none")
sys.exit(1 if fails else 0)
