#!/usr/bin/env python3
"""Attack on clause (i), recurrence sparsity, by a route structurally different
from the author's S3 (which loops b per fixed type and tests for a power of 2).

Here: enumerate (a, b, mu, mu') directly, compute c = 2^a mu - 3^b mu' (any
sign, any value), and group solutions by the key (mu, mu', c).  This covers
every c in range (not only 2^g - 1), both lanes (c < 0 is the twin lane), and
stresses the 3^{v3(mu)+1} factor with mu divisible by high powers of 3.
Then check, on every pair of distinct solutions of one key:
  a1 != a2, b1 != b2, (a2-a1)(b2-b1) > 0, |a2-a1| 3^{v3(mu)+1} >= 2 3^{min b}
and record how often the bound is tight (equality) and whether the mutated
bound one power of 3 stronger fails somewhere (so the +1 is needed).
Also verify the LTE facts independently: v3(2^t - 1) for t <= 3000 against the
formula, and ord(2 mod 3^k) = 2 3^{k-1} for k <= 9 by direct order computation.
"""
import sys
from collections import defaultdict


def v3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


# LTE facts
lte_bad = [t for t in range(1, 3001)
           if v3(2 ** t - 1) != (0 if t & 1 else 1 + v3(t // 2))]
ord_bad = []
for k in range(1, 10):
    mod = 3 ** k
    p, t = 2 % mod, 1
    while p != 1:
        p = (p * 2) % mod
        t += 1
    if t != 2 * 3 ** (k - 1):
        ord_bad.append((k, t))
print("LTE violations:", lte_bad[:5], " order violations:", ord_bad)

A_MAX, B_MAX = 70, 44
MUS = list(range(1, 100, 2)) + [3 ** k for k in range(1, 6)] + [3 ** k * 5 for k in range(1, 5)]
MUS = sorted(set(MUS))
sols = defaultdict(list)
for mu in MUS:
    for mup in MUS:
        for a in range(1, A_MAX + 1):
            lhs = 2 ** a * mu
            for b in range(1, B_MAX + 1):
                c = lhs - 3 ** b * mup
                if c == 0:
                    continue  # c must be a nonzero integer (positive or negated)
                if abs(c) > 2 ** 40:
                    continue  # keep the table finite; large |c| is not the claim's regime
                sols[(mu, mup, c)].append((a, b))

pairs = 0
bad = []
tight = 0
mut_fires = 0
multi = 0
for key, lst in sols.items():
    if len(lst) < 2:
        continue
    multi += 1
    mu, mup, c = key
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            (a1, b1), (a2, b2) = lst[i], lst[j]
            pairs += 1
            if a1 == a2 or b1 == b2 or (a2 - a1) * (b2 - b1) <= 0:
                bad.append((key, lst[i], lst[j], "coordinate claims"))
            da, bmin = abs(a2 - a1), min(b1, b2)
            L = da * 3 ** (v3(mu) + 1)
            R = 2 * 3 ** bmin
            if L < R:
                bad.append((key, lst[i], lst[j], "bound fails"))
            if L == R:
                tight += 1
            if da * 3 ** v3(mu) < R:
                mut_fires += 1
print("keys with >= 2 solutions:", multi, " pairs:", pairs,
      " tight pairs:", tight, " mutated-bound failures:", mut_fires)
print("plus-lane multi keys:", sum(1 for k, l in sols.items() if len(l) >= 2 and k[2] > 0),
      " twin-lane multi keys:", sum(1 for k, l in sols.items() if len(l) >= 2 and k[2] < 0))
print("violations:", len(bad))
for x in bad[:10]:
    print(x)
# Show a few tight examples, in particular with v3(mu) >= 1, to exhibit that
# the 3^{v3(mu)+1} factor is exactly what is needed.
shown = 0
for key, lst in sols.items():
    if len(lst) < 2:
        continue
    mu, mup, c = key
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            (a1, b1), (a2, b2) = lst[i], lst[j]
            da, bmin = abs(a2 - a1), min(b1, b2)
            if da * 3 ** (v3(mu) + 1) == 2 * 3 ** bmin and v3(mu) >= 1 and shown < 6:
                print("tight with v3(mu)>=1:", key, lst[i], lst[j])
                shown += 1
sys.exit(1 if bad or lte_bad or ord_bad else 0)
