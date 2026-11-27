#!/usr/bin/env python3
"""Grade check g5 -- exact certificates of (c)-(e), the fence (f), and the findings' witnesses.

What this checks
----------------
A. W: a regex brute count over all {1,2}-strings (m <= 16) equals a
   suffix-state table; W(0..7) = 1,2,3,4,5,7,9,12; W(m) = W(m-2) + W(m-3)
   for m = 4..1000 (and not at m = 3); 3^m W(m) <= 2 4^m for m <= 1000;
   the induction step's certificate 7/3 < 64/27.
B. (d) geometric form, with j eliminated: R_j(L) <= W(m) 2^{j+1-E_min(L)}
   <= 2^{j+5/2} q^m (m = L-1) is, after dividing by 2^j and squaring,
   W(m)^2 9^m <= 2^{3+m+2 E_min(L)} -- the same inequality for every j.
   Checked for m = 0..3000. q^2 = (4/3)^2/8 = 2/9 < 1/4, so q < 1/2 and
   q/(1-q) < 1 (the Abel step).
C. delta: delta(L0)^2 = 32 (L0+1)^2 (2/9)^{L0-1}; the closed forms
   delta(10) = 1408/3^9, delta(15)^2 = 2048^2 32/3^28,
   delta(20) = 86016/3^19; the instances < 8/100, < 1/400, < 1/10000;
   and the sharp thresholds 412 < 1/delta(15) < 413 and
   13512 < 1/delta(20) < 13513.
D. (e): L*(j) - 1 = ceil(2(j+1)/3) for j = 2..20000 (so
   L*(j) - 1 <= (2/3)(j+1) + 2 with room); W(L*(j)-1)^25 < 6^25 2^{7(j+1)}
   for j = 2..1500; 2^79 < 3^50; (4/3)^50 < 2^21; 32/9 < 6.
E. (f) fence, stronger form: the region-forced real map
   F(x) = (3x+1)/2 on [2^j, c_j), (3x+1)/4 on [c_j, 2^{j+1}),
   c_j = (2^{j+2}-1)/3, maps [2^j, 2^{j+1}) into itself (exact endpoint
   algebra, j = 1..2000). So every real start has an infinite in-block
   word, and for every M the length-M cylinders partition the block.
F. "so not an exact rotation coding" (natural reading: not a coding of the
   rotation by beta = log2 3 - 1). Any such coding has at most
   n beta + 1 letters 2 in n steps, i.e. 2^{n+b} <= 2 3^n. For j = 2..10
   the exact real orbit of x_0 = 2^j (dyadic rationals, integer arithmetic)
   reaches an n with 2^{n+b} > 2 3^n; the leg prints the first such n.
G. Finding witnesses: F5 -- delta(-1) = 0 while the orbit of 27 has the
   single block-2 run {5} (dwell 1 < L*(2) = 3), so the literal (d)
   inequality fails at L_0 = -1; delta(0) = 12. F6 -- the real j = 2
   orbit 23/5 -> 37/5 -> 29/5 -> 23/5 has word 122, a coding of the
   rotation by 2/3. F7 -- that orbit's T-parity density 3/5 is below
   1/log2 3 (27 < 32), so L320's delta_k drifts down along it; the T-values
   of every in-block run lie in [2^j, 3 2^j) (endpoint algebra, j <= 2000).

Which input would make it fail
------------------------------
A W value or recurrence off by one; a (j-free) geometric inequality that
fails for some m; a wrong delta closed form or a too-tight instance; a
wrong L* formula or hover cap; a region map leaving the block; a j <= 10
with no wrap-count excess within 40000 steps; or a finding witness that
does not hold.

Rerun
-----
    python3 g5_certificates_and_fence.py

Standard library only; exact integers and Fractions; deterministic. Exit
0 iff every check passes. Runtime about 8 s.
"""

import re
import sys
from fractions import Fraction
from itertools import product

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


def w_table(limit):
    end1, end2, end22 = 1, 1, 0
    out = [1, 2]
    for _ in range(2, limit + 1):
        end1, end2, end22 = end2 + end22, end1, end2
        out.append(end1 + end2 + end22)
    return out


W = w_table(3100)
BAD = re.compile("11|222")

# --- A. W -----------------------------------------------------------------------
check("W: regex brute count == suffix-state table, m <= 16",
      all(sum(1 for s in product("12", repeat=m) if not BAD.search("".join(s))) == W[m]
          for m in range(17)))
check("W(0..7) = 1,2,3,4,5,7,9,12", W[:8] == [1, 2, 3, 4, 5, 7, 9, 12])
check("W(m) = W(m-2) + W(m-3) for m = 4..1000, not at m = 3",
      all(W[m] == W[m - 2] + W[m - 3] for m in range(4, 1001)) and W[3] != W[1] + W[0])
check("3^m W(m) <= 2 4^m for m <= 1000; step certificate 7/3 < 64/27",
      all(3**m * W[m] <= 2 * 4**m for m in range(1001))
      and Fraction(7, 3) < Fraction(4, 3) ** 3)

# --- B. (d) geometric form, j-free ------------------------------------------------
check("(d) W(m)^2 9^m <= 2^(3+m+2 E_min(m+1)) for m = 0..3000 (j cancels)",
      all(W[m] ** 2 * 9**m <= 2 ** (3 + m + 2 * e_min(m + 1)) for m in range(3001)))
q_sq = Fraction(4, 3) ** 2 / 8
check("q^2 = 2/9 < 1/4, so q < 1/2 and q/(1-q) < 1", q_sq == Fraction(2, 9) < Fraction(1, 4))


