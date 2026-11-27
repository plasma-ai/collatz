"""Exact finite-horizon counts and first-merge checks for the H6 attack.

No cycle catalogue is assumed complete. Every source has a visited set;
first hits alone count. The full-future column is asserted only if every
source completes a repeated vertex. All other columns are finite horizon.
"""

from __future__ import annotations

import json
import math
from collections import Counter


def step(n, q, c):
    return n // 2 if n % 2 == 0 else (q * n + c) // 2


def census(q, c, k, full=False):
    A = 1 << k
    horizons = [k, 2 * k, 3 * k, 4 * k, 6 * k, 8 * k, 12 * k, 32 * k]
    cap = 5000 if full else horizons[-1]
    es = [[0] * A for _ in horizons]
    ec = [0] * A
    unresolved = 0
    longest = 0
    crossing = []
    for n in range(1, 2 * A):
        v = n
        seen = set()
        crossed = False
        for j in range(cap + 1):
            if v in seen:
                break
            seen.add(v)
            if n < A // 64 and v >= A and (not crossed):
                crossing.append((n, j, v))
                crossed = True
            if A <= v < 2 * A and n <= v:
                ec[v - A] += 1
                for arr, t in zip(es, horizons):
                    if j <= t:
                        arr[v - A] += 1
            if j == cap:
                unresolved += 1
                break
            v = step(v, q, c)
        longest = max(longest, j)
    rows = []
    for t, arr in zip(horizons, es):
        s1 = sum(arr)
        s2 = sum(v * v for v in arr)
        mx = max(arr)
        rows.append(
            dict(
                t=t,
                K=t / k,
                maximum=mx,
                hub=A + arr.index(mx),
                sum1=s1,
                sum2=s2,
                variance_ratio=A * s2 / s1**2,
                max_exponent=math.log2(mx) / k,
                second_moment_exponent=math.log2(s2) / k,
                over_floor_square=s2 / A ** (21 / 16),
            )
        )
    return dict(
        q=q,
        c=c,
        A=A,
        cap=cap,
        unresolved=unresolved,
        longest=longest,
        full_future=full and unresolved == 0,
        complete_max=max(ec) if full and unresolved == 0 else None,
        crossing_count=len(crossing),
        crossings=sorted(crossing, key=lambda row: row[1])[-5:],
        rows=rows,
    )


def merge_identity(q, c, k=6, t=24):
    A = 1 << k
    paths = {}
    inverse = {}
    for n in range(1, 2 * A):
        p = []
        seen = set()
        v = n
        for _ in range(t + 1):
            if v in seen:
                break
            seen.add(v)
            p.append(v)
            v = step(v, q, c)
        paths[n] = p
        inverse[n] = {v: i for i, v in enumerate(p)}
    direct = Counter()
    for n, p in paths.items():
        for a in p:
            if A <= a < 2 * A and n <= a:
                direct[a] += 1
    offdiag = sum(v * (v - 1) for v in direct.values())
    branch = ancestry = cyclic = 0
    witness = None
    for n, pn in paths.items():
        for m in range(n + 1, 2 * A):
            pm = paths[m]
            common = set(pn) & set(pm)
            if not common:
                continue
            j = next((i for i, v in enumerate(pn) if v in inverse[m]))
            z = pn[j]
            h = inverse[m][z]
            other_first = next(v for v in pm if v in inverse[n])
            hubs = {v for v in common if A <= v < 2 * A and m <= v}
            if other_first != z:
                cyclic += 2 * len(hubs)
                continue
            suffix = set(pn[j:]) & set(pm[h:])
            expected = {v for v in suffix if A <= v < 2 * A and m <= v}
            if not hubs == expected:
                raise ValueError('hubs == expected')
            if j and h:
                branch += 2 * len(hubs)
                if len(hubs) >= 2 and witness is None:
                    witness = dict(
                        n=n, m=m, z=z, times=[j, h], shared_hubs=sorted(hubs)
                    )
            else:
                ancestry += 2 * len(hubs)
    if not offdiag == branch + ancestry + cyclic:
        raise ValueError('offdiag == branch + ancestry + cyclic')
    return dict(
        q=q,
        c=c,
        A=A,
        t=t,
        offdiag=offdiag,
        branch=branch,
        ancestry=ancestry,
        cyclic=cyclic,
        witness=witness,
    )


def run_checks():
    result = {'censuses': [], 'merge_identity': []}
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for k in [8, 10, 12, 13, 15] if q == 3 else [8, 10, 12, 13]:
            row = census(q, c, k, full=q == 3)
            result['censuses'].append(row)
            print(json.dumps(row), flush=True)
        row = merge_identity(q, c)
        result['merge_identity'].append(row)
        print(json.dumps(row), flush=True)
