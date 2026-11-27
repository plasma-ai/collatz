"""Test the next paid replacement after the retained 60 -> 70 handoff.

Reconstruct the complete finite literal domain once; never substitute a
floating ranking or an arbitrary all-row witness for literal provenance.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction as F
from math import gcd

from renewal_support import canonical, lit
from pc_coupled import v

N = 109777992601182043
F_DESC = (70, 55, 74, 61, 7)
O_DESC = (57, 57, 66, 57, 1)
G_DESC = (76, 53, 82, 62, 3)


def local(ray, z):
    A, B = ray
    aa, bb = 2 ** z['t'] * A, 3 ** z['s'] * B - A * z['C']
    g = gcd(aa, bb)
    return aa // g, bb // g


def run():
    hs, D = lit.complete_history(N)
    end = next(z['t'] for z in hs if z['x'] < N)
    lit.need(end == 92, 'actual original floor')
    t = 70
    descriptors = (F_DESC, O_DESC, G_DESC)
    old = [canonical(N, 3, d, hs[t]) for d in descriptors]
    fixed = old[2]
    old_rays = {r['ray'] for r in old}
    R0 = F(old[1]['price'] * old[2]['price']) / (old[1]['Q'] * old[2]['Q'])
    us = [u for u in range(t + 1, end) if D[u] == 3 * v(hs[u]['x'] + 1, 2)]
    lit.need(all(D[u] == 3 * v(hs[u]['x'] + 1, 2) for u in [t] + us), 'full pd cuts')
    cache = {
        i: [
            r
            for off in range(1, i + 1)
            if (r := lit.partial_rows(lit.original(N, i), off))
        ]
        for i in range(N.bit_length(), end)
    }
    best = {u: [] for u in us}
    best_new = {u: [] for u in us}
    best_live = {u: [] for u in us}
    seen = set()
    count = zero = 0
    for i, j in itertools.combinations(cache, 2):
        if hs[i]['s'] == hs[j]['s']:
            continue
        for ii, jj in itertools.product(cache[i], cache[j]):
            for q in (ii.keys() & jj.keys()) - {0}:
                count += 1
                x, y = ii[q], jj[q]
                rr = lit.pair(x, y, hs[j])
                if rr is None:
                    zero += 1
                    continue
                ray = rr['ray']
                if ray in seen:
                    continue
                seen.add(ray)
                A, B = ray
                E = A * N + B
                nu = v(E, 2)
                deadline = nu - v(A, 2)
                Q = rr['Q']
                for u in us:
                    a, b = local(ray, hs[u])
                    cost = F(max(a, abs(b)), 1) / Q
                    rec = dict(
                        source_tuple=(i, x['offset'], j, y['offset'], q),
                        ray=ray,
                        local=(a, b),
                        Q=Q,
                        cost=cost,
                        deadline=deadline,
                    )
                    pools = [best[u]]
                    if ray not in old_rays:
                        pools.append(best_new[u])
                        if deadline > max(u, 85):
                            pools.append(best_live[u])
                    for pool in pools:
                        if len(pool) < 2 or cost < pool[-1]['cost']:
                            pool.append(rec)
                            pool.sort(key=lambda r: (r['cost'], r['ray']))
                            del pool[2:]
        if j == end - 1:
            print(json.dumps(dict(left=i, raw=count, distinct=len(seen))), flush=True)

    def replay(u, descs):
        start = [canonical(N, 3, d, hs[t]) for d in descs]
        lit.need(start[0]['ray'] != start[1]['ray'], 'independent originals')
        trace = []
        peak = F(0)
        for w in range(t, u + 1):
            rows = [canonical(N, 3, d, hs[w]) for d in descs]
            R = F(rows[0]['price'] * rows[1]['price']) / (rows[0]['Q'] * rows[1]['Q'])
            peak = max(peak, R)
            trace.append(dict(t=w, rows=[r['local'] for r in rows], R=R))
        return dict(
            t=t,
            u=u,
            descriptors=descs,
            start=start,
            trace=trace,
            J=(R / R0) ** 2 * F(hs[t]['x'], hs[u]['x']),
            acquisition=trace[0]['R'] / R0,
            peak=peak / R0,
        )

    out = []
    for u in us:
        entry = dict(u=u, best=best[u], new=best_new[u], live=best_live[u], tests=[])
        if best_new[u]:
            entry['tests'].append(replay(u, [G_DESC, best_new[u][0]['source_tuple']]))
        if len(best_new[u]) >= 2:
            entry['tests'].append(replay(u, [r['source_tuple'] for r in best_new[u]]))
        entry['best_pair'] = replay(u, [r['source_tuple'] for r in best[u]])
        out.append(entry)
    lit.need(
        count == 11980555 and len(seen) == 912094, 'complete retained native domain'
    )
    return dict(
        n=N, t=t, end=end, R0=R0, raw=count, zero=zero, distinct=len(seen), cuts=out
    )
