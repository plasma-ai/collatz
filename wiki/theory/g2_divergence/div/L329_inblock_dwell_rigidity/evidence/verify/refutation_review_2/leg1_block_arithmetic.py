#!/usr/bin/env python3
"""Leg 1 -- block arithmetic of L329 (a), (b) and the word count W of (c).

What this leg checks
--------------------
A. Letter dichotomy (a) by boundary-point algebra, for every j = 2..400.
   Each in-block condition is monotone in x, so it suffices to check
   the extreme odd points of each region and the two odd points next
   to the threshold. For the threshold t_j := b_j + 1 the leg checks:
   ceil((2^{j+2}-1)/3) == t_j (the complement identity), the largest
   odd x with x <= b_j has its v=1 image in B_j and its v=2 image in
   B_{j-1}, the smallest odd x > b_j has its v=1 image in B_{j+1} and
   its v=2 image in B_j, the v=1 image of the top odd point is below
   2^{j+2}, the v=2 image of the bottom odd point is >= 2^{j-1}, and
   3 x + 1 < 2^{j+3} for the top odd point (v >= 3 exits below). The
   low odd region is empty exactly at j = 2 (b_2 = 4), so letter 1
   never occurs in B_2; the leg asserts that instead of testing an
   empty region.
   It then sweeps every odd x in B_j for j = 2..14 directly (a route
   that does not rely on monotonicity).
B. Exclusions (b): no 11 -- the least possible v=1 image (3 2^j + 4)/2
   of an odd x > 2^j exceeds b_j, for j = 2..400; no 222 --
   27 x + 37 < 2^{j+6} at the top odd point, j = 1..400. Negative
   control: the pattern 22 IS realizable by integers (so the 222 bound
   is not vacuous), witnessed by an exhaustive search in j = 2..10.
C. Word count W, by a route different from string matching: words are
   bitmasks and the forbidden patterns are bit tests. Checks the table
   W(0..7) = 1,2,3,4,5,7,9,12, the recurrence W(m) = W(m-2) + W(m-3)
   for m = 4..300 (from an independent transfer-matrix count), that
   it FAILS at m = 3 (so "for m >= 4" is the right scope), and the
   bound 3^m W(m) <= 2 4^m for m = 0..1000.
D. E bracket (b) audited in the claim's own units: over all words of
   length m with no 11 and no 222, min E = m + floor(m/2) and
   max E = m + ceil(2m/3) exactly, m = 0..20; and a = #1s <= ceil(m/2),
   b = #2s <= ceil(2m/3) are the exact maxima.

Which input would make it fail
------------------------------
A wrong threshold (e.g. b_j off by one for one parity of j), a block
where a v=1 image of a low point leaves B_j, a 222 pattern with all four
points in B_j, a W value off by one, a recurrence that holds at m = 3,
or an E extreme different from the stated formula. Each check compares
both sides of a boundary and fails if either side is wrong.

Rerun
-----
    python3 leg1_block_arithmetic.py

Standard library only; exact integers and Fractions only; deterministic.
Exit 0 iff every check passes. Runtime about 3 s.
"""

import sys
from fractions import Fraction
from itertools import product

FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def b_of(j):
    return (2 ** (j + 2) - 2) // 3


def block_of(y):
    """Dyadic block index of a positive rational y (y in [2^k, 2^{k+1}))."""
    y = Fraction(y)
    k = 0
    while Fraction(2) ** (k + 1) <= y:
        k += 1
    while Fraction(2) ** k > y:
        k -= 1
    return k


