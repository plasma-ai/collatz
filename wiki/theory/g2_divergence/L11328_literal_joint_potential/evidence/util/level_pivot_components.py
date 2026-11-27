"""Exact finite components allowing conductor drops AND literal pivots.

Conductor drops are one level at a time with both original endpoint/donor
tuples unchanged. Every same-ray representation in the finite endpoint bank
is admitted. Nonmonotone cost is allowed. New endpoint acquisition is not
silently identified with either operation.
"""

from literal import output_path

from collections import deque
from fractions import Fraction as F
import json
import time
import pivot_paths as p


def level_outputs(n, ray, vertices, z, group_cache, partial_cache):
    if ray not in group_cache:
        group_cache[ray] = p.ray_groups(vertices, ray)
    point = {v['id']: v for v in vertices}
    edges = set()
    out = {}
    zeros = 0
    for xid, others in group_cache[ray].items():
        for y in others:
            if xid[0] <= 1:
                continue
            key = tuple(sorted([xid, y['id']]))
            if key in edges:
                continue
            edges.add(key)
            x, y = sorted([point[xid], y], key=lambda r: r['N'])
            q = x['q']
            following = []
            for v in [x, y]:
                pairkey = (v['N'], v['offset'])
                if pairkey not in partial_cache:
                    partial_cache[pairkey] = p.j.partial_rows(
                        p.j.original(n, v['N']), v['offset']
                    )
                following.append(partial_cache[pairkey][q - 1])
            before = p.j.pair(x, y, z)
            p.j.need(
                before is not None and before['ray'] == ray,
                'actual alias of current ray',
            )
            raw = p.j.level_row(x, y)
            raw_next = p.j.level_row(*following)
            driver = tuple(
                2 ** (y['N'] + y['k']) * x['F'][i] - 2 ** (x['N'] + x['k']) * y['F'][i]
                for i in (0, 1)
            )
            p.j.need(
                raw_next == tuple(3 * raw[i] + driver[i] for i in (0, 1)),
                'exact native level driver including both endpoint clocks',
            )
            after = p.j.pair(*following, z)
            if after is None:
                zeros += 1
                continue
            if after['ray'] == ray:
                continue
            N0 = F(before['price']) / before['Q']
            N1 = F(after['price']) / after['Q']
            factor = F(after['price'], before['price']) * before['Q'] / after['Q']
            p.j.need(factor == N1 / N0, 'complete joint level charge')
            out.setdefault(
                after['ray'],
                dict(
                    cuts=[x['N'], y['N']],
                    offsets=[x['offset'], y['offset']],
                    q=q,
                    next_q=q - 1,
                    driver=driver,
                    before=before,
                    after=after,
                    factor=factor,
                ),
            )
    return list(out.values()), zeros


def component(n, seeds, cuts, max_states=10000):
    hs, D = p.j.complete_history(n)
    end = next(z['t'] for z in hs if z['x'] < n)
    vertices = p.universe(n, range(n.bit_length(), end))
    initial = tuple(sorted(p.canonical(n, s, hs[cuts[0]])['ray'] for s in seeds))
    seen = {initial}
    queue = deque([initial])
    group_cache = {}
    partial_cache = {}
    level_cache = {}
    parents = {}
    counts = dict(pivot_edges=0, level_edges=0, zero_outputs=0, repeated_pair=0)
    while queue and len(seen) <= max_states:
        state = queue.popleft()
        scan = p.scan(vertices, state, hs[cuts[0]], n, group_cache)
        successors = []
        for record in scan['output_certificates']:
            newray = record['rows'][record['output_index']]['ray']
            for keep in state:
                successors.append(
                    (tuple(sorted([keep, newray])), dict(kind='pivot', record=record))
                )
                counts['pivot_edges'] += 1
        for index, ray in enumerate(state):
            if ray not in level_cache:
                level_cache[ray], zeros = level_outputs(
                    n, ray, vertices, hs[cuts[0]], group_cache, partial_cache
                )
                counts['zero_outputs'] += zeros
            for record in level_cache[ray]:
                newray = record['after']['ray']
                keep = state[1 - index]
                if newray == keep:
                    counts['repeated_pair'] += 1
                    continue
                successors.append(
                    (tuple(sorted([keep, newray])), dict(kind='level', record=record))
                )
                counts['level_edges'] += 1
        for nxt, move in successors:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
                parents[nxt] = (state, move)
    complete = not queue
    reports = []
    for T in cuts:
        best = None
        for state in seen:
            loc = [p.reanchor(n, r, hs[T]) for r in state]
            R = loc[0]['cost'] * loc[1]['cost']
            if best is None or R < best['R']:
                best = dict(R=R, pair=loc, state=state)
        path = []
        state = best['state']
        while state != initial:
            prior, move = parents[state]
            loc = [p.reanchor(n, r, hs[T]) for r in state]
            path.append(dict(state=state, R=loc[0]['cost'] * loc[1]['cost'], move=move))
            state = prior
        path.reverse()
        best['path'] = path
        reports.append(dict(T=T, best=best))
    return dict(
        n=n,
        seeds=seeds,
        endpoints=[n.bit_length(), end - 1],
        complete=complete,
        state_cap=max_states,
        states=len(seen),
        counts=counts,
        reports=reports,
    )


if __name__ == '__main__':
    specs = [
        (
            'isolated',
            4194303,
            [(26, 22, 27, 22, 19), (27, 26, 38, 20, 1)],
            [40, 45, 48],
        ),
        (
            'isolated',
            129999294555010143092735,
            [(78, 78, 82, 80, 1), (81, 77, 83, 81, 5)],
            [83, 84, 96],
        ),
        (
            'connected',
            4194303,
            [(34, 33, 36, 28, 1), (34, 33, 46, 39, 1)],
            [40, 45, 48],
        ),
        (
            'connected',
            129999294555010143092735,
            [(80, 79, 88, 81, 2), (80, 79, 95, 75, 2)],
            [77, 84, 96],
        ),
    ]
    results = []
    for name, n, seeds, cuts in specs:
        start = time.monotonic()
        r = component(n, seeds, cuts)
        results.append(dict(name=name, **r))
        print(
            json.dumps(
                dict(
                    name=name,
                    n=n,
                    seconds=time.monotonic() - start,
                    complete=r['complete'],
                    states=r['states'],
                    counts=r['counts'],
                    reports=[
                        dict(
                            T=z['T'],
                            R=str(z['best']['R']),
                            R_float=float(z['best']['R']),
                            pair=[v['local'] for v in z['best']['pair']],
                            path=[w['move']['kind'] for w in z['best']['path']],
                        )
                        for z in r['reports']
                    ],
                )
            ),
            flush=True,
        )
    output_path('level_pivot_components.json').write_text(
        json.dumps(results, default=str, indent=2) + '\n'
    )
