"""Exact first test: all source-arc insertions, without a winding cutoff.

Edges either consume one source letter or insert one contracting source arc
of length at most p. Vertices include all lower labels (not just the source
parity), so successive insertion blocks are not lost. Every emitted phase
is checked below the original maximum. A source edge in a directed SCC
gives an accepted whole-source edit. No existence claim is built in.
"""
from collections import deque
from fractions import Fraction as F
from pathlib import Path
import json

def data(w):
    A, S, Q = (1, 0, 1)
    for e in w:
        S = (3 if e else 1) * S + e * Q
        A *= 3 if e else 1
        Q *= 2
    return (A, S, Q)

def fixed(w, d):
    A, S, Q = data(w)
    return F(d * S, Q - A)

def phases(w, d):
    y = fixed(w, d)
    out = []
    for e in w:
        out.append(y)
        y = (3 * y + d) / 2 if e else y / 2
    if not y == out[0]:
        raise AssertionError('y == out[0]')
    return out

def native(y, d):
    return (3 * y + d) // 2 if y % 2 else y // 2

def bounded_cycles(d, M):
    done, cycles = (set(), [])
    for y in range(1, M):
        path, pos = ([], {})
        while 0 < y < M and y not in done and (y not in pos):
            pos[y] = len(path)
            path.append(y)
            y = native(y, d)
        if y in pos:
            cyc = path[pos[y]:]
            j = cyc.index(min(cyc))
            cycles.append(cyc[j:] + cyc[:j])
        done.update(path)
    return sorted(cycles)

def scc(adj):
    N = len(adj)
    seen, order = (set(), [])
    for u in range(N):
        if u in seen:
            continue
        seen.add(u)
        stack = [(u, 0)]
        while stack:
            v, j = stack[-1]
            if j == len(adj[v]):
                stack.pop()
                order.append(v)
                continue
            stack[-1] = (v, j + 1)
            t = adj[v][j][0]
            if t not in seen:
                seen.add(t)
                stack.append((t, 0))
    rev = [[] for _ in adj]
    for u, row in enumerate(adj):
        for v, _ in row:
            rev[v].append(u)
    comp = [-1] * N
    count = 0
    for u in reversed(order):
        if comp[u] != -1:
            continue
        comp[u] = count
        queue = [u]
        for v in queue:
            for t in rev[v]:
                if comp[t] == -1:
                    comp[t] = count
                    queue.append(t)
        count += 1
    return comp

