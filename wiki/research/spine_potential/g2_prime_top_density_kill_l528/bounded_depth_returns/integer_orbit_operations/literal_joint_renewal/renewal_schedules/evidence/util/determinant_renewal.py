"""Exact determinant-aware repair on a declared moving literal endpoint set.

All admissible positive conductors are included for the eight actual endpoint
and donor vertices from the paid handoff.  This is not the full literal bank.
Every winning row is replayed with both W weights and both complete contents.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as F

from renewal_support import canonical, lit
from pc_coupled import tuple_exact


def compact(z):
    return {
        k: z[k]
        for k in ('tuple', 'H', 'core', 'g', 'determinant', 'B', 'M', 'beta', 'alpha')
    }


def run():
    n = 109777992601182043
    hs, D = lit.complete_history(n)
    ds = dict(
        F=(70, 55, 74, 61, 7),
        O=(57, 57, 66, 57, 1),
        G=(76, 53, 82, 62, 3),
        H=(89, 48, 91, 53, 1),
    )
    vertices = sorted(
        {(d[0], d[1]) for d in ds.values()} | {(d[2], d[3]) for d in ds.values()}
    )
    clear = {v: lit.partial_rows(lit.original(n, v[0]), v[1]) for v in vertices}
    rays = {}
    occurrences = 0
    for vi, vj in itertools.combinations(vertices, 2):
        for q in (clear[vi].keys() & clear[vj].keys()) - {0}:
            occurrences += 1
            r = lit.pair(clear[vi][q], clear[vj][q], hs[60])
            if r is not None:
                rays.setdefault(r['ray'], (vi[0], vi[1], vj[0], vj[1], q))
    reports = []
    for t in (60, 70, 79, 90, 91):
        X = hs[t]['x']
        lit.need(D[t] == 3 * lit.order(X + 1, 2), 'full-pd cut')
        rows = []
        for ray, desc in rays.items():
            A, B = ray
            a, b = 2**t * A, 3 ** hs[t]['s'] * B - A * hs[t]['C']
            g = math.gcd(a, b)
            a, b = a // g, b // g
            P = max(a, abs(b))
            if P * P <= X:
                rows.append(((a, b), desc))
        best = None
        counts = dict(pairs=0, core_below_height=0, d09=0, d05=0)
        for (r, dr), (q, dq) in itertools.combinations(rows, 2):
            z = tuple_exact(X, r, q)
            counts['pairs'] += 1
            counts['core_below_height'] += z['core'] < z['H']
            counts['d09'] += z['core'] ** 10 <= z['H'] ** 9
            counts['d05'] += z['core'] ** 2 <= z['H']
            score = F(z['core'] ** 10, z['H'] ** 9)
            if best is None or score < best['score']:
                rr = [canonical(n, 3, d, hs[t]) for d in (dr, dq)]
                best = dict(
                    score=score,
                    rows=rr,
                    data=compact(z),
                    R=F(rr[0]['price'] * rr[1]['price']) / (rr[0]['Q'] * rr[1]['Q']),
                )
        named = {}
        for letters in ('FO', 'GO', 'GH'):
            rr = [canonical(n, 3, ds[k], hs[t]) for k in letters]
            z = tuple_exact(X, *[r['local'] for r in rr])
            named[letters] = dict(
                data=compact(z), rows=rr, exact_d09=z['core'] ** 10 <= z['H'] ** 9
            )
        reports.append(
            dict(
                t=t, X=X, eligible_rows=len(rows), counts=counts, best=best, named=named
            )
        )
        print(
            json.dumps(
                dict(
                    t=t,
                    rows=len(rows),
                    counts=counts,
                    best=None
                    if best is None
                    else dict(
                        rows=[z['local'] for z in best['rows']],
                        descriptors=[z['tuple'] for z in best['rows']],
                        score=float(best['score']),
                        exponent=math.log(best['data']['core'])
                        / math.log(best['data']['H']),
                        M=best['data']['M'],
                        H=best['data']['H'],
                        core=best['data']['core'],
                    ),
                    named={
                        k: dict(
                            exponent=math.log(z['data']['core'])
                            / math.log(z['data']['H']),
                            exact_d09=z['exact_d09'],
                        )
                        for k, z in named.items()
                    },
                )
            ),
            flush=True,
        )
    return dict(
        n=n,
        vertices=vertices,
        occurrences=occurrences,
        distinct=len(rays),
        reports=reports,
    )
