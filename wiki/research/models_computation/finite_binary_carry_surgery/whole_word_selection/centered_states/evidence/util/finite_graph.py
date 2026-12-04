"""Complete bounded graph: period <=19, short library <=8, no coverage inference."""
from __future__ import annotations

import json
import math
from collections import defaultdict, deque
from types import SimpleNamespace

from .checks import require
from .words import (
    L9595,
    canon,
    centered_library,
    compile_word,
    necklaces,
    num,
    peak_num,
    reachable,
    short_swap_excluded,
)


def check():
    args = SimpleNamespace(period=19, library=8)
    maps = []
    for m in (1, 2, 3):
        lib = centered_library(args.library, m)
        maps += [
            (f'G{m}', 1, (1 << m) - 1, 1 << m, lib, False),
            (f'G{m}inv', 1 << m, 1 - (1 << m), 1, {v: u for u, v in lib.items()}, True),
        ]
    for name, a, b, den, lib in L9595:
        for u, v in lib.items():
            require(
                len(u) == len(v) and u.count('1') == v.count('1'),
                "len(u) == len(v) and u.count('1') == v.count('1')",
            )
            d = (1 << len(u)) - 3 ** u.count('1')
            require(den * num(v) == a * num(u) + b * d, (name, u, v))
        maps.append((name, a, b, den, lib, False))
    total = defaultdict(int)
    rows = []
    all_edges = []
    all_examples = []
    for p in range(3, args.period + 1):
        types = defaultdict(list)
        for w in necklaces(p):
            k = w.count('1')
            if (1 << p) - 3**k > 1 and p < 2 * k:
                types[k].append(w)
        for k, words in types.items():
            d = (1 << p) - 3**k
            adj, bi = (defaultdict(set), defaultdict(set))
            edge_names = defaultdict(set)
            for w in words:
                for name, a, b, den, pairs, inverse in maps:
                    for r in (w[i:] + w[:i] for i in range(p)):
                        v = compile_word(r, pairs)
                        if v is None:
                            continue
                        require(
                            den * num(v) == a * num(r) + b * d,
                            'den * num(v) == a * num(r) + b * d',
                        )
                        c = canon(v)
                        if c == w:
                            continue
                        if not inverse:
                            adj[w].add(c)
                        bi[w].add(c)
                        edge_names[w, c].add(name)
                        if name.startswith('H') and math.gcd(a, d) == 1:
                            bi[c].add(w)
                            edge_names[c, w].add(name + 'inv')
            vertices = set(words) | set(bi)
            vertices.update(v for vs in bi.values() for v in vs)
            pending = vertices - set(words)
            while pending:
                w = pending.pop()
                for name, a, b, den, pairs, inverse in maps:
                    for i in range(p):
                        r = w[i:] + w[:i]
                        v = compile_word(r, pairs)
                        if v is None:
                            continue
                        require(
                            den * num(v) == a * num(r) + b * d,
                            'den * num(v) == a * num(r) + b * d',
                        )
                        c = canon(v)
                        if c == w:
                            continue
                        if c not in vertices:
                            vertices.add(c)
                            pending.add(c)
                        if not inverse:
                            adj[w].add(c)
                        bi[w].add(c)
                        edge_names[w, c].add(name)
                        if name.startswith('H') and math.gcd(a, d) == 1:
                            bi[c].add(w)
                            edge_names[c, w].add(name + 'inv')
            peaks = {w: peak_num(w) for w in vertices}
            excluded = {w for w in vertices if short_swap_excluded(w)}
            row = dict(
                p=p,
                k=k,
                D=d,
                primitive=len(words),
                vertices=len(vertices),
                forward_sources=0,
                direct_descent=0,
                composed_descent=0,
                reversible_sources=0,
                reversible_descent=0,
                short_swap_excluded=len(set(words) & excluded),
                new_forward_exclusion=0,
                new_reversible_exclusion=0,
            )
            for w in words:
                f = reachable(w, adj)
                b = reachable(w, bi)
                row['forward_sources'] += bool(adj[w])
                row['direct_descent'] += any(peaks[v] < peaks[w] for v in adj[w])
                row['composed_descent'] += any(peaks[v] < peaks[w] for v in f)
                row['reversible_sources'] += bool(bi[w])
                row['reversible_descent'] += any(peaks[v] < peaks[w] for v in b)
                row['new_forward_exclusion'] += w not in excluded and bool(f & excluded)
                row['new_reversible_exclusion'] += w not in excluded and bool(
                    b & excluded
                )
                direct = any(peaks[v] < peaks[w] for v in adj[w])
                if not direct and any(peaks[v] < peaks[w] for v in b):
                    goals = {v for v in b if peaks[v] < peaks[w]}
                    todo, prev = (deque([w]), {w: None})
                    goal = None
                    while todo:
                        u = todo.popleft()
                        if u in goals:
                            goal = u
                            break
                        for v in sorted(bi[u]):
                            if v not in prev:
                                prev[v] = u
                                todo.append(v)
                    path = []
                    while goal is not None:
                        path.append(goal)
                        goal = prev[goal]
                    path.reverse()
                    all_examples.append(
                        dict(
                            path=path,
                            peaks=[peaks[v] for v in path],
                            D=d,
                            maps=[
                                sorted(edge_names[u, v]) for u, v in zip(path, path[1:])
                            ],
                        )
                    )
            for u, vs in bi.items():
                for v in sorted(vs):
                    all_edges.append(
                        dict(source=u, target=v, maps=sorted(edge_names[u, v]))
                    )
            for key, val in row.items():
                if key not in ('p', 'k', 'D'):
                    total[key] += val
            rows.append(row)
            print(json.dumps(row), flush=True)
    expected = dict(
        primitive=18179,
        forward_sources=70,
        direct_descent=8,
        composed_descent=8,
        reversible_sources=140,
        reversible_descent=70,
        short_swap_excluded=868,
        new_forward_exclusion=0,
        new_reversible_exclusion=8,
    )
    for key, value in expected.items():
        require(total[key] == value, ('complete finite graph', key, total[key], value))
    require(
        len(all_examples) == 62 and all(len(ex['path']) == 2 for ex in all_examples),
        'all additional descents are single inverse moves',
    )
    weak = defaultdict(set)
    for edge in all_edges:
        u, v = (edge['source'], edge['target'])
        weak[u].add(v)
        weak[v].add(u)
    seen = set()
    sizes = defaultdict(int)
    for u in weak:
        if u in seen:
            continue
        component = reachable(u, weak)
        seen.update(component)
        sizes[len(component)] += 1
    require(dict(sizes) == {2: 69, 3: 1}, 'weak components, not a reversibility claim')
    print('finite graph totals', dict(total), 'weak component sizes', dict(sizes))
