"""Keep the actual post-merger future and test a minor-branch supplier.

Every source count is at a fixed clock. Future occupation counts visits as
required by the exact energy identity; no all-time assertion is made.
"""

from __future__ import annotations

import json
import math
from collections import Counter
from functools import lru_cache


def step(n, q, c):
    return n // 2 if n % 2 == 0 else (q * n + c) // 2


def run(q, c, k, K=8):
    A = 1 << k
    N = 2 * A - 1
    t = K * k
    f = Counter(dict.fromkeys(range(1, N + 1), 1))
    emitted = []
    diagonal = sum((v for a, v in f.items() if A <= a < 2 * A))
    energy = diagonal
    for s in range(t):
        nf = Counter()
        for v, m in f.items():
            z = step(v, q, c)
            nf[z] += m
            if v % 2 and f[q * v + c]:
                emitted.append((s, z, m, f[q * v + c]))
        f = nf
        diagonal += sum((m for a, m in f.items() if A <= a < 2 * A))
        energy += sum((m * m for a, m in f.items() if A <= a < 2 * A))

    @lru_cache(None)
    def occupation(v, h):
        return int(A <= v < 2 * A) + (occupation(step(v, q, c), h - 1) if h else 0)

    bins = Counter()
    J = 0
    B = 0
    witness = None
    weighted = 0
    unmasked = 0
    weighted_by_clock = Counter()
    for s, z, u, v in emitted:
        mass = 2 * u * v
        unmasked += mass
        occ = occupation(z, t - s - 1)
        if not occ:
            continue
        J += mass
        weighted += mass * occ
        if min(u, v) > B:
            B = min(u, v)
            y = z
            path = []
            for j in range(t - s):
                path.append(y)
                if A <= y < 2 * A:
                    break
                y = step(y, q, c)
            witness = dict(
                s=s,
                z=z,
                arms=[u, v],
                first_hub=y,
                delay=len(path) - 1,
                minor=B,
                future=path,
            )
        group = (
            'below_quarter'
            if z**4 < A
            else 'below_half'
            if z * z < A
            else 'below_three_quarters'
            if z**4 < A**3
            else 'below_A'
            if z < A
            else 'at_least_A'
        )
        bins[group] += mass * occ
        weighted_by_clock['early' if s < k else 'late'] += mass * occ
    if not energy == diagonal + weighted:
        raise ValueError('energy == diagonal + weighted')
    if not weighted <= t * J:
        raise ValueError('weighted <= t * J')
    if not energy <= N * (t + 1) * (1 + B * t):
        raise ValueError('energy <= N * (t + 1) * (1 + B * t)')
    result = dict(
        q=q,
        c=c,
        A=A,
        K=K,
        t=t,
        energy=energy,
        diagonal=diagonal,
        weighted_emission=weighted,
        active_emission_mass=J,
        unmasked_emission_mass=unmasked,
        minor_max=B,
        minor_over_quarter=B / A**0.25,
        minor_exponent=math.log2(max(B, 1)) / k,
        witness=witness,
        bins=dict(bins),
        clock=dict(weighted_by_clock),
        cache_states=occupation.cache_info().currsize,
    )
    occupation.cache_clear()
    return result


def run_checks():
    results = []
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for k in (10, 12, 13, 15) if q == 3 else (10, 12, 13):
            row = run(q, c, k)
            results.append(row)
            print(json.dumps(row), flush=True)
