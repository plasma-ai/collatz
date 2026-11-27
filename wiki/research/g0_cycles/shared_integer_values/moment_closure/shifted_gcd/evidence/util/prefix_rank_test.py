"""Test the stronger requirement that a graph rank respect binary prefixes."""
from .support import require
import json
from fractions import Fraction
from .rounding_test import graph, find_cycle

def find(g):
    done = set()
    for root in g:
        if root in done:
            continue
        path = [root]
        edges = []
        pos = {root: 0}
        stack = [iter(g[root])]
        while stack:
            try:
                v, label = next(stack[-1])
            except StopIteration:
                done.add(path.pop())
                pos.pop(next(reversed(pos)))
                stack.pop()
                if edges:
                    edges.pop()
                continue
            if v in pos:
                i = pos[v]
                return dict(vertices=path[i:], labels=edges[i:] + [label])
            if v in done:
                continue
            pos[v] = len(path)
            path.append(v)
            edges.append(label)
            stack.append(iter(g[v]))
    return None
out = []
for coordinate in ['u', 'n']:
    N = 20000
    base = graph(1, N)
    g = {u: [(v, dict(kind='rounding', e=1 + k, r=str(r))) for v, k, r in es] for u, es in base.items()}
    for u in g:
        x = u if coordinate == 'u' else 2 * u - 1
        for ell in range(1, x.bit_length()):
            prefix = x >> ell
            if coordinate == 'n' and prefix % 2 == 0:
                continue
            v = prefix if coordinate == 'u' else (prefix + 1) // 2
            g[u].append((v, dict(kind='prefix', ell=ell)))
    out.append(dict(coordinate=coordinate, N=N, cycle=find(g)))
print(json.dumps(out, indent=2))
