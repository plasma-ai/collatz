"""Actual paid literal pivots, including all finite same-ray aliases.

The seed consists of two literal source tuples, not cached success output.
At each tested cut all post-entry, pre-floor-exit clearing endpoints may be
used. Future endpoint representation is paid by the full local content.
Only a triangle whose two input rays are the CURRENT pair is a pivot.
"""

from literal import output_path

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import json
import time

import literal as j
import joint_potential as pot


def canonical(n, spec, z, native=3):
    i, oi, k, ok, q = spec
    xs = [
        j.partial_rows(j.original(n, t, native), off, native)[q]
        for t, off in [(i, oi), (k, ok)]
    ]
    r = j.pair(*xs, z)
    j.need(r is not None, 'nonzero seed')
    return r


def universe(n, endpoints, native=3):
    # Exact duplicates of the same affine point at one original endpoint
    # have identical contents and weights. Retain an actual donor witness.
    vertices = {}
    for t in endpoints:
        original = j.original(n, t, native)
        for off in range(1, t + 1):
            for q, x in j.partial_rows(original, off, native).items():
                if q:
                    key = (q, t, x['k'], x['p'])
                    if key not in vertices:
                        x = dict(x)
                        x['W'] = 2 ** (t + x['k']) * x['p']
                        x['F'] = (native ** x['s'], x['C'])
                        x['id'] = key
                        vertices[key] = x
    return list(vertices.values())


def ray_groups(vertices, ray):
    A, B = ray
    groups = defaultdict(list)
    for x in vertices:
        # A chord is parallel to (A,B) iff this EXACT linear functional
        # agrees at its two affine endpoints. q is retained separately.
        key = (x['q'], F(B * x['F'][0] - A * x['F'][1], x['W']))
        groups[key].append(x)
    incident = {}
    for group in groups.values():
        if len({x['s'] for x in group}) < 2:
            continue
        for x in group:
            others = [y for y in group if x['N'] != y['N'] and x['s'] != y['s']]
            if others:
                incident[x['id']] = others
    return incident


def reanchor(n, ray, z):
    A, B = ray
    nu = j.val2(A * n + B)
    Q = F(2**nu, A + abs(B))
    loc = pot.local(z, ray, nu, pot.order(A, 2), pot.order(A, z['p']), Q)
    return dict(ray=ray, Q=Q, **loc)


