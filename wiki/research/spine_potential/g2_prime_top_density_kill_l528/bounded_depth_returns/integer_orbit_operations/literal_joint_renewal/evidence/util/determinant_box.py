"""Complete pair test inside a declared small-price literal bank.

The endpoint universe is the same retained full-pd pre-floor bank. Every donor
and positive conductor is read; only rows of local price <= BOX are retained.
Every pair whose two prices are also below the state has an exact primitive Evertse tuple.
The displayed logarithmic score is a floating diagnostic, not a certificate;
the predicate core < 2*H and all row costs are evaluated exactly.
This tests determinant-aware acquisition. No claim is made outside this box or
about the infinite bank. All endpoints, including future ones, are reanchored.
"""

from __future__ import annotations

import itertools
import json
from math import gcd, log

from support import lit, output_path
from pc_coupled import original_pair


def run(n, common, box=64, native=3, cycle_horizon=28):
    if native == 3:
        hs, depth = lit.complete_history(n)
        end = next(z['t'] for z in hs if z['x'] < n)
        anchors = [
            t
            for t in range(n.bit_length(), end)
            if depth[t] == 3 * lit.order(hs[t]['x'] + 1, 2)
        ]
    else:
        hs = lit.history(n, cycle_horizon + 7, native)
        lit.need(
            n == 13 and all(hs[t]['x'] == hs[t + 7]['x'] for t in range(cycle_horizon)),
            'the actual native-five control cycle is paid',
        )
        end = cycle_horizon
        anchors = [
            t
            for t in range(n.bit_length(), end)
            if max(
                3 * lit.order((native - 2) * hs[t + h]['x'] + 1, 2) - 2 * h
                for h in range(7)
            )
            == 3 * lit.order((native - 2) * hs[t]['x'] + 1, 2)
        ]
    lit.need(all(t in anchors for t in common), 'declared full-pd common cuts')
    vertices = {}
    for t in anchors:
        v = []
        for off in range(1, t + 1):
            levels = lit.partial_rows(lit.original(n, t, native), off, native)
            v.append({q: r for q, r in levels.items() if q > 0})
        vertices[t] = [d for d in v if d]
    keep = {t: {} for t in common}
    seen = set()
    row_count = zeros = 0
    for left, right in itertools.combinations(anchors, 2):
        if hs[left]['s'] == hs[right]['s']:
            continue
        for v, w in itertools.product(vertices[left], vertices[right]):
            for q in v.keys() & w.keys():
                row_count += 1
                r = lit.pair(v[q], w[q], hs[right])
                if r is None:
                    zeros += 1
                    continue
                ray = r['ray']
                if ray in seen:
                    continue
                seen.add(ray)
                A, B = ray
                for T in common:
                    z = hs[T]
                    a, b = 2**T * A, native ** z['s'] * B - A * z['C']
                    g = gcd(a, b)
                    a //= g
                    b //= g
                    if max(a, abs(b)) <= box:
                        keep[T][(a, b)] = dict(
                            cuts=[left, right],
                            offsets=[v[q]['offset'], w[q]['offset']],
                            q=q,
                            ray=ray,
                            Q=r['Q'],
                            g=g,
                            original_content=r['G'],
                            W=[
                                2 ** u['N'] * 2 ** u['k'] * u['p'] for u in (v[q], w[q])
                            ],
                        )
    reports = []
    for T in common:
        z = hs[T]
        states = (T, z['x'], z['s'], z['C'])
        best_e = best_M = best_R = None
        pairs = 0
        hits = 0
        for r, q in itertools.combinations(sorted(keep[T]), 2):
            if max(*r, abs(r[1]), *q, abs(q[1])) >= z['x']:
                continue
            data = original_pair(n, states, r, q, native)
            pairs += 1
            e = log(data['core'] / 2) / log(data['H'])
            rec = dict(rows=[r, q], provenance=[keep[T][r], keep[T][q]], e=e, **data)
            hits += data['core'] < 2 * data['H']
            if best_e is None or e < best_e['e']:
                best_e = rec
            if best_M is None or data['M'] < best_M['M']:
                best_M = rec
            if best_R is None or data['R'] < best_R['R']:
                best_R = rec
        reports.append(
            dict(
                t=T,
                X=z['x'],
                rows=len(keep[T]),
                pairs=pairs,
                e_below_one=hits,
                retained=[dict(local=k, **v) for k, v in sorted(keep[T].items())],
                best_e=best_e,
                best_M=best_M,
                best_R=best_R,
            )
        )
    return dict(
        n=n,
        p=native,
        box=box,
        anchors=anchors,
        endpoint_ceiling=end - 1,
        literal_rows=row_count,
        distinct=len(seen),
        zero_rows=zeros,
        reports=reports,
    )


if __name__ == '__main__':
    specs = [
        (4194303, [22, 40, 45, 48], 3),
        (129999294555010143092735, [77, 83, 96], 3),
        (13, [7, 14, 21], 5),
    ]
    out = []
    for n, cuts, p in specs:
        z = run(n, cuts, native=p)
        out.append(z)
        small = dict(
            n=n,
            p=p,
            box=z['box'],
            literal_rows=z['literal_rows'],
            distinct=z['distinct'],
            zero_rows=z['zero_rows'],
            reports=[],
        )
        for r in z['reports']:
            rr = {k: r[k] for k in ('t', 'X', 'rows', 'pairs', 'e_below_one')}
            for key in ('best_e', 'best_M', 'best_R'):
                if r[key] is not None:
                    v = r[key]
                    rr[key] = {
                        k: v[k] for k in ('rows', 'e', 'R', 'M', 'B', 'H', 'core')
                    }
            small['reports'].append(rr)
        print(json.dumps(small, default=str), flush=True)
    output_path('determinant_box.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
