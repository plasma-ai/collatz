#!/usr/bin/env python3
"""Evidence for L155 (bounded-inventory channel collapse).

What this checks
----------------
1. The witness family exactly, j = 1..40 (--quick: 1..20): each
   w_j = (100)^j (10)^j is a golden-mean word with a = 2j, e = 3j
   and expanding multiplier (9/8)^j > 1; its affine fixed point x_j
   (recomputed symbol by symbol in exact rationals) matches the
   closed form x_j - 1 = 2 (3^j - 2^j) 4^j / (8^j - 9^j); the germ
   is realizable (the C-itinerary of x_j is w_j, returning to x_j);
   v_2(x_j - 1) = 2j + 1 exactly; the odd-denominator inventory
   obeys q_j + |r_j| >= 2^{2j + 1}; and the bounded orbit
   1 -> 4 -> 2 arrives at x_j at depth exactly 2j + 1 computed both
   ways (v_2(1 - x_j) and the read-out v_2(q_j - r_j)).
2. Necessity pinned against a concrete bound: with B = 200 the
   sequence-level floor value >= (2^d - B)/B is VIOLATED by the
   witness family from j = 5 on (depth 11 at value 1 would force
   value >= 9), while the inventory q_j + |r_j| exceeds B exactly
   from the first violating j -- the hypothesis, not the floor, is
   what fails.
3. The corrected floor and read-out determinism on a full
   bounded-inventory grid: every negative germ x = -P/q with q odd,
   gcd(P, q) = 1 and inventory q + P <= B (B = 60 in --quick, 200
   in full mode), against every value of the 27-orbit and 15099's
   first 60 values: at every arrival (depth >= 1) the read-out
   d = v_2(qn + P) equals v_2(n - x) computed in exact rationals,
   the per-germ floor n >= (2^d - P)/q holds, and the chained
   inventory floor n >= (2^d - B)/B holds.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s in --quick mode; ~1.5 s in full mode (the modes
differ in the j-sweep depth and the grid inventory bound).
"""

import sys
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser, v2

# ------------------------------------------------------------- charter map


def c_rat(x, m=3):
    """One charter step on a rational with odd denominator."""
    if x.numerator % 2 == 0:
        return x / 2
    return m * x + 1


def c_int(n, m=3):
    """One charter step on an integer."""
    return n // 2 if n % 2 == 0 else m * n + 1


def v2x(x):
    """2-adic valuation of a nonzero int or Fraction (odd denom)."""
    if isinstance(x, Fraction):
        return v2(x.numerator)
    return v2(x)


def word_fixed_point(word):
    """Affine (M, c) of a 01-word in word order, and its fixed point."""
    M, c = Fraction(1), Fraction(0)
    for symbol in word:
        if symbol == '1':
            M, c = 3 * M, 3 * c + 1
        else:
            M, c = M / 2, c / 2
    return M, c / (1 - M)


# ------------------------------------------------------------------- main

arguments = evidence_parser(
    'Verify L155: the (100)^j (10)^j witness family (closed form, '
    'valuation 2j + 1, realizability, inventory blow-up, bounded-orbit '
    'depths), the pinned B = 200 necessity contrast, and the corrected '
    'floor with read-out determinism on a bounded-inventory germ '
    'grid.').parse_args()
checker = Checker()

j_max = 20 if arguments.quick else 40
B_grid = 60 if arguments.quick else 200

# 1. the witness family, exactly
ok = True
for j in range(1, j_max + 1):
    word = '100' * j + '10' * j
    ok = ok and '11' not in word + word[0]          # golden-mean, cyclic
    ok = ok and word.count('1') == 2 * j and word.count('0') == 3 * j
    M, x = word_fixed_point(word)
    ok = ok and M == Fraction(9, 8) ** j and M > 1  # expanding
    closed = Fraction(2 * (3 ** j - 2 ** j) * 4 ** j, 8 ** j - 9 ** j)
    ok = ok and x - 1 == closed                     # closed form
    ok = ok and x.denominator % 2 == 1              # legitimate germ
    ok = ok and v2x(x - 1) == 2 * j + 1             # valuation, exact
    z = x                                           # realizability
    for symbol in word:
        if z.numerator % 2 != int(symbol):
            ok = False
            break
        z = c_rat(z)
    ok = ok and z == x
    q, r = x.denominator, x.numerator
    ok = ok and q + abs(r) >= 1 << (2 * j + 1)      # inventory blow-up
    ok = ok and v2(q * 1 - r) == 2 * j + 1          # read-out at value 1
orbit = [1, 4, 2, 1, 4, 2]
ok = ok and all(c_int(orbit[i]) == orbit[i + 1] for i in range(5))
checker.check(f'witness family j = 1..{j_max}: golden-mean expanding '
              'words, closed form, v_2(x_j - 1) = 2j + 1, realizable '
              'germs, inventory >= 2^(2j+1), and the bounded orbit '
              '1 -> 4 -> 2 arriving at depth 2j + 1', ok)

# 2. necessity pinned at B = 200
B = 200
ok = True
for j in range(1, j_max + 1):
    d = 2 * j + 1
    _, x = word_fixed_point('100' * j + '10' * j)
    inventory = x.denominator + abs(x.numerator)
    floor = Fraction((1 << d) - B, B)
    if floor > 1:                       # floor would exclude value 1 ...
        ok = ok and inventory > B       # ... only where the bound fails
checker.check('necessity at B = 200: wherever the sequence-level floor '
              '(2^d - B)/B would exclude the orbit value 1 (from j = 5, '
              'floor > 9), the family inventory already exceeds B -- '
              'the hypothesis, not the floor, is what fails',
              ok and Fraction((1 << 11) - 200, 200) > 9)

# 3. corrected floor + read-out determinism on the bounded grid
values = []
n = 27
while n != 1:
    values.append(n)
    n = c_int(n)
values.append(1)
n = 15099
for _ in range(61):
    values.append(n)
    n = c_int(n)
ok, arrivals = True, 0
for q in range(1, B_grid, 2):
    for P in range(1, B_grid + 1 - q):
        if gcd(P, q) != 1:
            continue
        x = Fraction(-P, q)
        for n in values:
            if (q * n + P) % 2:
                continue
            d = v2(q * n + P)                       # the read-out
            arrivals += 1
            ok = ok and d == v2x(n - x)             # determinism
            ok = ok and n >= Fraction((1 << d) - P, q)      # per-germ
            ok = ok and n >= Fraction((1 << d) - B_grid, B_grid)
checker.check(f'corrected floor and read-out determinism at every '
              f'arrival of the 27-orbit and 15099 values on the full '
              f'inventory grid q + P <= {B_grid} ({arrivals} arrivals)',
              ok and arrivals > 0)

sys.exit(checker.finish())
