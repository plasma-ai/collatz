#!/usr/bin/env python3
"""Is Corollary TM subsumed by Corollary LC2?
Compute the exact factor complexity p_d(n) of the Thue-Morse DEPTH word
d_i = 2 + theta_i (a bijective letter recoding of Thue-Morse, so p_d = p_theta)
and compare against the LC2 floor kappa_* = 3/(3 log2 3 - 4)."""
import math

N = 1 << 17
tm = bytearray(N)
for i in range(1, N):
    tm[i] = tm[i >> 1] ^ (i & 1)
w = bytes(2 + b for b in tm)

kappa = 3 / (3 * math.log2(3) - 4)
print(f"kappa_* = {kappa:.7f}")
print(f"{'n':>6} {'p_d(n)':>9} {'p_d(n)/n':>10} {'floor kappa_*n':>15} {'below floor?':>13}")
for n in (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096):
    seen = set()
    for i in range(0, N - n):
        seen.add(w[i:i + n])
    p = len(seen)
    print(f"{n:>6} {p:>9} {p/n:>10.5f} {kappa*n:>15.2f} {str(p < kappa*n):>13}")
print("known classical bound: 3n <= p_TM(n) <= (10/3)n for n>=3 "
      f"-> limsup p/n <= 3.3333 < kappa_* = {kappa:.4f}")
