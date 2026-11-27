"""Verify a full finite-component weight certificate and ordinary lattice graph.

The graph and every ordinary transition are rebuilt. The retained weights are
inputs checked edge by edge, never a stored success verdict.
"""

from collections import deque
from fractions import Fraction as F
from math import floor
import json
from pathlib import Path
from graph import tarjan
from checking import require

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def build(H, d, limit=200000):
    B = 1 << H
    C = d * (B - 1)
    todo = deque(range(1, (C + 2) // 3, 2))
    seen = set(todo)
    succ = {}
    while todo:
        u = todo.popleft()
        x = 3 * u - C
        require(x, 'x')
        e = (x & -x).bit_length() - 1
        v = x >> e
        outs = [(v, 0, e)]
        if e > H:
            outs.append((-v, 1, e))
        succ[u] = outs
        for v, _, _ in outs:
            if v not in seen:
                seen.add(v)
                todo.append(v)
                require(
                    len(seen) <= limit and abs(v) < 1 << 100,
                    'len(seen) <= limit and abs(v) < 1 << 100',
                )
    return succ


def odd_components(succ):
    comp = tarjan(succ)
    groups = {}
    for u, j in comp.items():
        groups.setdefault(j, []).append(u)
    result = []
    for vs in groups.values():
        allowed = set(vs)
        labels = {vs[0]: 0}
        todo = [vs[0]]
        odd = False
        while todo:
            u = todo.pop()
            for v, r, _ in succ[u]:
                if v not in allowed:
                    continue
                expected = labels[u] ^ r
                if v in labels:
                    odd |= labels[v] != expected
                else:
                    labels[v] = expected
                    todo.append(v)
        if odd:
            result.append(allowed)
    return result


def certify(H, d):
    B = 1 << H
    c = B - 1
    h = B + 1
    succ = build(H, d)
    groups = odd_components(succ)
    result = []
    for vs in groups:
        certificate = json.loads((ASSETS / 'forcing59_weights.json').read_text())
        require(
            (certificate['H'], certificate['forcing']) == (H, d),
            'weight certificate domain',
        )
        require(len(certificate['components']) == 1, 'one retained odd component')
        row = certificate['components'][0]
        weights = {int(u): F(w) for u, w in row['weights'].items()}
        require(
            set(weights) == vs, 'weights cover exactly the recomputed odd component'
        )
        require(all(w > 0 for w in weights.values()), 'positive rational weights')
        b = F(row['b'])
        require(0 < b < 1, 'strict component contraction')
        for u in vs:
            for v, _, e in succ[u]:
                if v in vs:
                    require(
                        F(3, 1 << e) * weights[u] / weights[v] <= b < 1,
                        'F(3, 1 << e) * weights[u] / weights[v] <= b < 1',
                    )
        maximum_add = max(
            [F(0)]
            + [
                F(2 * v, 1) / weights[v]
                for u in vs
                for v, r, e in succ[u]
                if r and v in vs
            ]
        )
        require(maximum_add > 0, 'maximum_add > 0')
        normalized_bound = maximum_add / (1 - b)
        states = set()
        for u in vs:
            top = weights[u] * normalized_bound
            ymax = floor((top * h / (2 * B) - u) / c)
            require(ymax < 10000000, 'ymax < 10000000')
            for y in range(1, ymax + 1, 2):
                x = B * y + u
                if y < x < B * B * y and x % 2:
                    states.add((u, y))
        edges = {}
        for u, y in states:
            x = B * y + u
            for v, r, e in succ[u]:
                if v not in vs:
                    continue
                ax, ay = (3 * x + d, 3 * y + d)
                ex = (ax & -ax).bit_length() - 1
                ey = (ay & -ay).bit_length() - 1
                if not r and ex == ey == e:
                    xp, yp = (ax >> e, ay >> e)
                elif r and ex == e + H and (ey == e - H):
                    xp, yp = (ay >> e - H, ax >> e + H)
                else:
                    continue
                require(xp - B * yp == v, 'xp - B * yp == v')
                target = (v, yp)
                if target in states:
                    require((u, y) not in edges, '(u, y) not in edges')
                    edges[u, y] = (target, r)
        visited = set()
        cycles = []
        for start in states:
            if start in visited:
                continue
            path = []
            local = {}
            z = start
            while z not in visited and z not in local and (z in edges):
                local[z] = len(path)
                path.append(z)
                z = edges[z][0]
            if z in local:
                cycle = path[local[z] :]
                parity = sum((edges[v][1] for v in cycle)) % 2
                if parity:
                    cycles.append(cycle)
            visited.update(path)
        result.append(
            dict(
                vertices=len(vs),
                strict_potential=True,
                b=str(b),
                maximum_add=str(maximum_add),
                normalized_bound=str(normalized_bound),
                integer_states=len(states),
                integer_edges=len(edges),
                reversal_edges=sorted(
                    [[u, v, e] for u in vs for v, r, e in succ[u] if r and v in vs]
                ),
                odd_cycles=sorted([sorted([[u, y] for u, y in cc]) for cc in cycles]),
                weights={str(u): str(weights[u]) for u in sorted(vs)},
            )
        )
    payload = dict(H=H, forcing=d, reachable=len(succ), components=result)
    require(
        sum(len(outs) == 2 for outs in succ.values()) == 25,
        'eligible reachable vertices',
    )
    require(
        len(succ) == 99 and len(result) == 1 and (result[0]['vertices'] == 36),
        "len(succ) == 99 and len(result) == 1 and (result[0]['vertices'] == 36)",
    )
    require(
        result[0]['integer_states'] == 134250 and result[0]['integer_edges'] == 44520,
        "result[0]['integer_states'] == 134250 and result[0]['integer_edges'] == 44520",
    )
    require(
        result[0]['odd_cycles'] == [[[-93, 373], [-3, 229], [57, 133]]],
        "result[0]['odd_cycles'] == [[[-93, 373], [-3, 229], [57, 133]]]",
    )
    require(
        len(result[0]['reversal_edges']) == 9, "len(result[0]['reversal_edges']) == 9"
    )
    require(
        [147, -33, 3] in result[0]['reversal_edges'],
        "[147, -33, 3] in result[0]['reversal_edges']",
    )
    require(
        [-1005, 399, 3] in result[0]['reversal_edges'],
        "[-1005, 399, 3] in result[0]['reversal_edges']",
    )
    require(
        all((r['strict_potential'] for r in result)),
        "all((r['strict_potential'] for r in result))",
    )
    require(
        any((any(([57, 133] in cc for cc in r['odd_cycles'])) for r in result)),
        "any((any(([57, 133] in cc for cc in r['odd_cycles'])) for r in result))",
    )

    row = result[0]
    expected = certificate['components'][0]
    for key in (
        'b',
        'maximum_add',
        'normalized_bound',
        'integer_states',
        'integer_edges',
        'reversal_edges',
        'odd_cycles',
    ):
        require(row[key] == expected[key], 'recomputed ' + key)
    require(
        (255, 0, 2) in succ[399] and (147, 0, 2) in succ[255],
        'positive normal steps after the large reversal',
    )
    return payload
