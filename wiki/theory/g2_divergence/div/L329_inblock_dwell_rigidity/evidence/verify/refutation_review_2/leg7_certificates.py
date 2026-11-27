#!/usr/bin/env python3
"""Leg 7 -- exact certificates of (d) and (e) in the claim's own units.

Every quantity involving sqrt(2) is compared through its square, so all
comparisons are between integers or Fractions.

What this leg checks
--------------------
A. q = (4/3) 2^{-3/2}: q^2 == 2/9 exactly; q < 1/2 (so q/(1-q) < 1) as
   q^2 < 1/4; and q == sqrt2/3 as q^2 == (sqrt2/3)^2 == 2/9.
B. delta(L0) = 2^{5/2} (L0+1) (sqrt2/3)^{L0-1}, delta^2 =
   32 (L0+1)^2 (2/9)^{L0-1}. Closed forms: delta(10) == 1408/3^9,
   delta(15)^2 == 2048^2 32 / 3^28, delta(20) == 86016/3^19 (each by
   comparing squares). Instances: delta(10) < 8/100, delta(15) < 1/400,
   delta(20) < 1/10000. The leg prints each ratio delta/bound.
C. (d) chain, every j = 2..400 and every L >= 2 with E_min(L) <= j+1:
   W(L-1) 2^{j+1-E_min(L)} <= 2^{j+5/2} q^{L-1}, squared.
D. (d) Abel step in closed form: for every L0 = 1..200 and every cut
   K > L0 (K = L*(j) ranges over all integers), the sum
   L0 q^{L0-1} + sum_{k=L0+1}^{K-1} q^{k-1} <= (L0+1) q^{L0-1}; after
   dividing by q^{L0-1} this is sum_{i=1}^{K-1-L0} q^i <= 1, checked as
   the exact rational inequality on q^2 = 2/9 by splitting even and odd
   powers: sum_even + sqrt2/3 sum_odd' <= 1 with both sums rational,
   reduced to an integer comparison of squares.
E. (e): L*(j) - 1 <= (2/3)(j+1) + 2 for j = 2..20000 (as
   3 (L*-1) <= 2 (j+1) + 6); W(L*(j)-1)^25 < 6^25 2^{7(j+1)} for
   j = 2..3000; 2^79 < 3^50, and its equivalence chain
   (4/3)^50 < 2^21 <=> 2^100 < 2^21 3^50 checked as integers.
F. Statement-hygiene witness for the unstated range of L_0 in (d):
   delta(-1) == 0 exactly (the factor L_0 + 1 vanishes), while in the
   orbit of 27 (a pre-1 segment, distinct values) block j = 2 holds a
   run of dwell 1 < L*(2) = 3, so the block mass is at least 1/4 > 0.
   The literal inequality therefore fails at L_0 = -1; it holds for
   every L_0 >= 1 (leg 3). The check passes when the witness holds.

Which input would make it fail
------------------------------
A wrong closed form (e.g. delta(10) == 1407/3^9), an instance bound
that is too small (delta(15) < 1/413 fails: the leg prints the margin),
a (j, L) where the geometric form undercuts W 2^{j+1-E_min}, a cut K
where the Abel sum exceeds L0+1, or a j where the hover cap fails.

Rerun
-----
    python3 leg7_certificates.py

Standard library only; exact integers and Fractions; deterministic.
Exit 0 iff every check passes. Runtime about 6 s.
"""

import sys
from fractions import Fraction

FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def e_min(dwell):
    m = dwell - 1
    return m + m // 2


def l_star(j):
    dwell = 1
    while e_min(dwell) < j + 1:
        dwell += 1
    return dwell


def w_count(limit):
    out = [1, 2, 3]
    a_end1, b_end2, c_end22 = 1, 1, 1  # m = 2: 12 | 21 | 22
    for _ in range(3, limit + 1):
        a_end1, b_end2, c_end22 = b_end2 + c_end22, a_end1, b_end2
        out.append(a_end1 + b_end2 + c_end22)
    return out


W = w_count(15000)
Q2 = Fraction(2, 9)


def delta_sq(l0):
    return 32 * (l0 + 1) ** 2 * Q2 ** (l0 - 1)


# --- A. q --------------------------------------------------------------
q_sq = Fraction(4, 3) ** 2 * Fraction(1, 8)
check("q^2 = (4/3)^2 / 8 = 2/9 = (sqrt2/3)^2", q_sq == Q2 == Fraction(2, 9))
check("q < 1/2 (hence q/(1-q) < 1), as q^2 < 1/4", q_sq < Fraction(1, 4))