def scan(vertices, current, z, n, group_cache):
    current = [tuple(r) for r in current]
    j.need(current[0] != current[1], 'independent current pair')
    for ray in current:
        if ray not in group_cache:
            group_cache[ray] = ray_groups(vertices, ray)
    left, right = [group_cache[r] for r in current]
    points = {x['id']: x for x in vertices}
    common = left.keys() & right.keys()
    seen = set()
    best = None
    outputs = {}
    counts = dict(
        common_vertices=len(common),
        triangles=0,
        independent=0,
        zero_outputs=0,
        actual_improvements=0,
        certified_improvements=0,
    )
    old = [reanchor(n, r, z) for r in current]
    old_max = max(r['cost'] for r in old)
    for xid in common:
        x = points[xid]
        for y, w in product(left[xid], right[xid]):
            xs = sorted([x, y, w], key=lambda r: r['N'])
            if not xs[0]['N'] < xs[1]['N'] < xs[2]['N']:
                continue
            if not xs[0]['s'] < xs[1]['s'] < xs[2]['s']:
                continue
            key = tuple(v['id'] for v in xs)
            if key in seen:
                continue
            seen.add(key)
            counts['triangles'] += 1
            rows = [j.pair(xs[a], xs[b], z) for a, b in [(0, 1), (0, 2), (1, 2)]]
            if any(r is None for r in rows):
                counts['zero_outputs'] += 1
                continue
            indices = [idx for idx, r in enumerate(rows) if r['ray'] in current]
            j.need(
                len(indices) == 2, 'functional grouping identifies both current rays'
            )
            outidx = next(idx for idx in range(3) if idx not in indices)
            out = rows[outidx]
            j.need(out['ray'] not in current, 'new primitive direction')
            counts['independent'] += 1
            W = [v['W'] for v in xs]
            h = [-W[2] * rows[0]['G'], W[1] * rows[1]['G'], -W[0] * rows[2]['G']]
            for k in (0, 1):
                j.need(
                    sum(h[i] * rows[i]['ray'][k] for i in range(3)) == 0,
                    'complete signed original relation',
                )
                j.need(
                    sum(h[i] * rows[i]['g'] * rows[i]['local'][k] for i in range(3))
                    == 0,
                    'complete signed local relation',
                )
            price_bound = F(
                sum(abs(h[i]) * rows[i]['g'] * rows[i]['price'] for i in indices),
                abs(h[outidx]) * out['g'],
            )
            quality_lower = F(
                abs(h[outidx]) * 2 ** out['nu'],
                sum(abs(h[i]) * rows[i]['H'] for i in indices),
            )
            cost_bound = price_bound / quality_lower
            actual_cost = F(out['price']) / out['Q']
            j.need(
                price_bound >= out['price'] and quality_lower <= out['Q'],
                'both norms paid',
            )
            counts['actual_improvements'] += actual_cost < old_max
            counts['certified_improvements'] += cost_bound < old_max
            rec = dict(
                cuts=[v['N'] for v in xs],
                offsets=[v['offset'] for v in xs],
                q=xs[0]['q'],
                clocks=[v['k'] for v in xs],
                numerators=[v['p'] for v in xs],
                W=W,
                h=h,
                inputs=indices,
                output_index=outidx,
                rows=rows,
                price_bound=price_bound,
                quality_lower=quality_lower,
                cost_bound=cost_bound,
                actual_cost=actual_cost,
                certified_factor=cost_bound / old_max,
                actual_factor=actual_cost / old_max,
            )
            if best is None or (cost_bound, out['ray']) < (
                best['cost_bound'],
                best['rows'][best['output_index']]['ray'],
            ):
                best = rec
            if (
                out['ray'] not in outputs
                or cost_bound < outputs[out['ray']]['cost_bound']
            ):
                outputs[out['ray']] = rec
    return dict(
        counts=counts,
        seed_incident_vertices=[len(left), len(right)],
        seed_levels=[sorted({k[0] for k in group}) for group in (left, right)],
        current=old,
        best=best,
        output_certificates=list(outputs.values()),
    )


def run(n, seeds, cuts, endpoints=None, native=3, max_pivots=12):
    if native == 3 and n > 0:
        hs, D = j.complete_history(n)
        floor_exit = next(v['t'] for v in hs if v['x'] < n)
        endpoints = (
            list(range(n.bit_length(), floor_exit)) if endpoints is None else endpoints
        )
        j.need(
            all(D[t] == 3 * j.order(hs[t]['x'] + 1, 2) for t in cuts),
            'full-pd common cuts',
        )
        j.need(
            all(min(v['x'] for v in hs[: t + 1]) >= n for t in endpoints),
            'whole original floor',
        )
    else:
        j.need(endpoints is not None, 'declared finite control range')
        hs = j.history(n, max(max(endpoints), max(cuts)), native)
        floor_exit = None
    vertices = universe(n, endpoints, native)
    initial = [canonical(n, s, hs[cuts[0]], native) for s in seeds]
    current = [r['ray'] for r in initial]
    previous_R = None
    reports = []
    cache = {}
    for T in cuts:
        loc = [reanchor(n, r, hs[T]) for r in current]
        R = loc[0]['cost'] * loc[1]['cost']
        report = dict(
            T=T,
            transported_R=R,
            transport_factor=R / previous_R if previous_R else None,
            pivots=[],
        )
        for _ in range(max_pivots):
            step = scan(vertices, current, hs[T], n, cache)
            report['pivots'].append(step)
            best = step['best']
            if best is None or best['certified_factor'] >= 1:
                report['stop'] = 'no certified strictly decreasing literal pivot'
                break
            old = step['current']
            keep = min(old, key=lambda r: (r['cost'], r['ray']))
            output = best['rows'][best['output_index']]
            current = [keep['ray'], output['ray']]
        else:
            report['stop'] = 'declared finite pivot cap'
        loc = [reanchor(n, r, hs[T]) for r in current]
        report['final_pair'] = loc
        report['final_R'] = loc[0]['cost'] * loc[1]['cost']
        previous_R = report['final_R']
        reports.append(report)
    return dict(
        n=n,
        native=native,
        seeds=seeds,
        endpoints=endpoints,
        floor_exit=floor_exit,
        vertices=len(vertices),
        reports=reports,
    )


