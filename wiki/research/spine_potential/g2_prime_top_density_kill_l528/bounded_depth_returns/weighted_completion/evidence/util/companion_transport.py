"""Full integer carry transport on retained positive sources and exact closures."""

from __future__ import annotations

from collections import deque

P, Q, D = 243, 128, 115


def states(y, L):
    ys = [y]
    for _ in range(L):
        s = y % Q
        if s not in (0, 1):
            raise ArithmeticError('original witness is not legal')
        y = P * (y // Q) + s
        ys.append(y)
    return ys


def run(data, atlas, panel, minima):
    ratios = {tuple(r) for row in atlas for r in row['ratios']}
    ratios.update((f['rule']['a'], f['rule']['b']) for f in data['family'])
    fixtures = [('cell', row['source'], 48) for row in panel]
    fixtures += [('minimum', int(row['source']), 2 * row['n']) for row in minima]
    expected = {}
    for rr in (data['short'], data['strong']):
        pair = rr['literal_pair']
        fixtures.append(('constructed', pair['source'], pair['macro_length']))
        expected[(pair['source'], rr['a'], rr['b'])] = pair['companion']
    checked = set()
    stats = {
        tag: dict(
            fixtures=0,
            initial_full_guard=0,
            full_survivors=0,
            max_survival=0,
            failure_reasons={},
            max_example=None,
        )
        for tag in ('cell', 'minimum', 'constructed')
    }
    for tag, y, L in fixtures:
        st = stats[tag]
        st['fixtures'] += 1
        ys = states(y, L)
        for a, b in ratios:
            # Every original-class integral companion with carry in [-b,a]
            # is selected here; the interval has length <2, not 115.
            lo = (a * (y - 1) + b - 1) // b
            hi = (a * y + b) // b
            yp = lo + (107 - lo) % D
            if yp > hi or not 1 < yp < y:
                continue
            c = a * y - b * yp
            if not -b <= c <= a:
                raise ArithmeticError('complete initial carry interval')
            st['initial_full_guard'] += 1
            y0p = yp
            survived = 0
            reason = 'full'
            for j in range(L):
                t = yp % Q
                if t not in (0, 1):
                    reason = 'companion_digit'
                    break
                nxt = P * (yp // Q) + t
                cp = a * ys[j + 1] - b * nxt
                if not -b <= cp <= a:
                    reason = 'full_carry_bound'
                    break
                survived += 1
                yp = nxt
                c = cp
            st['failure_reasons'][reason] = st['failure_reasons'].get(reason, 0) + 1
            if reason == 'full':
                st['full_survivors'] += 1
            if (y, a, b) in expected:
                if reason != 'full' or expected[(y, a, b)] != y0p:
                    raise ArithmeticError(
                        'constructed positive pair must survive the full carry test'
                    )
                checked.add((y, a, b))
            if survived > st['max_survival']:
                st['max_survival'] = survived
                st['max_example'] = dict(
                    a=a,
                    b=b,
                    source=y,
                    companion=y0p,
                    known_length=L,
                    survived=survived,
                    reason=reason,
                )

    if set(expected) != checked:
        raise ArithmeticError('missing constructed positive transport control')

    # All paths reachable from the supplied common carry are explored. This is
    # stronger than testing the two named block cycles, but says nothing about
    # other components of a huge full graph.
    closures = []
    for rr in [data['short']] + [f['rule'] for f in data['family']]:
        a, b, start = rr['a'], rr['b'], -rr['h']
        todo = deque([start])
        edges = {start: []}
        exhausted = True
        while todo:
            c = todo.popleft()
            for s in (0, 1):
                for t in (0, 1):
                    val = P * c - D * (a * s - b * t)
                    if val % Q:
                        continue
                    cp = val // Q
                    if not -b <= cp <= a:
                        continue
                    edges[c].append((s, t, cp))
                    if cp not in edges:
                        edges[cp] = []
                        todo.append(cp)
            if len(edges) > 100000:
                exhausted = False
                break
        if not exhausted:
            raise ArithmeticError('reachable carry exploration exhausted its limit')
        reverse = {c: [] for c in edges}
        for c, es in edges.items():
            for s, t, cp in es:
                reverse[cp].append(c)
        returns = {start}
        todo = deque([start])
        while todo:
            cp = todo.popleft()
            for c in reverse[cp]:
                if c not in returns:
                    returns.add(c)
                    todo.append(c)
        re = [(c, s, t, cp) for c in returns for s, t, cp in edges[c] if cp in returns]
        live = set(edges)
        while True:
            reduced = {c for c in live if any(cp in live for _, _, cp in edges[c])}
            if reduced == live:
                break
            live = reduced
        known = {
            (path[i], int(src[i]), int(dst[i]), path[i + 1])
            for path, src, dst in zip(
                rr['cycles'],
                (rr['input_zero'], ''.join(str(1 - int(s)) for s in rr['input_zero'])),
                (
                    rr['output_zero'],
                    ''.join(str(1 - int(s)) for s in rr['output_zero']),
                ),
            )
            for i in range(len(src))
        }
        closures.append(
            dict(
                block_length=rr['block_length'],
                complete=True,
                nodes=len(edges),
                edges=sum(map(len, edges.values())),
                return_component_nodes=len(returns),
                return_component_edges=len(re),
                known_cycle_edges=len(known),
                extra_return_edges=len(set(re) - known),
                live_outside_return_component=len(live - returns),
            )
        )

    out = dict(
        distinct_nonpredecessor_ratios=len(ratios),
        full_transport=stats,
        reachable_closures=closures,
    )
    return out