# --- B. delta instances ---------------------------------------------------
check("delta(10) = 1408/3^9 (squares equal)", delta_sq(10) == Fraction(1408, 3**9) ** 2)
check("delta(15)^2 = 2048^2 32 / 3^28", delta_sq(15) == Fraction(2048**2 * 32, 3**28))
check("delta(20) = 86016/3^19 (squares equal)", delta_sq(20) == Fraction(86016, 3**19) ** 2)
for l0, bound in ((10, Fraction(8, 100)), (15, Fraction(1, 400)), (20, Fraction(1, 10000))):
    ratio_sq = delta_sq(l0) / bound**2
    print(f"     delta({l0}) / {bound} = sqrt({float(ratio_sq):.6f}) = {float(ratio_sq) ** 0.5:.4f}")
    check(f"delta({l0}) < {bound}", ratio_sq < 1)

# --- C. (d) chain ------------------------------------------------------------
ok_c = True
for j in range(2, 401):
    level = 2
    while e_min(level) <= j + 1:
        lhs = W[level - 1] * 2 ** (j + 1 - e_min(level))
        # lhs <= 2^{j+5/2} q^{L-1}  <=>  lhs^2 <= 2^{2j+5} (2/9)^{L-1}
        ok_c &= lhs**2 * 9 ** (level - 1) <= 2 ** (2 * j + 5) * 2 ** (level - 1)
        level += 1
check("(d) W(L-1) 2^(j+1-E_min(L)) <= 2^(j+5/2) q^(L-1), all sub-modulus (j, L), j <= 400",
      ok_c)


# --- D. Abel step -------------------------------------------------------------
def geometric_tail_le_one(terms):
    """sum_{i=1}^{terms} q^i <= 1, exactly, with q = sqrt(2)/3."""
    # q^{2s} = (2/9)^s is rational; q^{2s+1} = q (2/9)^s
    even = sum(Q2**s for s in range(1, terms // 2 + 1))
    odd = sum(Q2**s for s in range(0, (terms + 1) // 2))
    # need even + q odd <= 1  <=>  q odd <= 1 - even
    rest = 1 - even
    if rest < 0:
        return False
    return Q2 * odd**2 <= rest**2


ok_d = all(geometric_tail_le_one(t) for t in range(0, 400))
check("(d) Abel step: sum_{i=1}^{n} q^i <= 1 for every n = 0..399", ok_d)

# --- E. hover cap ----------------------------------------------------------------
ok_e1 = all(3 * (l_star(j) - 1) <= 2 * (j + 1) + 6 for j in range(2, 20001))
check("(e) L*(j) - 1 <= (2/3)(j+1) + 2, j = 2..20000", ok_e1)
ok_e2 = all(W[l_star(j) - 1] ** 25 < 6**25 * 2 ** (7 * (j + 1)) for j in range(2, 3001))
check("(e) W(L*(j)-1)^25 < 6^25 2^(7(j+1)), j = 2..3000", ok_e2)
check("(e) 2^79 < 3^50 and (4/3)^50 < 2^21 <=> 2^100 < 2^21 3^50",
      2**79 < 3**50 and Fraction(4, 3) ** 50 < 2**21 and 2**100 < 2**21 * 3**50)

# --- F. L_0 range witness -------------------------------------------------
odds, x = [], 27
while x != 1:
    if x % 2:
        odds.append(x)
    x = (3 * x + 1) // 2 if x % 2 else x // 2
odds.append(1)
block2 = [i for i, y in enumerate(odds) if y.bit_length() - 1 == 2]
dwell_ones = [i for i in block2
              if (i == 0 or odds[i - 1].bit_length() - 1 != 2)
              and odds[i + 1].bit_length() - 1 != 2]
mass_lower = Fraction(len(dwell_ones), 2**2)
print(f"     orbit of 27: block-2 odd points {[odds[i] for i in block2]}, "
      f"dwell-1 runs {len(dwell_ones)}; delta(-1)^2 = {delta_sq(-1)}")
check("witness: delta(-1) = 0 < 1/4 <= block-2 mass of the orbit of 27 (L*(2) = 3)",
      delta_sq(-1) == 0 and l_star(2) == 3 and mass_lower >= Fraction(1, 4))

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
