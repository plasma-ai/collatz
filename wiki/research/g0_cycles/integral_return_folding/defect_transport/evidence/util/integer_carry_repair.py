"""First test of nonconstant integral offsets H+2z on full defect macros."""
from checks import require
from defect_transport import data, P, J, Q
from fractions import Fraction as F
from itertools import combinations
import json
D = P + J + P + Q
BOUND = 128

def compositions(a, k):
    for cuts in combinations(range(1, a), k - 1):
        c = (0,) + cuts + (a,)
        yield tuple((c[i + 1] - c[i] for i in range(k)))

def edges(w, bound):
    k, a, n, delta = data(w)
    nh = F(9 * n - 11 * delta, 8)
    require(nh.denominator == 1, 'nh.denominator == 1')
    targets = [(t, data(t)[2]) for t in compositions(a, k)]
    source_exits = sum((e >= 2 for e in w))
    out = []
    for z in range(-bound, bound + 1):
        for t, nt in targets:
            numerator = 2 * 3 ** k * z + nt - int(nh)
            if numerator % 2 ** (a + 1):
                continue
            v = numerator // 2 ** (a + 1)
            if -bound <= v <= bound:
                loss = source_exits - sum((e >= 2 for e in t))
                out.append((z, v, loss, t))
    return out
graph = {name: edges(w, BOUND) for name, w in [('P', P), ('Q', Q), ('D', D)]}
adj = {}
for name in ('P', 'Q'):
    for z, v, loss, t in graph[name]:
        adj.setdefault(z, []).append((v, name, loss, t))
cycles = []
for z, v, loss, t in graph['D']:
    seen = {v: []}
    queue = [v]
    for a in queue:
        if a == z:
            path = seen[a]
            total_loss = loss + sum((row[2] for row in path))
            cycles.append({'entry': z, 'exit': v, 'D_target': t, 'following': ''.join((row[1] for row in path)), 'loss': total_loss, 'carry_path': [v] + [row[0] for row in path]})
            break
        for row in adj.get(a, []):
            if row[0] not in seen:
                seen[row[0]] = seen[a] + [row]
                queue.append(row[0])
result = {'bound': BOUND, 'edges': {k: len(v) for k, v in graph.items()}, 'D_edges': graph['D'], 'closed_single_defect_walks': cycles}
print(json.dumps(result, indent=2))
