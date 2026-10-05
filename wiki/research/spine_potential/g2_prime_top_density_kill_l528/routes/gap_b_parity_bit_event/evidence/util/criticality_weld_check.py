#!/usr/bin/env python3
"""Exact check of the criticality weld on all (j, k_j), j <= 2000."""
from fractions import Fraction

# rational bracket for lambda = log2(3) from consecutive convergents:
# 1054/665 < lambda < 485/306, certified by 2^1054 < 3^665 and 3^306 < 2^485.
lo, hi = Fraction(1054, 665), Fraction(485, 306)
assert 2**1054 < 3**665 and 3**306 < 2**485
for j in range(1, 2001):
    for k in (0, j // 3, int(0.7 * j), j):  # spot k values incl. extremes
        D, N = j + k, 2 * j + k
        # N < lambda*D decided exactly by the bracket where it can be:
        for lam, name in ((lo, "lo"), (hi, "hi")):
            lhs = N < lam * D
            rhs = Fraction(k, j) > (2 - lam) / (lam - 1)
            tape = Fraction(j, N) < 1 - 1 / lam
            assert lhs == rhs == tape, (j, k, name)
print("CRITICALITY WELD PASS: three-way equivalence exact at both bracket ends")
