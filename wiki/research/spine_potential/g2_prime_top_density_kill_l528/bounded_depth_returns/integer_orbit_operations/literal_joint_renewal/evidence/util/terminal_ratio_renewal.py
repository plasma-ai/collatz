"""A paid joint conductor/endpoint repair after odd-content destruction."""

from __future__ import annotations

import itertools
import json
from fractions import Fraction as F
from math import gcd
from support import output_path

from reserve_replay import canonical, lit
from pc_coupled import v


def run():
    n = 109777992601182043
    t = 60
    hs, D = lit.complete_history(n)
    end = next(z['t'] for z in hs if z['x'] < n)
    fd = (70, 55, 74, 61, 7)
    sd = (57, 57, 66, 57, 1)
    f = canonical(n, 3, fd, hs[t])
    s = canonical(n, 3, sd, hs[t])
    R0 = F(f['price'] * s['price']) / (f['Q'] * s['Q'])
    left = lit.partial_rows(lit.original(n, 70), 55)
    right = lit.partial_rows(lit.original(n, 74), 61)
    levels = []
    for q in range(7, 1, -1):
        p1, p2 = left[q]['p'], right[q]['p']
        g = gcd(p1, p2)
        r, s0 = p1 // g, p2 // g
        gnext = gcd(left[q - 1]['p'], right[q - 1]['p'])
        lit.need(gcd(g, gnext) == 1, 'successive common odd contents are coprime')
        lit.need(
            (r - s0) % gnext == 0,
            'new common odd content divides the old reduced difference',
        )
        if r != s0:
            lit.need(gnext <= abs(r - s0), 'bounded reduced ratio limits new content')
        rr = canonical(n, 3, (70, 55, 74, 61, q - 1), hs[t])
        R = F(rr['price'] * s['price']) / (rr['Q'] * s['Q'])
        levels.append(
            dict(
                q=q,
                p=(p1, p2),
                common=g,
                reduced=(r, s0),
                next_common=gnext,
                next_local=rr['local'],
                next_Q=rr['Q'],
                same_endpoint_factor=R / R0,
            )
        )
    q = 6
    endpoints = range(n.bit_length(), end)
    cache = {
        i: [
            r[q]
            for off in range(1, i + 1)
            if q in (r := lit.partial_rows(lit.original(n, i), off))
        ]
        for i in endpoints
    }
    us = [u for u in range(t, end) if D[u] == 3 * v(hs[u]['x'] + 1, 2)]
    olds = {u: canonical(n, 3, sd, hs[u]) for u in us}
    best = {}
    best_new = {}
    seen = set()
    raw = 0
    for i, j in itertools.combinations(endpoints, 2):
        if hs[i]['s'] == hs[j]['s']:
            continue
        for x, y in itertools.product(cache[i], cache[j]):
            raw += 1
            rr = lit.pair(x, y, hs[t])
            if rr is None or rr['ray'] in seen:
                continue
            seen.add(rr['ray'])
            A, B = rr['ray']
            for u in us:
                z = hs[u]
                aa, bb = 2**u * A, 3 ** z['s'] * B - A * z['C']
                g = gcd(aa, bb)
                a, b = aa // g, bb // g
                Z = a * z['x'] + b
                old = olds[u]
                c, e = old['local']
                W = c * z['x'] + e
                if v(Z, 2) <= v(W, 2) or v(Z, 3) >= v(W, 3):
                    continue
                R = F(max(a, abs(b)) * old['price']) / (rr['Q'] * old['Q'])
                if u not in best or R < best[u]['R']:
                    best[u] = dict(
                        u=u,
                        R=R,
                        J=(R / R0) ** 2 * F(hs[t]['x'], z['x']),
                        source_tuple=(i, x['offset'], j, y['offset'], q),
                        local=(a, b),
                        Q=rr['Q'],
                        ray=rr['ray'],
                    )
                if rr['ray'] != f['ray'] and (
                    u not in best_new or R < best_new[u]['R']
                ):
                    best_new[u] = dict(
                        u=u,
                        R=R,
                        J=(R / R0) ** 2 * F(hs[t]['x'], z['x']),
                        source_tuple=(i, x['offset'], j, y['offset'], q),
                        local=(a, b),
                        Q=rr['Q'],
                        ray=rr['ray'],
                    )
    winner = min(best.values(), key=lambda r: r['J'])
    peak = F(0)
    trace = []
    for u in range(t, winner['u'] + 1):
        fr = canonical(n, 3, winner['source_tuple'], hs[u])
        old = canonical(n, 3, sd, hs[u])
        R = F(fr['price'] * old['price']) / (fr['Q'] * old['Q'])
        peak = max(peak, R)
        trace.append(dict(t=u, R=R, rows=[fr['local'], old['local']]))
    winner = dict(**winner, peak_factor=peak / R0, trace=trace)
    deadline = t + v(f['local'][0] * hs[t]['x'] + f['local'][1], 2)
    new_winner = min(best_new.values(), key=lambda r: r['J'])
    after = [r for r in best_new.values() if r['u'] >= deadline]
    after_winner = min(after, key=lambda r: r['J']) if after else None
    return dict(
        n=n,
        t=t,
        original_pair=(fd, sd),
        R0=R0,
        levels=levels,
        q6_raw=raw,
        q6_distinct=len(seen),
        q6_by_cut=list(best.values()),
        winner=winner,
        deadline=deadline,
        new_winner=new_winner,
        after_deadline=after_winner,
    )


if __name__ == '__main__':
    z = run()
    output_path('terminal_ratio_renewal.json').write_text(
        json.dumps(z, default=str, indent=2) + '\n'
    )
    print(
        json.dumps(
            {
                k: z[k]
                for k in (
                    'n',
                    't',
                    'levels',
                    'q6_raw',
                    'q6_distinct',
                    'winner',
                    'deadline',
                    'new_winner',
                    'after_deadline',
                )
            },
            default=str,
        ),
        flush=True,
    )
