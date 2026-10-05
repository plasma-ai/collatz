#!/usr/bin/env python3
"""Grader spot-checks for the L111 review (subject frozen on 2026-09-18).

Standard library only. Independent of both the author harness and the
reviewer's script: different route for the display (high-precision
Decimal evaluation of the real display itself, compared against the
integer certified form), different e^3 upper bound, and an independent
recomputation of the fence witness's floor values.

1. Certified form is SUFFICIENT: on random tuples (k, e, n0, p) near the
   boundary, whenever 3^{6k} * 20 * p * n0^6 >= 2^{6e} holds, the real
   display D_p >= -(ln n0 + 1/2 + (1/6) ln p)/ln 6 holds (Decimal, 60
   digits). Also: the certified form is not far from NECESSARY -- when
   3^{6k} * UB * p * n0^6 < 2^{6e} with UB > e^3, the display fails.
2. k_p = 0 branch: n0 >= 2^p  <=>  -alpha p >= -(ln n0)/ln 6 (Decimal).
3. Fence witness (reviewer's Finding 1), recomputed from scratch:
   k_p = floor(alpha p - T ln(p+10) - sqrt(ln(p+10)) + 2), T = 1/(6 ln 6).
   (a) golden-mean to p = 50000 with 80-digit Decimal floors (certified
       away from integers); (b) D_p(w)/ln p lies inside its analytic
       envelope, which closes on -T (slowly, like 1/sqrt(ln p)), while
       the offset D_p + T ln p <= 2 - sqrt(ln(p+10)) -> -inf; (c) at
       n0 = 4, p = 1000 the display (i) itself fails (Decimal), the
       necessary integer form with UB = (27183/10000)^3 > e^3 fails too,
       and the report's sufficient failing condition holds from its onset.
   Run: python3 grader_spotcheck.py  (exit 0 iff all checks pass; ~30 s).
4. Attack 1 equality: n0 = 2^t, p = t gives exact equality in the k = 0
   branch and the display D_p = -(ln n0)/ln 6 exactly.
"""

import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80
LN6 = Decimal(6).ln()
LN2 = Decimal(2).ln()
ALPHA = LN2 / LN6
T = 1 / (6 * LN6)
E = Decimal(1).exp()
LB = 20
UB = Fraction(27183, 10000) ** 3  # > e^3 = 20.0855...

fails = []


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        fails.append(name)


def display_holds(k, e, n0, p):
    """The real display (i) at one cut, evaluated in 80-digit Decimal."""
    D = Decimal(k) - ALPHA * p
    rhs = -(Decimal(n0).ln() + Decimal(1) / 2 + Decimal(p).ln() / 6) / LN6
    return D >= rhs, D - rhs


def certified(k, e, n0, p):
    return 3 ** (6 * k) * LB * p * n0 ** 6 >= 2 ** (6 * e)


def necessary_fails(k, e, n0, p):
    return Fraction(3 ** (6 * k)) * UB * p * n0 ** 6 < 2 ** (6 * e)


# ---- 1. certified form sufficient (and nearly necessary) on boundary tuples
random.seed(20260918)
suff_ok, nec_ok, n_cert, n_fail = True, True, 0, 0
for _ in range(4000):
    p = random.randint(1, 4000)
    n0 = random.choice([1, 2, 3, 5, 7, 27, 64, 703, 10 ** 6, 2 ** 40 + 1])
    # choose k near the boundary: D_p ~ -(ln n0 + 1/2 + ln p / 6)/ln 6
    kb = int((ALPHA * p - (Decimal(n0).ln() + Decimal(1) / 2 + Decimal(p).ln() / 6) / LN6).to_integral_value())
    k = max(1, min(p, kb + random.randint(-2, 2)))
    e = p - k
    c = certified(k, e, n0, p)
    holds, gap = display_holds(k, e, n0, p)
    if c:
        n_cert += 1
        suff_ok &= holds
    if necessary_fails(k, e, n0, p):
        n_fail += 1
        nec_ok &= not holds
check(f"1. certified form implies the real display on {n_cert} certified boundary tuples", suff_ok)
check(f"1'. necessary form (UB > e^3) failing implies the real display fails on {n_fail} tuples", nec_ok)

# ---- 2. k = 0 branch equivalence
ok2 = True
for n0 in list(range(1, 300)) + [2 ** 30, 2 ** 30 + 1, 3 ** 20]:
    for p in range(1, 40):
        lhs = n0 >= 2 ** p
        rhs = -ALPHA * p >= -Decimal(n0).ln() / LN6
        # guard the equality case n0 = 2^p, where Decimal rounding could
        # land on either side: treat |diff| < 1e-60 as equality (true)
        if not rhs and abs(-ALPHA * p + Decimal(n0).ln() / LN6) < Decimal("1e-60"):
            rhs = True
        ok2 &= lhs == rhs
check("2. k_p = 0 branch: n0 >= 2^p  <=>  -alpha p >= -(ln n0)/ln 6", ok2)

# ---- 3. fence witness recomputed
SHIFT, C0 = 10, 2


def m_of(p):
    lp = Decimal(p + SHIFT).ln()
    return ALPHA * p - T * lp - lp.sqrt() + C0


def k_of(p):
    m = m_of(p)
    k = int(m.to_integral_value(rounding="ROUND_FLOOR"))
    frac = m - k
    assert Decimal("1e-50") < frac < 1 - Decimal("1e-50"), f"floor uncertified at p={p}"
    return k


PMAX = 50000
ks = [k_of(p) for p in range(PMAX + 1)]
inc = [ks[i + 1] - ks[i] for i in range(PMAX)]
ok3a = ks[0] == 0 and all(x in (0, 1) for x in inc) and all(
    not (inc[i] == 1 and inc[i + 1] == 1) for i in range(PMAX - 1))
