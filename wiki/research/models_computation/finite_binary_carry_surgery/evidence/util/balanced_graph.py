"""Exact finite seam evidence; general implications use the written proofs."""

from __future__ import annotations

from util.arithmetic import require, tile_data
from util.balanced_words import returns
from util.pair_graph import step
from util.seam_words import cycles, path, sccs


def output_returns(start, maximum, m=3, s=1, ell=2, kt=1):
    """All distinct balanced endpoints, solved from finite preperiod and drift."""
    seen = {}
    values = []
    height = [0]
    x = start
    found = {}
    while 0 < x < maximum and x not in seen:
        seen[x] = len(values)
        values.append(x)
        height.append(height[-1] + ell * (x % 2) - kt)
        x = step(x, s, m)
        length = len(values)
        if 0 < x < maximum and height[-1] == 0:
            found.setdefault(x, length)
    if x in seen:
        mu = seen[x]
        period = len(values) - mu
        excess = height[-1] - height[mu]
        for t in range(mu, len(values)):
            if excess:
                if -height[t] % excess:
                    continue
                q = -height[t] // excess
                if q < 0:
                    continue
            elif height[t]:
                continue
            else:
                q = int(t == 0)
            length = t + q * period
            if length > 0:
                endpoint = values[t]
                found[endpoint] = min(found.get(endpoint, length), length)
    return sorted(found.items())


def graph(source, s=1, m=3, ell=2, kt=1):
    require(m > 0 and m % 2 == 1 and s % 2 == 1, 'Odd literal-map parameters')
    require(ell > 0 and 0 <= kt <= ell, 'Native integer weight parameters')
    require(source and min(source) > 0, 'Positive nonempty source')
    p = len(source)
    maximum = max(source)
    require(
        all((step(x, s, m) == source[(i + 1) % p] for i, x in enumerate(source))),
        'Literal source',
    )
    vertices = [(i, x) for i, n in enumerate(source) for x in range(1, n)]
    ids = {v: j for j, v in enumerate(vertices)}
    g = [[] for _ in vertices]
    source_returns = [returns([x % 2 for x in source], i, ell, kt) for i in range(p)]
    out_returns = {
        x: output_returns(x, maximum, m, s, ell, kt) for x in range(1, maximum)
    }
    for u, (i, x) in enumerate(vertices):
        if x % 2 == source[i] % 2:
            y = step(x, s, m)
            require(y < source[(i + 1) % p], 'Ordered literal match')
            if y > 0:
                g[u].append((ids[(i + 1) % p, y], ('M', 1)))
        for y, length in out_returns[x]:
            if (i, y) in ids:
                g[u].append((ids[i, y], ('I', length)))
        for j, length in source_returns[i]:
            if (j, x) in ids:
                g[u].append((ids[j, x], ('D', length)))
    return (vertices, g)


def evaluate(source, s=1, m=3, ell=2, kt=1):
    p = len(source)
    excess = ell * sum((x % 2 for x in source)) - kt * p
    require(excess != 0, 'Nonzero native source excess')
    vertices, g = graph(source, s, m, ell, kt)
    comps, owner = sccs(g)
    info = {
        'm': m,
        's': s,
        'source_min': min(source),
        'source_max': max(source),
        'states': len(g),
        'edges': sum(map(len, g)),
        'positive_winding': False,
    }
    for u, edges in enumerate(g):
        for v, label in edges:
            if label[0] == 'I' or owner[u] != owner[v]:
                continue
            walk = [(u, v, label)] + path(g, v, u, set(comps[owner[u]]))
            out = []
            consumed = 0
            decoded = []
            for a, b, (kind, length) in walk:
                i, x = vertices[a]
                decoded.append([i, x, kind, length])
                if kind != 'I':
                    consumed += length
                if kind != 'D':
                    for _ in range(length):
                        out.append(x)
                        x = step(x, s, m)
                    require(x == vertices[b][1], 'Decoded output endpoint')
            require(consumed > 0 and consumed % p == 0, 'Positive source winding')
            require(
                out and max(out) < max(source) and (min(out) > 0), 'Full integer height'
            )
            require(
                all(
                    (
                        step(x, s, m) == out[(j + 1) % len(out)]
                        for j, x in enumerate(out)
                    )
                ),
                'Literal cyclic output',
            )
            q = consumed // p
            require(
                ell * sum((x % 2 for x in out)) - kt * len(out) == q * excess,
                'Native defect conserved',
            )
            return {
                **info,
                'positive_winding': True,
                'q': q,
                'target': out,
                'target_min': min(out),
                'target_max': max(out),
                'walk': decoded,
            }
    return info


def endpoint_tests():
    checked = 0
    for m, s, ell, kt in ((3, 1, 2, 1), (3, 5, 2, 1), (3, -1, 1, 1), (5, 1, 5, 2)):
        cap = 80
        for x in range(1, cap):
            exact = dict(output_returns(x, cap, m, s, ell, kt))
            horizon = (max(ell, kt) + 2) * cap * cap
            y = x
            h = 0
            brute = {}
            for length in range(1, horizon + 1):
                h += ell * (y % 2) - kt
                y = step(y, s, m)
                if not 0 < y < cap:
                    break
                if h == 0:
                    brute.setdefault(y, length)
            require(exact == brute, 'Complete bounded-trajectory return endpoints')
            checked += 1

    require(checked == 316, 'All four maps and 79 initial states per map')


def run_checks():
    endpoint_tests()
    vertices, edges = graph([15, 21, 30], -3, 3, 1, 1)
    low = vertices.index((0, 1))
    require(
        not any(label[0] == 'M' for _, label in edges[low]),
        'Negative offset must not emit a nonpositive matching endpoint',
    )
    fixtures = [
        (3, 13, 131, 2, 1, True),
        (3, 5, 23, 2, 1, False),
        (3, -1, 5, 1, 1, False),
        (3, -1, 17, 1, 1, True),
        (5, 1, 13, 5, 2, True),
        (5, 1, 17, 5, 2, False),
    ]
    for m, s, minimum, ell, kt, expected in fixtures:
        source = next((c for c in cycles(3000, m, s) if min(c) == minimum))
        result = evaluate(source, s, m, ell, kt)
        require(result['positive_winding'] == expected, 'Balanced constructor fixture')
        if expected:
            tile_data(tuple(result['target']), m, s)
        sizes = {
            (3, 13, 131): (24633, 97406),
            (3, 5, 23): (188, 565),
            (3, -1, 5): (19, 30),
            (3, -1, 17): (636, 1203),
            (5, 1, 13): (512, 1206),
            (5, 1, 17): (344, 921),
        }
        require(
            (result['states'], result['edges']) == sizes[m, s, minimum],
            'Complete balanced graph size',
        )
        if (m, s, minimum) == (3, 13, 131):
            target = [211, 323, 491, 743, 1121, 1688, 844, 422]
            require(
                result['target'] == target * 3 and result['q'] == 1,
                'Target-free constructor recovers the displayed repair',
            )