# --- C. delta ---------------------------------------------------------------------
def delta_sq(l0):
    return 32 * (l0 + 1) ** 2 * Fraction(2, 9) ** (l0 - 1)


check("delta(10) = 1408/3^9, delta(15)^2 = 2048^2 32/3^28, delta(20) = 86016/3^19",
      delta_sq(10) == Fraction(1408, 3**9) ** 2
      and delta_sq(15) == Fraction(2048**2 * 32, 3**28)
      and delta_sq(20) == Fraction(86016, 3**19) ** 2)
check("delta(10) < 8/100, delta(15) < 1/400, delta(20) < 1/10000",
      delta_sq(10) < Fraction(8, 100) ** 2 and delta_sq(15) < Fraction(1, 400) ** 2
      and delta_sq(20) < Fraction(1, 10000) ** 2)
check("sharp thresholds: 412 < 1/delta(15) < 413 and 13512 < 1/delta(20) < 13513",
      Fraction(1, 413) ** 2 < delta_sq(15) < Fraction(1, 412) ** 2
      and Fraction(1, 13513) ** 2 < delta_sq(20) < Fraction(1, 13512) ** 2)
print(f"     so delta(15) < 1/410 holds (delta(15) 410 = {float(delta_sq(15) * 410**2) ** 0.5:.4f})")

# --- D. (e) -------------------------------------------------------------------------
check("L*(j) - 1 = ceil(2(j+1)/3), j = 2..20000",
      all(l_star(j) - 1 == -(-2 * (j + 1) // 3) for j in range(2, 20001)))
check("W(L*(j)-1)^25 < 6^25 2^(7(j+1)), j = 2..1500",
      all(W[l_star(j) - 1] ** 25 < 6**25 * 2 ** (7 * (j + 1)) for j in range(2, 1501)))
check("2^79 < 3^50, (4/3)^50 < 2^21 and 32/9 < 6",
      2**79 < 3**50 and Fraction(4, 3) ** 50 < 2**21 and Fraction(32, 9) < 6)

# --- E. (f) self-map ------------------------------------------------------------------
ok_e = True
for j in range(1, 2001):
    lo, hi, c_j = Fraction(2**j), Fraction(2 ** (j + 1)), Fraction(2 ** (j + 2) - 1, 3)
    ok_e &= lo < c_j < hi
    # f1 increasing on [lo, c_j): image [f1(lo), f1(c_j)) with f1(c_j) = hi
    ok_e &= lo <= (3 * lo + 1) / 2 and (3 * c_j + 1) / 2 == hi
    # f2 increasing on [c_j, hi): image [f2(c_j), f2(hi)) with f2(c_j) = lo
    ok_e &= (3 * c_j + 1) / 4 == lo and (3 * hi + 1) / 4 <= hi
check("(f) region-forced map sends [2^j, 2^(j+1)) into itself, j = 1..2000", ok_e)

# --- F. wrap-count excess -------------------------------------------------------------
ok_f = True
for j in range(2, 11):
    num, exp = 2**j, 0          # x = num / 2^exp, exact
    c_num = 2 ** (j + 2) - 1    # x < c_j  <=>  3 num < c_num 2^exp
    n = b = 0
    found = None
    while n < 40000:
        if 3 * num < c_num << exp:
            num, exp = 3 * num + (1 << exp), exp + 1
        else:
            num, exp = 3 * num + (1 << exp), exp + 2
            b += 1
        n += 1
        ok_f &= (2**j << exp) <= num < (2 ** (j + 1) << exp)
        if found is None and 2 ** (n + b) > 2 * 3**n:
            found = n
            break
    ok_f &= found is not None
    print(f"     j = {j:2d}: first n with 2^(n+b) > 2 3^n is n = {found}")
check("(f) real in-block orbits of 2^j exceed every beta-rotation coding's wrap count, j = 2..10",
      ok_f)

# --- G. finding witnesses ----------------------------------------------------------------
odds, x = [], 27
while x != 1:
    if x % 2:
        odds.append(x)
    x = (3 * x + 1) // 2 if x % 2 else x // 2
block2 = [y for y in odds if y.bit_length() - 1 == 2]
check("F5: delta(-1) = 0 < 1/4 <= block-2 mass of the orbit of 27 (run {5}); delta(0) = 12",
      delta_sq(-1) == 0 and block2 == [5] and l_star(2) == 3 and delta_sq(0) == 144)
orbit, word, x = [Fraction(23, 5)], [], Fraction(23, 5)
for _ in range(3):
    if x < Fraction(2**4 - 1, 3):
        x, letter = (3 * x + 1) / 2, 1
    else:
        x, letter = (3 * x + 1) / 4, 2
    orbit.append(x)
    word.append(letter)
check("F6: j = 2 real orbit 23/5 -> 37/5 -> 29/5 -> 23/5 has word 122",
      orbit == [Fraction(23, 5), Fraction(37, 5), Fraction(29, 5), Fraction(23, 5)]
      and word == [1, 2, 2])
ok_g = 3**3 < 2**5
for j in range(2, 2001):
    # the largest T-value of a run is (3 (2^{j+1}-1) + 1)/2 = 3 2^j - 1
    ok_g &= (3 * (2 ** (j + 1) - 1) + 1) // 2 == 3 * 2**j - 1 < 3 * 2**j
    # the smallest is an odd point >= 2^j; the even value after a high point is >= 2^{j+1}
    ok_g &= (3 * ((2 ** (j + 2) - 2) // 3 + 1) + 1) // 2 >= 2 ** (j + 1)
check("F7: parity density 3/5 < 1/log2 3 (27 < 32); run T-values in [2^j, 3 2^j), j <= 2000",
      ok_g)

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
