"""Integer-certified inverse queries; floats determine traversal order only.

For a first crossing below x at reverse depth k, all preceding points are
>=x. Each inverse edge is >= (2^b/3)*m*(1-1/(2x)). Bernoulli gives
  p >= 2^B*m*(2*x-k)/(2*x*3^k).
The exact modular table supplies a lower bound B. Beyond table depth s,
B>=H_s+(k-s); its lower bound decreases with k, so test only k=r.
The universal all-one bound (2/3)^r*(m+1)-1 handles small thresholds too.
"""
from __future__ import annotations

import heapq
from math import log2

S0 = 8
MOD = [3**(k+1) for k in range(S0+1)]


def tables():
    h = [[0, 0, 0]]
    for s in range(1, S0+1):
        row = [None]*MOD[s]
        for r in range(MOD[s]):
            if r % 3 == 0:
                continue
            b = 1 if r % 3 == 2 else 2
            best = None
            while best is None or b+s-1 < best:
                rp = ((pow(2, b, MOD[s])*r-1) % MOD[s])//3
                tail = h[s-1][rp]
                if tail is not None:
                    cost = b+tail
                    best = cost if best is None else min(best, cost)
                b += 2
            row[r] = best
        h.append(row)
    return h


H = tables()
L3 = log2(3)


def query(y, D, x, cap=200000, use_tables=True):
    if min(y, x) < 1 or y % 2 != 1 or x % 2 != 1 or D < 0:
        raise ValueError('positive odd points and nonnegative depth required')
    if y < x:
        return ('hit', y, 0, 0)
    p3 = [3**k for k in range(D+1)]
    p2 = [1 << k for k in range(D+1)]
    rhs = [2*x*x*v for v in p3]

    def allone(m, r):
        return (m+1)*p2[r] >= (x+1)*p3[r]

    def excluded(m, r):
        if r == 0 or m % 3 == 0 or allone(m, r):
            return True
        if not use_tables or r >= 2*x:
            return False
        s = min(r, S0)
        for k in range(1, s+1):
            b = H[k][m % MOD[k]]
            if b is not None and ((m*(2*x-k)) << b) < rhs[k]:
                return False
        if r > s:
            b = H[s][m % MOD[s]]
            if b is not None and ((m*(2*x-r)) << (b+r-s)) < rhs[r]:
                return False
        return True

    def priority(m, r):
        s = min(r, S0)
        b = H[s][m % MOD[s]]
        return log2(m) + (b+r-s-r*L3 if b is not None else 0)

    heap = [(priority(y, D), y, D)]
    seen = set()
    nodes = 0
    while heap:
        _, m, r = heapq.heappop(heap)
        if (m, r) in seen:
            continue
        seen.add((m, r))
        nodes += 1
        if nodes > cap:
            return ('undecided', nodes)
        if excluded(m, r):
            continue
        b = 1 if m % 3 == 2 else 2
        while True:
            p = ((m << b)-1)//3
            if p < x:
                return ('hit', p, D-r+1, nodes)
            if allone(p, r-1):
                break
            heapq.heappush(heap, (priority(p, r-1), p, r-1))
            b += 2
    return ('none', nodes)
