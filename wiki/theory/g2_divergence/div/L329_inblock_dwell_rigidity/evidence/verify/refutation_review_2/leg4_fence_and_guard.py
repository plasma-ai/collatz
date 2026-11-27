#!/usr/bin/env python3
"""Leg 4 -- the word-level fence (f) and the corridor fact behind the GUARD.

What this leg checks
--------------------
A. Region maps (f): with c_j = (2^{j+2}-1)/3, c_j - b_j is 1 for even j
   and 1/3 for odd j; f_1(x) = (3x+1)/2 maps [2^j, c_j) onto
   [(3 2^j+1)/2, 2^{j+1}) and f_2(x) = (3x+1)/4 maps [c_j, 2^{j+1}) onto
   [2^j, 3 2^{j-1} + 1/4), both inside [2^j, 2^{j+1}); j = 1..200.
B. Greedy fence (f), exact: for j = 2..40, starting from
   S_0 = [2^j, 2^{j+1}), choose at each step the region whose
   intersection with S_k is the longer piece, map it, and record the
   letter, for M = 300 steps. Then pull the midpoint of S_M back through
   the inverse letter maps to a start x_0, and check by exact forward
   iteration of the region-forced map that x_0 lies in B_j and that its
   first M letters are the recorded word. A nonempty real realizer set
   for a word of length 300 is thereby exhibited for every such j.
C. Strong-reading attack on "so not an exact rotation coding". For
   j = 2..6 the leg finds a periodic orbit of the real region-forced
   map (float search for a candidate word, then EXACT verification:
   the fixed point x* = b/(1-a) of the composed affine branch
   x -> a x + b follows the word cyclically through the correct
   regions and returns to x*). For each it checks 3^n < 2^E, where n
   is the period in odd steps and E its v-sum. That one inequality
   says three things: the orbit attracts within its cylinder; its
   wrap frequency b/n exceeds log2 3 - 1 (so its coding is a rational
   rotation coding, not the coding of the rotation by log2 3 - 1);
   and its T-parity density n/E is below 1/log2 3, so
   delta_k = O_k log2 3 - k (L320's coordinate) drifts to -infinity
   along it. (For larger j the contraction factor is about
   1 - 2^{-j}/3 per step, so a 20000-step float search does not settle;
   at j = 10 and 16 it proposes words that the exact verification
   rejects. One exact witness suffices for this attack.)
D. Value corridor of the GUARD: for every odd x in B_j, j = 2..16, all
   T-values of the in-block run from x (its odd points and, for each
   v=2 step, the even value (3y+1)/2 between them) lie in
   [2^j, 3 2^j); and the extremes come within a factor
   (1 + 2^{2-j}) of both ends for j >= 6 -- log-width exactly log2 3.

Which input would make it fail
------------------------------
A region map image leaving the block; a greedy step with both pieces
degenerate; a pulled-back start whose itinerary differs from the
recorded word; a claimed periodic point that fails exact verification
or has 3^n >= 2^E; a run T-value outside [2^j, 3 2^j); or extremes that
do not approach the corridor ends.

Rerun
-----
    python3 leg4_fence_and_guard.py

Standard library only. Verdict paths use exact integers and Fractions;
floats appear only in the candidate search of C, whose output is
re-verified exactly. Deterministic. Exit 0 iff every check passes.
Runtime under 1 s.
"""

import sys
from fractions import Fraction

FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def c_of(j):
    return Fraction(2 ** (j + 2) - 1, 3)


def b_of(j):
    return (2 ** (j + 2) - 2) // 3


def step(x, j):
    """Region-forced real map on [2^j, 2^{j+1}); returns (image, letter)."""
    if x < c_of(j):
        return (3 * x + 1) / 2, 1
    return (3 * x + 1) / 4, 2


# --- A. region maps ---------------------------------------------------
ok_a = True
for j in range(1, 201):
    c_j = c_of(j)
    ok_a &= c_j - b_of(j) == (1 if j % 2 == 0 else Fraction(1, 3))
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    ok_a &= (3 * lo + 1) / 2 == Fraction(3 * 2**j + 1, 2) and (3 * c_j + 1) / 2 == hi
    ok_a &= (3 * c_j + 1) / 4 == lo
    ok_a &= (3 * hi + 1) / 4 == Fraction(3 * 2 ** (j - 1)) + Fraction(1, 4)
    ok_a &= lo <= Fraction(3 * 2**j + 1, 2) and Fraction(3 * 2 ** (j - 1)) + Fraction(1, 4) <= hi