# --- A. letter dichotomy by boundary algebra -------------------------
ok_a = True
for j in range(2, 401):
    b_j = b_of(j)
    t_j = b_j + 1
    # complement identity, both parities of j
    ok_a &= -(-(2 ** (j + 2) - 1) // 3) == t_j
    # largest odd x <= b_j and smallest odd x > b_j
    lo_top = b_j if b_j % 2 else b_j - 1
    hi_bot = t_j if t_j % 2 else t_j + 1
    bottom, top = 2**j + 1, 2 ** (j + 1) - 1
    # the low odd region is empty exactly at j = 2 (b_2 = 4)
    ok_a &= (bottom > lo_top) == (j == 2)
    ok_a &= lo_top < hi_bot <= top
    # v=1: low points stay (check both extremes of a nonempty low region)
    for x in ((bottom, lo_top) if bottom <= lo_top else ()):
        ok_a &= block_of(Fraction(3 * x + 1, 2)) == j
        ok_a &= block_of(Fraction(3 * x + 1, 4)) == j - 1
    # v=1 from the high region goes to B_{j+1}; v=2 stays in B_j
    for x in (hi_bot, top):
        ok_a &= block_of(Fraction(3 * x + 1, 2)) == j + 1
        ok_a &= block_of(Fraction(3 * x + 1, 4)) == j
    # v >= 3 exits below 2^j even from the top point
    ok_a &= 3 * top + 1 < 2 ** (j + 3)
check("(a) dichotomy at b_j by boundary algebra, j = 2..400", ok_a)

ok_sweep = True
for j in range(2, 15):
    b_j = b_of(j)
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        k1 = block_of(Fraction(3 * x + 1, 2))
        k2 = block_of(Fraction(3 * x + 1, 4))
        ok_sweep &= (k1 == j) == (x <= b_j)
        ok_sweep &= k1 in (j, j + 1)
        ok_sweep &= (k2 == j) == (x > b_j)
        ok_sweep &= k2 in (j - 1, j)
        for v in range(3, j + 6):
            ok_sweep &= Fraction(3 * x + 1, 2**v) < 2**j
check("(a) dichotomy, direct sweep of every odd x, j = 2..14", ok_sweep)

# --- B. exclusions ----------------------------------------------------
ok_b = True
for j in range(2, 401):
    # least v=1 image of an odd point of B_j is (3 (2^j+1) + 1)/2
    ok_b &= Fraction(3 * (2**j + 1) + 1, 2) > b_of(j)
    # the claim's weaker cross-multiplication 9 2^j + 3 > 8 2^j - 4
    ok_b &= 9 * 2**j + 3 > 8 * 2**j - 4
for j in range(1, 401):
    ok_b &= 27 * (2 ** (j + 1) - 1) + 37 < 2 ** (j + 6)
check("(b) no-11 and no-222 boundary algebra, j up to 400", ok_b)

# negative control: 22 is realized by integers inside one block
found_22 = None
for j in range(2, 11):
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        y = 3 * x + 1
        if y % 4 == 0 and (y // 4) % 2 == 1 and block_of(y // 4) == j:
            z = 3 * (y // 4) + 1
            if z % 4 == 0 and (z // 4) % 2 == 1 and block_of(z // 4) == j:
                found_22 = (j, x, y // 4, z // 4)
                break
    if found_22:
        break
print(f"     22 witness (j, x, x1, x2) = {found_22}")
check("(b) control: an in-block 22 exists, so 222 is the first exclusion",
      found_22 is not None)


# --- C. word count W ---------------------------------------------------
def admissible_bits(mask, m):
    """Bit i = 1 means letter 1, bit i = 0 means letter 2."""
    for i in range(m - 1):
        if (mask >> i) & 1 and (mask >> (i + 1)) & 1:
            return False
    for i in range(m - 2):
        if not ((mask >> i) & 1 or (mask >> (i + 1)) & 1 or (mask >> (i + 2)) & 1):
            return False
    return True


def w_bits(m):
    return sum(1 for mask in range(2**m) if admissible_bits(mask, m))


def w_matrix(limit):
    """Transfer count over the last two letters (pairs), not suffix runs."""
    out = [1]
    if limit >= 1:
        out.append(2)
    # state = last two letters (a, b); start with all admissible pairs
    counts = {(1, 2): 1, (2, 1): 1, (2, 2): 1}
    if limit >= 2:
        out.append(sum(counts.values()))
    for _ in range(3, limit + 1):
        nxt = {}
        for (a, b), c in counts.items():
            for z in (1, 2):
                if b == 1 and z == 1:
                    continue
                if a == 2 and b == 2 and z == 2:
                    continue
                nxt[(b, z)] = nxt.get((b, z), 0) + c
        counts = nxt
        out.append(sum(counts.values()))
    return out


W = w_matrix(1000)
check("W: bitmask enumeration == transfer count, m <= 20",
      all(w_bits(m) == W[m] for m in range(21)))
check("W(0..7) = 1,2,3,4,5,7,9,12", W[:8] == [1, 2, 3, 4, 5, 7, 9, 12])
check("W(m) = W(m-2) + W(m-3) for m = 4..300",
      all(W[m] == W[m - 2] + W[m - 3] for m in range(4, 301)))
check("recurrence fails at m = 3 (scope 'm >= 4' is needed)",
      W[3] != W[1] + W[0])
check("W(m) <= 2 (4/3)^m as 3^m W(m) <= 2 4^m, m = 0..1000",
      all(3**m * W[m] <= 2 * 4**m for m in range(1001)))

# --- D. E bracket extremes in the claim's own units ---------------------
ok_d = True
for m in range(0, 21):
    es, a_s, b_s = [], [], []
    for word in product((1, 2), repeat=m):
        text = "".join(map(str, word))
        if "11" in text or "222" in text:
            continue
        a = word.count(1)
        b = word.count(2)
        es.append(m + b)
        a_s.append(a)
        b_s.append(b)
        ok_d &= sum(word) == m + b
    ok_d &= min(es) == m + m // 2
    ok_d &= max(es) == m + -(-2 * m // 3)
    ok_d &= max(a_s) == -(-m // 2)
    ok_d &= max(b_s) == -(-2 * m // 3)
check("(b) E_min and E_max are the exact extremes over admissible words, m <= 20",
      ok_d)

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