check(f"3a. witness word is golden-mean (0/1 increments, no '11') to p = {PMAX}, certified floors", ok3a)
# increments of the real profile: alpha - bracket(p), bracket decreasing, bracket(0) < alpha
br = lambda p: T * (Decimal(p + 11) / Decimal(p + 10)).ln() + Decimal(p + 11).ln().sqrt() - Decimal(p + 10).ln().sqrt()
ok3b = br(0) < ALPHA and all(br(p) > br(p + 1) > 0 for p in range(0, 2000)) and 2 * ALPHA < 1
check(f"3b. bracket(0) = {br(0):.4f} < alpha = {ALPHA:.4f}, bracket positive decreasing, 2 alpha < 1", ok3b)
ratios, offsets = [], []
for p in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
    k = k_of(p)
    D = Decimal(k) - ALPHA * p
    ratios.append(D / Decimal(p).ln())
    offsets.append(D + T * Decimal(p).ln())
    print(f"     p = 10^{len(str(p)) - 1}: D_p/ln p = {D / Decimal(p).ln():+.5f} (-T = {-T:+.5f}), offset D_p + T ln p = {D + T * Decimal(p).ln():+.3f}")
# analytic envelope: D_p in (m(p) - 1 - alpha p, m(p) - alpha p], so
#   -T ln(p+10)/ln p - sqrt(ln(p+10))/ln p + 1/ln p < D_p/ln p <= same + 2/ln p,
# both ends -> -T (the sqrt term dies like 1/sqrt(ln p), slowly), and
#   D_p + T ln p <= 2 - sqrt(ln(p+10)) -> -inf.
ok3c = True
for i, p in enumerate((10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8)):
    lp, lq = Decimal(p).ln(), Decimal(p + SHIFT).ln()
    lo = (-T * lq - lq.sqrt() + 1) / lp
    hi = (-T * lq - lq.sqrt() + 2) / lp
    ok3c &= lo < ratios[i] <= hi and ratios[i] < -T
    ok3c &= offsets[i] <= 2 - lq.sqrt()
# the envelope closes on -T: at p = 10^k the half-width sqrt(ln p)/ln p + 2/ln p -> 0
env = [(Decimal(10 ** k + SHIFT).ln().sqrt() + 2) / Decimal(10 ** k).ln() for k in (3, 8, 50, 1000, 10 ** 5)]
ok3c &= all(env[j] > env[j + 1] for j in range(len(env) - 1)) and env[-1] < Decimal("0.003")
check("3c. ratio inside its analytic envelope (below -T, envelope -> -T), offset <= 2 - sqrt(ln(p+10)) -> -inf", ok3c)
p, n0 = 1000, 4
k = k_of(p)
e = p - k
holds, gap = display_holds(k, e, n0, p)
check(f"3d. n0 = 4, p = 1000 (k_p = {k}, e_p = {e}): the real display (i) FAILS (gap = {gap:+.4f})", not holds)
check("3d'. same cut: necessary integer form with UB = (27183/10000)^3 > e^3 fails", necessary_fails(k, e, n0, p))
# the report's sufficient condition for failure at start n0:
#   sqrt(ln(p+10)) > 2 + (ln n0 + 1/2)/ln 6  =>  (i) fails at p.
# For n0 = 4 that is p + 10 > e^{9.32} ~ 11152; p = 1000 fails earlier because
# the condition is only sufficient. Check the condition at its onset and beyond.
thr = 2 + (Decimal(4).ln() + Decimal(1) / 2) / LN6
p_on = int((thr ** 2).exp().to_integral_value()) - SHIFT + 1
print(f"     analytic sufficient condition for n0 = 4: sqrt(ln(p+10)) > {thr:.4f}, i.e. p >= {p_on}")
ok3e = True
for q in (p_on, p_on + 1, 2 * p_on, 10 * p_on, 10 ** 6):
    kq = k_of(q)
    ok3e &= Decimal(q + SHIFT).ln().sqrt() > thr and not display_holds(kq, q - kq, 4, q)[0]
check("3e. (i) fails for n0 = 4 at the onset of the sufficient condition and at four later cuts", ok3e)
# the actual offset at p = 1000 is below -(ln 4 + 1/2)/ln 6, which is exactly why 3d fails there
off1000 = (Decimal(k) - ALPHA * p) + T * Decimal(p).ln()
check(f"3e'. offset at p = 1000 is {off1000:+.4f} < -(ln 4 + 1/2)/ln 6 = {-(Decimal(4).ln() + Decimal(1) / 2) / LN6:+.4f}",
      off1000 < -(Decimal(4).ln() + Decimal(1) / 2) / LN6)
# contrast: bounded-offset threshold word k_p = floor(alpha p - T ln(p+10) + 1) passes (i) with n0 = 100
okc = True
for p in range(1, 5001):
    lp = Decimal(p + SHIFT).ln()
    m = ALPHA * p - T * lp + 1
    kk = int(m.to_integral_value(rounding="ROUND_FLOOR"))
    okc &= display_holds(kk, p - kk, 100, p)[0]
check("3f. contrast: bounded-offset threshold word satisfies the real display (i) with n0 = 100 to p = 5000", okc)

# ---- 4. equality case of attack 1
ok4 = True
for t in range(1, 60):
    n0 = 2 ** t
    ok4 &= (n0 >= 2 ** t) and abs(-ALPHA * t + Decimal(n0).ln() / LN6) < Decimal("1e-60")
check("4. n0 = 2^t, p = t: D_p = -(ln n0)/ln 6 exactly (k = 0 branch boundary)", ok4)

print("ALL CHECKS PASS" if not fails else f"FAILURES: {fails}")
sys.exit(0 if not fails else 1)
