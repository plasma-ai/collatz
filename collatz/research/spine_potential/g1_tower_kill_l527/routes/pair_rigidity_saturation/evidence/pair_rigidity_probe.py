#!/usr/bin/env python3
import sys
from math import ceil

def toll_r(d, g, dp):
    M = 1 << (g + dp)
    return (pow(3, -d, M) * (1 - (1 << g))) % M

# Test 1: two-g elimination on real residues, relaxed j
t1_hits = t1_checked = 0
t1_fail = []
for d in range(1, 36):
    for G in range(1, 11):
        for dp in range(G + 5, 44):
            j = dp - G - 3
            if j < 1: continue
            r1 = toll_r(d, G, dp); r2 = toll_r(d, G + 1, dp)
            if r1 < (1 << (G + j)) and r2 < (1 << (G + 1 + j)):
                t1_checked += 1
                ok = (r1 % ((1 << G) - 1) == 0)
                if ok:
                    a = r1 // ((1 << G) - 1)
                    ok = (r2 == a * ((1 << (G + 1)) - 1)) and ((a * pow(3, d) + 1) % (1 << (G + 1 + dp)) == 0) and (a & 1) and a < (1 << (j + 1))
                t1_hits += ok
                if not ok: t1_fail.append((d, G, dp, j, r1, r2))
print(f"TEST1: {t1_hits}/{t1_checked} double-failures obey factorization+pure-form; fails={t1_fail[:5]}", flush=True)

# Test 2: cross-d dichotomy at fixed kappa
kappa, A = 22, 9
Mk = 1 << kappa; period = 1 << (kappa - 2); inv3 = pow(3, -1, Mk)
S = []; x = Mk - 1
for d in range(period):
    if x < (1 << A): S.append((d, x))
    x = (x * inv3) % Mk
smax = int((kappa) / 1.58) + 2
pairs = viol = 0
for i in range(len(S)):
    for k in range(i + 1, len(S)):
        s = S[k][0] - S[i][0]
        if s > smax: break
        t = pow(3, s) * S[k][1]
        if t < Mk:
            pairs += 1
            if S[i][1] != t: viol += 1
print(f"TEST2: |S|={len(S)}, no-wrap close pairs={pairs}, violations={viol}", flush=True)
# gap histogram of S (consecutive)
gaps = [S[i+1][0]-S[i][0] for i in range(len(S)-1)]
print(f"TEST2 gaps: min={min(gaps)}, count(gaps<=smax)={sum(g<=smax for g in gaps)}", flush=True)

# Test 3: designed schedule, 35 blocks
d = 20; bad = 0; minm = None
for i in range(35):
    dp = -(-6 * d // 5); G = -(-3 * d // 10); j = ceil(0.15 * dp)
    best = -10**9; good = False
    for g in (G, G + 1):
        r = toll_r(d, g, dp)
        m = (r.bit_length() - 1) - (g + j)
        best = max(best, m)
        if r >= (1 << (g + j)): good = True
    if not good: bad += 1
    minm = best if minm is None else min(minm, best)
    d = dp
print(f"TEST3: 35 blocks from d0=20: totally-failing blocks={bad}, min best-margin rho-(g+j)={minm}, final d={d}", flush=True)
