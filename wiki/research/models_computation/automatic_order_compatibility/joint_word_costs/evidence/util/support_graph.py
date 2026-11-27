"""Exact source/quotient support graph and support-flag rank first test.

Uses the sparse retained min-plus model, including the original support holes.
All transitions arise from one positive canonical ternary source. No optimizer.
"""
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import json
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)
ASSETS = ROOT / 'wiki/research/models_computation/automatic_order_compatibility/minplus_construction/evidence/assets'
MODELS = json.loads((ASSETS / 'models.json').read_text())
PARS = MODELS[1]['parameters']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digits(n):
    ds = []
    while n:
        n, d = divmod(n, 3)
        ds.append(d)
    return ds[::-1]

def initial(d):
    return tuple((sum((1 << i for i, x in enumerate(p[0][d - 1]) if x >= 0)) for p in PARS))

def move(s, d):
    return tuple((sum((1 << i for i, row in enumerate(p[1][d]) if any((mask >> j & 1 and x >= 0 for j, x in enumerate(row))))) for p, mask in zip(PARS, s)))

def support(n):
    ds = digits(n)
    s = initial(ds[0])
    for d in ds[1:]:
        s = move(s, d)
    return s

def score(n):
    if n == 1:
        return (0, 0)
    ds, out = (digits(n), [])
    for seed, matrices, end in PARS:
        v = seed[ds[0] - 1]
        for d in ds[1:]:
            v = [min((x + w for x, w in zip(v, row) if x >= 0 and w >= 0), default=-1) for row in matrices[d]]
        q = min((x + w for x, w in zip(v, end) if x >= 0 and w >= 0), default=-1)
        out.append(q if q >= 0 else 5 * len(ds))
    return tuple(out)

def scc(vertices, edges):
    adj = {v: set() for v in vertices}
    rev = {v: set() for v in vertices}
    for a, b in edges:
        adj[a].add(b)
        rev[b].add(a)
    seen, order = (set(), [])

    def visit(v):
        if v in seen:
            return
        seen.add(v)
        for u in adj[v]:
            visit(u)
        order.append(v)
    for v in vertices:
        visit(v)
    comps, ids = ([], {})

    def collect(v, c):
        if v in ids:
            return
        ids[v] = len(comps)
        c.append(v)
        for u in rev[v]:
            collect(u, c)
    for v in reversed(order):
        if v not in ids:
            c = []
            collect(v, c)
            comps.append(c)
    return (comps, ids, adj)

def solve(a, b):
    a = [[F(x) for x in r] + [F(y)] for r, y in zip(a, b)]
    n = len(a)
    for j in range(n):
        i = next((i for i in range(j, n) if a[i][j]))
        a[j], a[i] = (a[i], a[j])
        c = a[j][j]
        a[j] = [x / c for x in a[j]]
        for i in range(n):
            if i != j:
                c = a[i][j]
                a[i] = [x - c * y for x, y in zip(a[i], a[j])]
    return [r[-1] for r in a]

def main():
    reps, queue, graph_edges = ({}, deque(), {})

    def add(n, ss, sq, c, last):
        key = (ss, sq, c, last)
        if key not in reps:
            reps[key] = n
            queue.append(key)
        if last and n > 1:
            target = move(sq, 2) if c else sq
            graph_edges.setdefault((ss, target), n)
    for n in range(3, 9):
        add(n, support(n), support(n // 2), n % 2, n % 3)
    while queue:
        ss, sq, c, last = queue.popleft()
        n = reps[ss, sq, c, last]
        for d in range(3):
            e, cc = divmod(3 * c + d, 2)
            add(3 * n + d, move(ss, d), move(sq, e), cc, d)
    for (ss, st), n in graph_edges.items():
        tn = (3 * n + 1) // 2 if n % 2 else n // 2
        require(n > 1 and n % 3 and (support(n) == ss) and (support(tn) == st), 'n > 1 and n % 3 and (support(n) == ss) and (support(tn) == st)')
    vertices = set((v for edge in graph_edges for v in edge))
    comps, ids, adj = scc(vertices, graph_edges)
    dag = {i: {ids[u] for v in comp for u in adj[v] if ids[u] != i} for i, comp in enumerate(comps)}
    heights = {}

    def height(i):
        if i not in heights:
            heights[i] = 1 + max((height(j) for j in dag[i]), default=0)
        return heights[i]
    for i in dag:
        height(i)

    def rank(n):
        return (0, 0, 0) if n == 1 else (heights[ids[support(n)]],) + score(n)
    fails = []
    for n in range(2, 10001):
        if n % 3 == 0:
            continue
        tn = (3 * n + 1) // 2 if n % 2 else n // 2
        require(rank(n)[0] >= rank(tn)[0], 'rank(n)[0] >= rank(tn)[0]')
        if rank(n) <= rank(tn) and len(fails) < 8:
            fails.append({'n': n, 'target': tn, 'support': support(n), 'target_support': support(tn), 'rank': rank(n), 'target_rank': rank(tn)})
    packet = json.loads((ASSETS / 'literal_packet_sources.json').read_text())
    packet_bad = [n for n in packet if rank(n) <= rank((3 * n + 1) // 2 if n % 2 else n // 2)]
    supps, todo = ({initial(1), initial(2)}, deque([initial(1), initial(2)]))
    while todo:
        v = todo.popleft()
        for d in range(3):
            u = move(v, d)
            if u not in supps:
                supps.add(u)
                todo.append(u)
    sedges = {(v, move(v, d)) for v in supps for d in range(3)}
    sc, si, sa = scc(supps, sedges)
    closed = [i for i, c in enumerate(sc) if all((si[u] == i for v in c for u in sa[v]))]
    transient = sorted((v for v in supps if si[v] not in closed))
    ix = {v: i for i, v in enumerate(transient)}
    absorptions = []
    for dest in closed:
        aa, bb = ([], [])
        for v in transient:
            row = [F(int(v == u)) for u in transient]
            rhs = F(0)
            for d in range(3):
                u = move(v, d)
                if u in ix:
                    row[ix[u]] -= F(1, 3)
                elif si[u] == dest:
                    rhs += F(1, 3)
            aa.append(row)
            bb.append(rhs)
        vals = solve(aa, bb)

        def prob(v):
            return vals[ix[v]] if v in ix else F(int(si[v] == dest))
        absorptions.append({'class': sorted(sc[dest]), 'seed1_probability': str(prob(initial(1))), 'seed2_probability': str(prob(initial(2)))})
    result = {'canonical_product_states': len(reps), 'support_vertices': sorted(vertices), 'edge_witnesses': [{'source_support': a, 'target_support': b, 'n': n} for (a, b), n in sorted(graph_edges.items())], 'sccs': [sorted(c) for c in comps], 'heights': heights, 'first_failures': fails, 'literal_packet_size': len(packet), 'literal_packet_failures': len(packet_bad), 'literal_packet_first_failures': packet_bad[:12], 'uniform_digit_closed_support_classes': absorptions}
    (OUT / 'support_graph.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'edge_witnesses'}, indent=2))
if __name__ == '__main__':
    main()
