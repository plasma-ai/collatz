#!/usr/bin/env python3
"""Where does the exact heavy-count sweep first reject a planted rate or a
planted heaviness threshold?  Exact integers via a Pascal row; the planted
rate r is tested as #heavy(k) <= 2^k * exp(-k r) using a rational LOWER
bound on exp(-r) (alternating series, 4 terms), which can only make the
test stricter, so a 'pass' below is a genuine pass of the author-style test
and a 'first failure' is a lower bound on where the author's own test would
first fail (it could be a little later)."""
from fractions import Fraction as F
import sys
def lower_exp_neg(r):  # 1 - r + r^2/2 - r^3/6 <= e^{-r}
    return 1 - r + r * r / 2 - r ** 3 / 6
def first_fail(rate, gamma_num=11, gamma_den=20, kmax=3000):
    L = lower_exp_neg(rate)
    row = [1]
    for k in range(1, kmax + 1):
        row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
        thr = -((-gamma_num * k) // gamma_den)
        heavy = sum(row[thr:])
        if heavy * L.denominator ** k > 2 ** k * L.numerator ** k:
            return k
    return None
print('planted rate 1/200 (claimed):   first failure k =', first_fail(F(1, 200), kmax=1500))
print('planted rate 1/199:              first failure k =', first_fail(F(1, 199), kmax=3000))
print('planted rate 1/190:              first failure k =', first_fail(F(1, 190), kmax=3000))
print('planted rate 1/150:              first failure k =', first_fail(F(1, 150), kmax=3000))
print('planted rate 1/100:              first failure k =', first_fail(F(1, 100), kmax=3000))
print('planted gamma = 1/2 at rate 1/200: first failure k =', first_fail(F(1, 200), 1, 2, kmax=1000))
print('planted gamma = 13/25 at rate 1/200: first failure k =', first_fail(F(1, 200), 13, 25, kmax=3000))
print('planted gamma = 27/50 at rate 1/200: first failure k =', first_fail(F(1, 200), 27, 50, kmax=3000))
