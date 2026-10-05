#!/usr/bin/env python3
"""Numerical probe of L32 (i) and (ii) on the genuine shortcut map
T(n) = n/2 (even), (3n+1)/2 (odd), s = id, pi = parity -- a class-A member
with (C0, C1, C2) = (1, 1, 1).  This is a sanity/refutation probe, not a
proof: (i) compares #{n <= N : sigma(n) > k}/N against exp(-k/200) and the
proof's covering bound #heavy(k)/2^k; (ii) counts n in (sqrt N, N] whose
orbit has not dipped below n^0.97 within a step cap (an upper estimate of
#(E cap shell)) and reports the fraction."""
import math, sys
from math import comb

def T(n): return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

N = 1 << 20
KMAX = 60
# sigma(n) computed up to KMAX steps
tail = [0] * (KMAX + 1)   # tail[k] = #{n <= N : sigma(n) > k}
for n in range(1, N + 1):
    m = n; k = 0
    while k < KMAX:
        m = T(m); k += 1
        if m < n: break
    else:
        k = KMAX + 1  # sigma > KMAX
    # sigma(n) = k if dipped at step k, else > KMAX
    for j in range(1, min(k, KMAX + 1)):
        tail[j] += 1
    if k == KMAX + 1:
        tail[KMAX] += 1
def heavy_frac(k):
    thr = -((-11 * k) // 20)
    return sum(comb(k, a) for a in range(thr, k + 1)) / 2 ** k
print(f'(i) N = 2^20: k, #{{sigma>k}}/N, exp(-k/200), covering bound #heavy(k)/2^k')
viol = False
for k in (1, 2, 3, 5, 10, 20, 30, 40, 50, 60):
    frac = tail[k] / N
    print(f'   k={k:3d}  {frac:.6f}  {math.exp(-k/200):.6f}  {heavy_frac(k):.6f}')
    if frac > math.exp(-k / 200): viol = True
print('(i) any violation of exp(-k/200) at N = 2^20:', viol)

theta = 0.97
N2 = 1 << 16
cap = 5000
undecided = 0; total = 0
lo = int(math.isqrt(N2))
for n in range(lo + 1, N2 + 1):
    total += 1
    target = n ** theta
    m = n; k = 0; dipped = False
    while k < cap:
        m = T(m); k += 1
        if m < target: dipped = True; break
    if not dipped: undecided += 1
print(f'(ii) shell (sqrt N, N], N = 2^16: {undecided} of {total} not dipped below n^0.97 within {cap} steps (fraction {undecided/total:.6f})')
