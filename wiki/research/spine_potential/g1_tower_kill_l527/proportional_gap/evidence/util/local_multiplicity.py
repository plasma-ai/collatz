"""Exact first tests of the local mixed-grid multiplicity bound.

All computations are modulo a stated p-power. A capped valuation is never
treated as an exact value in an inequality that could depend on its tail.
The all-order proof is L3679; these are finite refutation tests.
"""

from __future__ import annotations

import math
import random
import time

from .exact import require


def vp(x, p, cap=100000):
    if x == 0:
        return cap
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def order(q, p):
    for k in range(1, p):
        if pow(q, k, p) == 1:
            return k
    raise AssertionError('unit order')


def check(h, m, p, q, zs, prec=40):
    mod = p**prec
    L = order(q, p)
    t = vp(pow(q, L, mod) - 1, p, prec)
    if t == prec:
        return None
    eps = -1 if L % 2 == 0 else 1
    ss = [vp((pow(z, L, mod) - eps) % mod, p, prec) for z in zs]
    H = [1]
    for z in zs:
        zi = pow(z, -1, mod)
        for k in range(m + 1, m + h + 1):
            root = pow(q, k, mod) * zi % mod
            new = [0] * (len(H) + 1)
            for i, c in enumerate(H):
                new[i] = (new[i] - root * c) % mod
                new[i + 1] = (new[i + 1] + c) % mod
            H = new
    vals = [
        sum((c * pow(q, (i + j) * (i + j + 1) // 2, mod) for i, c in enumerate(H)))
        % mod
        for j in range(2 * h + 2)
    ]
    v = min(vp(x, p, prec) for x in vals)
    B = 2 * ((h + L - 1) // L) * sum(min(t, 2 * s) for s in ss) + 2 * vp(
        math.factorial(2 * h), p
    )
    if 2 * h < L:
        require(v == 0, (h, m, p, q, zs, L, t, ss, v))
    else:
        require(2 * v <= B, (h, m, p, q, zs, L, t, ss, v, B))
    require(v < prec, 'raise precision before asserting an upper bound')
    require(
        v == min(vp(x, p, prec) for x in vals[:3]), 'Retained exact obligation failed'
    )
    return dict(L=L, t=t, v=v, B2=B)


def run():
    start = time.monotonic()
    rng = random.Random(109513)
    count = 0
    positive = 0
    sharp = 0
    max_t = 0
    max_v = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        units = [z for z in range(1, p**2) if z % p]
        qs = [1 + p, 1 + p**2, 1 + p**3, p - 1, p**2 - 1, p**3 - 1]
        qs += [rng.choice(units) for _ in range(12)]
        for h in range(1, 9):
            for q in qs:
                for z0, z1 in [
                    (1, 1),
                    (1 + p, 1 - p),
                    (1 + p**2, 1 + p**3),
                    (q, q * q),
                    (2, 2 + p),
                    (rng.choice(units), rng.choice(units)),
                ]:
                    if z0 % p == 0 or z1 % p == 0:
                        continue
                    row = check(h, rng.randrange(0, 5), p, q, (z0, z1))
                    if row is None:
                        continue
                    count += 1
                    positive += row['v'] > 0
                    sharp += 2 * row['v'] == row['B2']
                    max_t = max(max_t, row['t'])
                    max_v = max(max_v, row['v'])
    return dict(
        cases=count,
        positive_ideal_orders=positive,
        sharp=sharp,
        max_q_order=max_t,
        max_ideal_order=max_v,
        seconds=time.monotonic() - start,
        passed=True,
    )