def graph(w, d, near, preserve_excess=False):
    xs = phases(w, d)
    if not all((x.denominator == 1 for x in xs)):
        raise AssertionError('all((x.denominator == 1 for x in xs))')
    xs = list(map(int, xs))
    p, M = (len(w), max(xs))
    A0, _, Q0 = data(w)
    arcs = {}
    for t in range(p):
        for a in range(1, p + 1):
            u = tuple((w[(t + j) % p] for j in range(a)))
            A, S, Q = data(u)
            if Q <= A or (near and Q * A0 > A * Q0):
                continue
            if preserve_excess and 2 * sum(u) < len(u):
                continue
            arcs[u] = (A, S, Q, t)
    vertices = [(i, y) for i, x in enumerate(xs) for y in range(1, x) if y not in (d, 2 * d)]
    ids = {v: j for j, v in enumerate(vertices)}
    paths = {}
    for y in range(1, M):
        z, bits, found = (y, [], [])
        for a in range(1, p + 1):
            if not 0 < z < M or z in (d, 2 * d):
                break
            bits.append(z % 2)
            z = native(z, d)
            if not 0 < z < M or z in (d, 2 * d):
                break
            u = tuple(bits)
            if u in arcs:
                found.append((z, u))
        paths[y] = found
    adj = [[] for _ in vertices]
    kinds = {'source': 0, 'insert': 0}
    for j, (i, y) in enumerate(vertices):
        if y % 2 == w[i]:
            v = ((i + 1) % p, native(y, d))
            if v in ids:
                adj[j].append((ids[v], (w[i],)))
                kinds['source'] += 1
        for z, u in paths[y]:
            A, S, Q, _ = arcs[u]
            if d * S >= (Q - A) * xs[i] or (i, z) not in ids:
                continue
            adj[j].append((ids[i, z], u))
            kinds['insert'] += 1
    comp = scc(adj)
    witness = None
    for j, (i, _) in enumerate(vertices):
        for v, u in adj[j]:
            if vertices[v][0] == i or comp[j] != comp[v]:
                continue
            prev = {v: None}
            queue = deque([v])
            while j not in prev:
                t = queue.popleft()
                for nxt, block in adj[t]:
                    if comp[nxt] == comp[j] and nxt not in prev:
                        prev[nxt] = (t, block)
                        queue.append(nxt)
            edges, t = ([], j)
            while prev[t] is not None:
                old, block = prev[t]
                edges.append((old, t, block))
                t = old
            edges = [(j, v, u)] + list(reversed(edges))
            bits, output, edits, source_count = ([], [], [], 0)
            yy = vertices[j][1]
            for old, nxt, block in edges:
                consume = vertices[old][0] != vertices[nxt][0]
                if consume:
                    source_count += 1
                else:
                    edits.append((source_count, ''.join(map(str, block))))
                for e in block:
                    if not (yy % 2 == e and 0 < yy < M):
                        raise AssertionError('yy % 2 == e and 0 < yy < M')
                    output.append(yy)
                    bits.append(e)
                    yy = native(yy, d)
                if not yy == vertices[nxt][1]:
                    raise AssertionError('yy == vertices[nxt][1]')
            if not (yy == vertices[j][1] and source_count % p == 0):
                raise AssertionError('yy == vertices[j][1] and source_count % p == 0')
            A, S, Q = data(bits)
            if not d * S == (Q - A) * yy:
                raise AssertionError('d * S == (Q - A) * yy')
            witness = dict(start=vertices[j], source_letters=source_count, insertions=edits, word=''.join(map(str, bits)), phases=output, max=max(output), min=min(output), type=[len(bits), sum(bits)], divisor=Q - A)
            break
        if witness:
            break
    cyclic_edges = sum((comp[u] == comp[v] for u, row in enumerate(adj) for v, _ in row))
    max_rank = None
    if cyclic_edges == 0:
        indeg = [0] * len(adj)
        for row in adj:
            for v, _ in row:
                indeg[v] += 1
        order = [v for v, n in enumerate(indeg) if n == 0]
        for u in order:
            for v, _ in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    order.append(v)
        if not len(order) == len(adj):
            raise AssertionError('len(order) == len(adj)')
        rank = [0] * len(adj)
        for u in reversed(order):
            rank[u] = max((rank[v] + 1 for v, _ in adj[u]), default=0)
        if not all((rank[u] > rank[v] for u, row in enumerate(adj) for v, _ in row)):
            raise AssertionError('all((rank[u] > rank[v] for u, row in enumerate(adj) for v, _ in row))')
        max_rank = max(rank, default=0)
    return dict(d=d, w=''.join(map(str, w)), near=near, preserve_excess=preserve_excess, source=xs, alphabet_size=len(arcs), vertices=len(vertices), edges=kinds, cyclic_edges=cyclic_edges, max_rank=max_rank, witness=witness, bounded_cycles=bounded_cycles(d, M))

def main():
    rows = []
    for word, d in [('0101011011011', 233), ('11100', 235)]:
        for near, heavy in [(True, False), (False, False), (False, True)]:
            row = graph(list(map(int, word)), d, near, heavy)
            rows.append(row)
            summary = {k: v for k, v in row.items() if k not in ('source', 'bounded_cycles', 'witness')}
            if row['witness']:
                summary['witness'] = {k: v for k, v in row['witness'].items() if k != 'phases'}
            summary['bounded_cycles'] = [dict(p=len(c), k=sum((x % 2 for x in c)), minimum=min(c), maximum=max(c)) for c in row['bounded_cycles']]
            print(json.dumps(summary), flush=True)
    return rows
