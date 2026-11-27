"""Complete finite pivot components, allowing arbitrarily costly pivots.

This removes greedy monotonicity from the previous first test. Completeness
means only all actual post-entry/pre-exit endpoints of the declared source;
there is no assertion about its infinite literal bank or DIV-H2 sources.
"""

from literal import output_path

from collections import deque
import json
import time
import pivot_paths as p


def component(n, seeds, cuts, max_states=200):
    hs, D = p.j.complete_history(n)
    end = next(z['t'] for z in hs if z['x'] < n)
    vertices = p.universe(n, range(n.bit_length(), end))
    initial = tuple(sorted(p.canonical(n, s, hs[cuts[0]])['ray'] for s in seeds))
    seen = {initial}
    queue = deque([initial])
    cache = {}
    edges = []
    while queue and len(seen) <= max_states:
        state = queue.popleft()
        scan = p.scan(vertices, state, hs[cuts[0]], n, cache)
        outputs = [
            z['rows'][z['output_index']]['ray'] for z in scan['output_certificates']
        ]
        for ray in outputs:
            for keep in state:
                nxt = tuple(sorted([keep, ray]))
                edges.append(dict(source=state, target=nxt))
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
    complete = not queue
    reports = []
    for T in cuts:
        p.j.need(D[T] == 3 * p.j.order(hs[T]['x'] + 1, 2), 'common full-pd cut')
        best = None
        for state in seen:
            loc = [p.reanchor(n, r, hs[T]) for r in state]
            R = loc[0]['cost'] * loc[1]['cost']
            if best is None or R < best['R']:
                best = dict(R=R, pair=loc)
        reports.append(dict(T=T, best=best))
    return dict(
        n=n,
        seeds=seeds,
        endpoint_range=[n.bit_length(), end - 1],
        vertices=len(vertices),
        complete=complete,
        state_cap=max_states,
        states=sorted(seen),
        edges=edges,
        reports=reports,
    )


if __name__ == '__main__':
    cases = [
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
    for name, n, seeds, cuts in cases:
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
                    states=len(r['states']),
                    edges=len(r['edges']),
                    reports=[
                        dict(
                            T=z['T'],
                            R=str(z['best']['R']),
                            R_float=float(z['best']['R']),
                            pair=[v['local'] for v in z['best']['pair']],
                        )
                        for z in r['reports']
                    ],
                )
            ),
            flush=True,
        )
    output_path('pivot_components.json').write_text(
        json.dumps(results, default=str, indent=2) + '\n'
    )
