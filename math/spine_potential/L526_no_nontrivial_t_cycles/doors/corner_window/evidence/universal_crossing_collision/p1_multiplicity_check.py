#!/usr/bin/env python3
"""CONVERGE 133.1 new work -- pricing the completion-side bound (P1).

MCLD needs an upper bound  #{V : S(V) = t mod L} <= C * binom(a,k)/L.  Theorem A
gives only non-emptiness.  This measures the constant C directly on toy cells, by
exhaustive enumeration from the definition of C(a,k), and separately measures the
periodicity floor  a/ord_L(2)  that forbids exact uniformity.

Printed per cell: the number of classes hit, mean and max multiplicity, the ratio
max/mean (= the empirical C), and ord_L(2).
"""

import itertools
from math import comb, gcd


def S_of_positions(qs):
    k = len(qs)
    return sum(3 ** (k - j) * 2 ** qs[j - 1] for j in range(1, k + 1))


def ord_mod(base, m):
    if gcd(base, m) != 1:
        return None
    o, cur = 1, base % m
    while cur != 1:
        cur = cur * base % m
        o += 1
    return o


def row(a, k, L):
    counts = {}
    for qs in itertools.combinations(range(a), k):
        r = S_of_positions(qs) % L
        counts[r] = counts.get(r, 0) + 1
    total = comb(a, k)
    hit = len(counts)
    expected_support = L if L % 3 else 2 * L // 3     # units mod 3 when 3 | L
    mean_on_support = total / expected_support
    mx = max(counts.values())
    mn = min(counts.values())
    print(f"  (a,k,L)=({a:2d},{k:2d},{L:3d})  words={total:7d}  classes_hit={hit:3d}"
          f"/{expected_support:3d}  mean={mean_on_support:9.2f}  min={mn:7d}  max={mx:7d}"
          f"  C=max/mean={mx / mean_on_support:5.3f}  ord_L(2)={ord_mod(2, L)}", flush=True)
    return mx / mean_on_support


if __name__ == "__main__":
    print("-- 3-free moduli (b = 0)", flush=True)
    worst = 0.0
    for (a, k, L) in [(18, 9, 5), (18, 9, 7), (18, 9, 11), (18, 9, 13), (18, 9, 35),
                      (20, 10, 31), (20, 10, 41), (20, 10, 73), (22, 11, 89),
                      (22, 11, 127)]:
        worst = max(worst, row(a, k, L))
    print("-- moduli with a 3-part (b > 0; support is the units mod 3)", flush=True)
    for (a, k, L) in [(18, 9, 9), (18, 9, 15), (18, 7, 21), (20, 10, 45), (20, 11, 63),
                      (18, 9, 27)]:
        worst = max(worst, row(a, k, L))
    print(f"\nWORST empirical C over all cells: {worst:.3f}", flush=True)
    print("Periodicity floor: translating one one-position by ord_L(2) preserves the",
          "class, so multiplicities are >= about a/ord_L(2); exact uniformity is",
          "impossible whenever ord_L(2) < a.", flush=True)
