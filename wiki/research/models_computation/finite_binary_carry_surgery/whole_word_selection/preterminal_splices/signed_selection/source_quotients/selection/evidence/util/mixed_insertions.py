"""Every-winding test for signed insertions from {01,11} (or {01,10,11}).

Unlike positive-deficit insertions, vertices have the complete global cap
0<y<M, with no y<x_i restriction. Every branch is evaluated literally.
The source E is positive and each allowed pair has nonnegative E, so every
source-advancing graph cycle has positive E. No arbitrary output cycle is
supplied as an input to the search.
"""
from collections import deque
from pathlib import Path
import json
import sys
from .insertion_arcs import data, phases, native, scc, bounded_cycles
from . import core

def graph(word, d, alphabet, pointwise=False, same_ratio=False):
    w = list(map(int, word))
    if not (d > 0 and d % 2 == 1):
        raise AssertionError('d > 0 and d % 2 == 1')
    raw = phases(w, d)
    if not all((x > 0 and x.denominator == 1 for x in raw)):
        raise AssertionError('ordinary source required')
    xs = list(map(int, raw))
    if not all((x % 2 == e for x, e in zip(xs, w))):
        raise AssertionError('all((x % 2 == e for x, e in zip(xs, w)))')
    p, M = (len(w), max(xs))
    allowed = {tuple(map(int, u)) for u in alphabet}
    vertices = [(i, y) for i in range(p) for y in range(1, xs[i] if pointwise else M) if y not in (d, 2 * d)]
    ids = {v: i for i, v in enumerate(vertices)}
    adj = [[] for _ in vertices]
    counts = {'source': 0, 'insert': 0}
    for u, (i, y) in enumerate(vertices):
        z = native(y, d)
        if not 0 < z < M or z in (d, 2 * d):
            continue
        v = ((i + 1) % p, z)
        if y % 2 == w[i] and v in ids:
            adj[u].append((ids[v], (w[i],)))
            counts['source'] += 1
        pair = (y % 2, z % 2)
        t = native(z, d)
        if pair in allowed and (i, t) in ids:
            adj[u].append((ids[i, t], pair))
            counts['insert'] += 1
    components = scc(adj)
    ratio_labels = set()
    if same_ratio:
        for cyc in bounded_cycles(d, M):
            if p * sum((y % 2 for y in cyc)) == len(cyc) * sum(w):
                ratio_labels.update(cyc)
    witness = None
    for u, (i, _) in enumerate(vertices):
        for v, block in adj[u]:
            if len(block) != 1 or components[u] != components[v]:
                continue
            if same_ratio and vertices[u][1] not in ratio_labels:
                continue
            previous = {v: None}
            queue = deque([v])
            while u not in previous:
                t = queue.popleft()
                for nxt, b in adj[t]:
                    if components[nxt] == components[u] and nxt not in previous:
                        previous[nxt] = (t, b)
                        queue.append(nxt)
            edges = []
            t = u
            while previous[t] is not None:
                old, b = previous[t]
                edges.append((old, t, b))
                t = old
            edges = [(u, v, block)] + list(reversed(edges))
            y = vertices[u][1]
            output = []
            bits = []
            source_count = 0
            insertions = []
            for old, nxt, b in edges:
                if len(b) == 1:
                    source_count += 1
                else:
                    insertions.append((source_count, ''.join(map(str, b))))
                for e in b:
                    if not (y % 2 == e and 0 < y < M):
                        raise AssertionError('y % 2 == e and 0 < y < M')
                    output.append(y)
                    bits.append(e)
                    y = native(y, d)
                if not y == vertices[nxt][1]:
                    raise AssertionError('y == vertices[nxt][1]')
            if not (y == vertices[u][1] and source_count % p == 0):
                raise AssertionError('y == vertices[u][1] and source_count % p == 0')
            A, S, Q = data(bits)
            if not (d * S == (Q - A) * y and 2 * sum(bits) > len(bits)):
                raise AssertionError('d * S == (Q - A) * y and 2 * sum(bits) > len(bits)')
            witness = dict(start=vertices[u], word=''.join(map(str, bits)), source_letters=source_count, insertions=insertions, phases=output, p=len(bits), k=sum(bits), minimum=min(output), maximum=max(output), D=Q - A)
            least = output.index(output[0], 1) if output[0] in output[1:] else len(output)
            witness['least_period'] = least
            witness['cost'] = core.splice_cost(word, d, output[:least])
            break
        if witness:
            break
    return dict(d=d, source=word, alphabet=list(alphabet), pointwise=pointwise, same_ratio=same_ratio, vertices=len(vertices), edges=counts, witness=witness)

def main():
    for word in ('11100', '1100'):
        try:
            graph(word, 1, ('01', '11'))
        except AssertionError as exc:
            if not str(exc) == 'ordinary source required':
                raise AssertionError("str(exc) == 'ordinary source required'")
        else:
            raise AssertionError('rational source accepted as ordinary')
    rows = []
    for word, d, alphabet, pointwise, same_ratio in [('11010101', 13, ('01', '11'), False, True), ('11010101', 13, ('01', '11'), True, False), ('11010101', 13, ('01', '10', '11'), False, False), ('0101011011011', 233, ('01', '11'), False, False), ('11100', 235, ('01', '11'), False, False), ('11100', 235, ('01', '11'), False, True), ('10', 1, ('01', '11'), False, False)]:
        row = graph(word, d, alphabet, pointwise, same_ratio)
        rows.append(row)
        summary = {k: v for k, v in row.items() if k != 'witness'}
        v = row['witness']
        if v:
            summary['witness'] = {k: v[k] for k in ['start', 'word', 'source_letters', 'insertions', 'p', 'k', 'minimum', 'maximum', 'least_period']}
        else:
            summary['witness'] = None
        print(json.dumps(summary), flush=True)
    if not [r['witness'] is not None for r in rows] == [True, False, True, False, True, True, False]:
        raise AssertionError("[r['witness'] is not None for r in rows] == [True, False, True, False, True, True, False]")
    return rows
