"""Exact finite seam evidence; general implications use the written proofs."""

from __future__ import annotations

from util.arithmetic import require
from util.seam_words import path, sccs


def step(x, s, m=3):
    return (m * x + s) // 2 if x % 2 else x // 2


def seam_graph(source, s=1, deletion=False, m=3, terminal=(1, 0)):
    p, maximum = (len(source), max(source))
    terminal = tuple(terminal)
    ell = len(terminal)
    rotations = {terminal[j:] + terminal[:j] for j in range(ell)}
    vertices = [(i, x) for i, n in enumerate(source) for x in range(1, n)]
    ids = {v: j for j, v in enumerate(vertices)}
    g = [[] for _ in vertices]
    for u, (i, x) in enumerate(vertices):
        y = step(x, s, m)
        if x % 2 == source[i] % 2:
            v = ((i + 1) % p, y)
            require(y < source[(i + 1) % p], 'Ordered literal match')
            if y > 0:
                g[u].append((ids[v], 'M'))
        values = [x]
        for _ in range(ell):
            values.append(step(values[-1], s, m))
        if tuple((v % 2 for v in values[:-1])) in rotations:
            z = values[-1]
            if 0 < z < source[i] and all((0 < v < maximum for v in values[:-1])):
                g[u].append((ids[i, z], 'I'))
        if (
            deletion
            and tuple((source[(i + j) % p] % 2 for j in range(ell))) in rotations
        ):
            j = (i + ell) % p
            if x < source[j]:
                g[u].append((ids[j, x], 'D'))
    return (vertices, g)


def evaluate(source, s=1, deletion=False, m=3, terminal=(1, 0)):
    require(
        all(
            (
                step(n, s, m) == source[(i + 1) % len(source)]
                for i, n in enumerate(source)
            )
        ),
        'Failed obligation: all((step(n, s, m) == source[(i + 1) % len(source)] for i, n in enumerate(source)))',
    )
    ell, kt = (len(terminal), sum(terminal))
    ew = ell * sum((n % 2 for n in source)) - kt * len(source)
    require(ew != 0, 'Failed obligation: ew != 0')
    vertices, g = seam_graph(source, s, deletion, m, terminal)
    comps, owner = sccs(g)
    dead = [vertices[u] for u, edges in enumerate(g) if not edges]
    counts = {
        'states': len(g),
        'dead': len(dead),
        'components': len(comps),
        'edges': sum(map(len, g)),
    }
    for nodes in comps:
        keep = set(nodes)
        for u in nodes:
            for v, label in g[u]:
                if label in ('M', 'D') and v in keep:
                    walk = [(u, v, label)] + path(g, v, u, keep)
                    output, source_consumed, counts_edit = (
                        [],
                        0,
                        {'M': 0, 'I': 0, 'D': 0},
                    )
                    edit_log = []
                    for a, b, kind in walk:
                        i, x = vertices[a]
                        counts_edit[kind] += 1
                        if kind == 'M':
                            output.append(x)
                            source_consumed += 1
                        elif kind == 'I':
                            values = []
                            for _ in range(ell):
                                values.append(x)
                                x = step(x, s, m)
                            output.extend(values)
                            edit_log.append(
                                [source_consumed, ''.join((str(v % 2) for v in values))]
                            )
                        else:
                            edit_log.append([source_consumed, 'delete'])
                            source_consumed += ell
                    require(
                        source_consumed % len(source) == 0,
                        'Failed obligation: source_consumed % len(source) == 0',
                    )
                    q = source_consumed // len(source)
                    require(q > 0 and output, 'Failed obligation: q > 0 and output')
                    require(
                        ell * sum((n % 2 for n in output)) - kt * len(output) == q * ew,
                        'Failed obligation: ell * sum((n % 2 for n in output)) - kt * len(output) == q * ew',
                    )
                    require(
                        all(
                            (
                                step(n, s, m) == output[(i + 1) % len(output)]
                                for i, n in enumerate(output)
                            )
                        ),
                        'Failed obligation: all((step(n, s, m) == output[(i + 1) % len(output)] for i, n in enumerate(output)))',
                    )
                    require(
                        max(output) < max(source),
                        'Failed obligation: max(output) < max(source)',
                    )
                    return {
                        **counts,
                        'positive_winding': True,
                        'q': q,
                        'source': source,
                        'target': output,
                        'source_min': min(source),
                        'source_max': max(source),
                        'target_min': min(output),
                        'target_max': max(output),
                        'counts_edit': counts_edit,
                        'edits': edit_log,
                        'start': vertices[walk[0][0]],
                        'dead_examples': dead[:8],
                    }
    return {
        **counts,
        'positive_winding': False,
        'source': source,
        'dead_examples': dead[:8],
    }