check("(f) region maps send each region into B_j, j = 1..200", ok_a)

# --- B. greedy fence ----------------------------------------------------
ok_b = True
for j in range(2, 41):
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    c_j = c_of(j)
    s_lo, s_hi = lo, hi
    word = []
    for _ in range(300):
        low_piece = (s_lo, min(s_hi, c_j))
        high_piece = (max(s_lo, c_j), s_hi)
        len_low = low_piece[1] - low_piece[0]
        len_high = high_piece[1] - high_piece[0]
        if max(len_low, len_high) <= 0:
            ok_b = False
            break
        if len_low >= len_high:
            s_lo, s_hi = (3 * low_piece[0] + 1) / 2, (3 * low_piece[1] + 1) / 2
            word.append(1)
        else:
            s_lo, s_hi = (3 * high_piece[0] + 1) / 4, (3 * high_piece[1] + 1) / 4
            word.append(2)
        ok_b &= lo <= s_lo < s_hi <= hi
    # pull the midpoint back to a start
    x = (s_lo + s_hi) / 2
    for letter in reversed(word):
        x = (2**letter * x - 1) / 3
    start = x
    got = []
    for _ in range(len(word)):
        ok_b &= lo <= x < hi
        x, letter = step(x, j)
        got.append(letter)
    ok_b &= got == word and lo <= start < hi
check("(f) greedy words of length 300 have exact real realizers, j = 2..40", ok_b)


# --- C. periodic orbits of the real map ---------------------------------
def find_period(j):
    """Float search for a candidate periodic word, then exact verification."""
    x = float(2**j)
    c_j = float(c_of(j))
    letters = []
    for _ in range(20000):
        if x < c_j:
            x, letter = (3 * x + 1) / 2, 1
        else:
            x, letter = (3 * x + 1) / 4, 2
        letters.append(letter)
    tail = letters[-4000:]
    for n in range(1, 400):
        if all(tail[i] == tail[i + n] for i in range(len(tail) - n)):
            return tail[-n:]
    return None


ok_c = True
periodic = []
for j in range(2, 7):
    word = find_period(j)
    if word is None:
        ok_c = False
        continue
    # composed affine branch over one period, applied letter by letter
    a, b = Fraction(1), Fraction(0)
    for letter in word:
        a, b = 3 * a / 2**letter, (3 * b + 1) / 2**letter
    x_star = b / (1 - a)
    x = x_star
    got = []
    for _ in word:
        ok_c &= 2**j <= x < 2 ** (j + 1)
        x, letter = step(x, j)
        got.append(letter)
    ok_c &= got == word and x == x_star
    n_odd, e_sum = len(word), sum(word)
    ok_c &= 3**n_odd < 2**e_sum
    periodic.append((j, n_odd, word.count(2), e_sum))
print("     j  period n  wraps  E   (wrap freq vs log2 3 - 1 = 0.58496)")
for j, n_odd, wraps, e_sum in periodic:
    print(f"    {j:3d} {n_odd:6d} {wraps:6d} {e_sum:4d}   {wraps / n_odd:.5f}")
check("strong reading of 'not an exact rotation coding': exact periodic real "
      "orbits with 3^n < 2^E exist, j = 2..6", ok_c and len(periodic) == 5)

# --- D. value corridor ----------------------------------------------------
ok_d = True
for j in range(2, 17):
    low_val, high_val = None, None
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        y = x
        while True:
            z = 3 * y + 1
            v = (z & -z).bit_length() - 1
            nxt = z >> v
            if nxt.bit_length() - 1 != j:
                break
            inner = [nxt] + ([z >> 1] if v == 2 else [])
            for value in inner + [y]:
                ok_d &= 2**j <= value < 3 * 2**j
                low_val = value if low_val is None else min(low_val, value)
                high_val = value if high_val is None else max(high_val, value)
            y = nxt
    if j >= 6:
        ok_d &= low_val * 2**j <= 2**j * 2**j + 2 ** (j + 2)
        ok_d &= high_val * (1 + Fraction(1, 2 ** (j - 2))) >= 3 * 2**j
check("GUARD corridor: in-run T-values lie in [2^j, 3 2^j) and approach both "
      "ends, j = 2..16", ok_d)

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
