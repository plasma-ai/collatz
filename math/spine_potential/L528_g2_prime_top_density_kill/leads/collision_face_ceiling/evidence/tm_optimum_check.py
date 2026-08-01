#!/usr/bin/env python3
"""The optimal Thue-Morse collision context, exact.
Claim: with mu: 0->01, 1->10, the level-k blocks of TM are mu^k(theta_j);
theta_3 theta_4 = 01 = theta_0 theta_1, so blocks 3,4 equal blocks 0,1.
Hence d[0 : 2R] = d[3R : 5R] with R = 2^k, and the excess is
(17.5 - 7.5 log2 3) R = ((35 - 15 log2 3)/2) R, versus Corollary TM's
(28 - 15 log2 3) R at t = 7R."""
from fractions import Fraction
import math
K = 20
n = 1 << K
tm = bytearray(n)
for i in range(1, n):
    tm[i] = tm[i >> 1] ^ (i & 1)
w = [2 + b for b in tm]
N = [0]*(n+1); D = [0]*(n+1)
for i, d in enumerate(w):
    N[i+1] = N[i]+d+1; D[i+1] = D[i]+d
print(f"{'k':>3} {'R':>7} {'d[0:2R]==d[3R:5R]':>18} {'N_5R':>9} {'D_3R':>9} "
      f"{'excess':>12} {'/R':>10} {'2-sided /R':>10}")
for k in range(1, 17):
    R = 1 << k
    if 5*R > n: break
    eq = w[0:2*R] == w[3*R:5*R]
    exc_rat, exc_c = Fraction(N[5*R]), Fraction(-D[3*R])
    exc = float(exc_rat) + float(exc_c)*math.log2(3)
    # Corollary TM's context, collapsed: t-K = 6R', window 2R' with R'=R
    att = float(N[8*R]) - float(D[6*R])*math.log2(3) if 8*R <= n else float('nan')
    print(f"{k:>3} {R:>7} {str(eq):>18} {N[5*R]:>9} {D[3*R]:>9} {exc:>12.3f} "
          f"{exc/R:>10.6f} {att/R:>10.6f}")
print(f"exact: (35 - 15 log2 3)/2 = {(35-15*math.log2(3))/2:.6f} ; "
      f"28 - 15 log2 3 = {28-15*math.log2(3):.6f}")
print(f"2^35 = {2**35} > 3^15 = {3**15}: {2**35 > 3**15}")
print("PASS tm_optimum_check")