def self_checks():
    checked = []
    for n, native, endpoints in [
        (31, 3, [6, 8, 11, 12]),
        (13, 5, [7, 14, 21]),
        (-5, 3, [3, 6, 9]),
    ]:
        hs = j.history(n, max(endpoints), native)
        vertices = universe(n, endpoints, native)
        by_q = defaultdict(list)
        for x in vertices:
            by_q[x['q']].append(x)
        raw_edges = defaultdict(set)
        candidates = 0
        for group in by_q.values():
            for x, y in combinations(group, 2):
                if x['N'] >= y['N'] or x['s'] >= y['s']:
                    continue
                r = j.pair(x, y, hs[-1])
                candidates += 1
                if r is not None:
                    raw_edges[r['ray']].add(tuple(sorted([x['id'], y['id']])))
        # Compare against all direct raw pairs on this finite universe, not
        # only a sample of positive functional matches.
        rays = list(raw_edges)
        sampled = rays[:: max(1, len(rays) // 17)][:18]
        for ray in sampled:
            found = {
                tuple(sorted([xid, y['id']]))
                for xid, ys in ray_groups(vertices, ray).items()
                for y in ys
            }
            j.need(
                found == raw_edges[ray],
                'functional aliases equal exhaustive raw enumeration',
            )
        if n == 13:
            j.need(hs[7]['x'] == 13, 'native-five positive cycle preserved')
        if n == -5:
            j.need(hs[3]['x'] == -5, 'signed-three cycle preserved')
        checked.append(
            dict(n=n, native=native, raw_pairs=candidates, rays_tested=len(sampled))
        )
    example = run(
        4194303,
        [(22, 22, 38, 19, 18), (22, 22, 47, 17, 18)],
        [47],
        endpoints=[22, 38, 47],
        max_pivots=1,
    )
    best = example['reports'][0]['pivots'][0]['best']
    j.need(
        best is not None and best['certified_factor'] < F(111, 10000),
        'known quality-loss pivot is recovered and paid',
    )
    controls = []
    for n, native, endpoints, seeds in [
        (13, 5, [7, 14, 21], [(7, 7, 14, 9, 3), (7, 7, 21, 11, 3)]),
        (-5, 3, [3, 6, 9], [(3, 3, 6, 6, 1), (3, 3, 9, 9, 1)]),
    ]:
        r = run(
            n, seeds, [endpoints[-1]], endpoints=endpoints, native=native, max_pivots=1
        )
        j.need(
            r['reports'][0]['pivots'][0]['counts']['triangles'] > 0,
            'native control has genuine paid triangle',
        )
        controls.append(
            dict(
                n=n,
                native=native,
                triangles=r['reports'][0]['pivots'][0]['counts']['triangles'],
            )
        )
    return dict(
        alias_checks=checked,
        quality_loss_factor=best['certified_factor'],
        controls=controls,
    )


if __name__ == '__main__':
    print(json.dumps(dict(self_checks=self_checks()), default=str), flush=True)
    specs = [
        (4194303, [(26, 22, 27, 22, 19), (27, 26, 38, 20, 1)], [40, 45, 48]),
        (
            129999294555010143092735,
            [(78, 78, 82, 80, 1), (81, 77, 83, 81, 5)],
            [83, 84, 96],
        ),
    ]
    for n, seeds, cuts in specs:
        start = time.monotonic()
        out = run(n, seeds, cuts)
        output_path(f'pivot_paths_{n}.json').write_text(
            json.dumps(out, default=str, indent=2) + '\n'
        )
        print(
            json.dumps(
                dict(
                    n=n,
                    seconds=time.monotonic() - start,
                    vertices=out['vertices'],
                    reports=[
                        dict(
                            T=r['T'],
                            R=str(r['final_R']),
                            R_float=float(r['final_R']),
                            transport=str(r['transport_factor']),
                            stop=r['stop'],
                            pair=[v['local'] for v in r['final_pair']],
                            scans=[
                                dict(
                                    **s['counts'],
                                    incident=s['seed_incident_vertices'],
                                    levels=s['seed_levels'],
                                    best_factor=str(s['best']['certified_factor'])
                                    if s['best']
                                    else None,
                                )
                                for s in r['pivots']
                            ],
                        )
                        for r in out['reports']
                    ],
                )
            ),
            flush=True,
        )
