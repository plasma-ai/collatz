"""Synchronous finite-time energy and the exact ternary cross-branch term.

f_s(a) counts distinct original starts at ONE specified time. Summing times
counts visits, used only as an explicitly labelled upper bound for first hits.
"""

from __future__ import annotations

import json
import math
from collections import Counter


def step(n, q, c):
    return n // 2 if n % 2 == 0 else (q * n + c) // 2


def run(q, c, k):
    A = 1 << k
    f = Counter(dict.fromkeys(range(1, 2 * A), 1))
    accum = sum((v * v for a, v in f.items() if A <= a < 2 * A))
    rows = []
    equal = None
    scalar_total = Counter()
    for s in range(1, 8 * k + 1):
        nf = Counter()
        even = odd = cross = 0
        for n, v in f.items():
            a = step(n, q, c)
            nf[a] += v
            if A <= a < 2 * A:
                if n % 2:
                    odd += v * v
                    companion = f[q * n + c]
                    cross += 2 * v * companion
                    if companion == v and v > 0 and (equal is None):
                        equal = dict(time=s - 1, odd=n, even=q * n + c, hub=a, mass=v)
                else:
                    even += v * v
        energy = sum((v * v for a, v in nf.items() if A <= a < 2 * A))
        if not energy == even + odd + cross:
            raise ValueError('energy == even + odd + cross')
        if not sum(nf.values()) == 2 * A - 1:
            raise ValueError('sum(nf.values()) == 2 * A - 1')
        accum += energy
        scalar_total.update(even=even, odd=odd, cross=cross)
        f = nf
        if s in [2 * k, 3 * k, 4 * k, 6 * k, 8 * k]:
            rows.append(
                dict(
                    t=s,
                    K=s / k,
                    synchronous_energy_sum=accum,
                    exponent=math.log2(accum) / k,
                    distinct_hit_square_upper=(s + 1) * accum,
                    cross_total=scalar_total['cross'],
                    direct_total=scalar_total['even'] + scalar_total['odd'],
                )
            )
    return dict(q=q, c=c, A=A, equal_mass_witness=equal, rows=rows)


def run_checks():
    result = []
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for k in (10, 12, 13, 15) if q == 3 else (10, 12, 13):
            row = run(q, c, k)
            result.append(row)
            print(json.dumps(row), flush=True)
