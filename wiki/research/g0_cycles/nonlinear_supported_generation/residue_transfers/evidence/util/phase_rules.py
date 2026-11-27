"""Accepted residue-block graph and exact cyclic winding certificates.

This graph is a finite test of the specified rules, not a source selector.
"""

from audit import need, OUT
from collections import defaultdict, deque
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path


def carry(w):
    c, p = (0, 1)
    for a in w:
        c, p = (3 * c + p, p * 2**a)
    return c


def decode(c, k, A):
    aa = []
    for i in range(k - 1):
        c -= 3 ** (k - i - 1)
        if c <= 0 or c % 2:
            return None
        a = (c & -c).bit_length() - 1
        c >>= a
        aa.append(a)
    return tuple(aa + [A - sum(aa)]) if c == 1 and A > sum(aa) else None


def evenlift(j):
    j %= 59
    return j if j % 2 == 0 else j + 59


def word(bs):
    return tuple((a for b in bs for a in (1, 1, 3, 1, 1, b)))


def affines(w, alpha=Q(1), beta=Q(0)):
    out = []
    for a in w:
        out.append((alpha, beta))
        alpha, beta = (3 * alpha / 2**a, (3 * beta + 1) / 2**a)
    return out


def comparison(w, t, j, bound=7):
    ss, tt = (affines(w), affines(t, Q(35, 59), Q(j, 59)))
    witnesses = []
    for alpha, beta in ss:
        options = [
            i
            for i, (a, b) in enumerate(tt)
            if a <= alpha and bound * a + b < bound * alpha + beta
        ]
        if not options:
            return None
        witnesses.append(options[0])
    return witnesses


def edges_for(alphabet, length):
    edges = []
    for size in range(1, length + 1):
        for bs in product(alphabet, repeat=size):
            w = word(bs)
            c, K, A = (carry(w), len(w), sum(w))
            delta = sum((3 - b for b in bs))
            for j in range(2, 118, 2):
                jp = evenlift(j * pow(2, delta, 59))
                num = 35 * c + 2**A * jp - 3**K * j
                need(num % 59 == 0, 'num % 59 == 0')
                t = decode(num // 59, K, A)
                if t is not None:
                    comp = comparison(w, t, j)
                    edges.append(
                        dict(bs=bs, j=j, jp=jp, delta=delta, target=t, comparison=comp)
                    )
    return edges


def components(edges):
    adj, rev = (defaultdict(list), defaultdict(list))
    vertices = list(range(2, 118, 2))
    for e in edges:
        adj[e['j']].append(e['jp'])
        rev[e['jp']].append(e['j'])
    order, seen = ([], set())

    def visit(v):
        if v in seen:
            return
        seen.add(v)
        for x in adj[v]:
            visit(x)
        order.append(v)

    for v in vertices:
        visit(v)
    parts = []
    seen.clear()
    for v in reversed(order):
        if v in seen:
            continue
        component, stack = ([], [v])
        seen.add(v)
        while stack:
            x = stack.pop()
            component.append(x)
            for y in rev[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        parts.append(sorted(component))
    return parts


def audit_graph(edges):
    parts = components(edges)
    cyclic = []
    for vs in parts:
        internal = [e for e in edges if e['j'] in vs and e['jp'] in vs]
        if not internal:
            continue
        adj = defaultdict(list)
        for e in internal:
            adj[e['j']].append(e)
        potentials = {vs[0]: 0}
        queue = deque([vs[0]])
        while queue:
            v = queue.popleft()
            for e in adj[v]:
                if e['jp'] not in potentials:
                    potentials[e['jp']] = potentials[v] + e['delta']
                    queue.append(e['jp'])
        need(len(potentials) == len(vs), 'len(potentials) == len(vs)')
        discrepancies = [
            dict(
                edge=e,
                winding=(potentials[e['j']] + e['delta'] - potentials[e['jp']]) // 58,
            )
            for e in internal
            if potentials[e['j']] + e['delta'] != potentials[e['jp']]
        ]
        for e in internal:
            need(
                (potentials[e['j']] + e['delta'] - potentials[e['jp']]) % 58 == 0,
                "(potentials[e['j']] + e['delta'] - potentials[e['jp']]) % 58 == 0",
            )
        cyclic.append(
            dict(
                vertices=vs,
                edges=len(internal),
                potentials=potentials,
                discrepancies=discrepancies,
            )
        )
    return dict(
        vertices=58,
        edges=len(edges),
        components=len(parts),
        cyclic_components=cyclic,
        all_cyclic_windings_zero=all((not c['discrepancies'] for c in cyclic)),
    )


def main():
    panels = []
    for alphabet, length in [(range(1, 7), 2), ((2, 3), 2), ((2, 3), 6)]:
        edges = edges_for(alphabet, length)
        accepted = [e for e in edges if e['comparison'] is not None]
        panel = dict(
            alphabet=list(alphabet),
            max_tiles=length,
            decoded=audit_graph(edges),
            compared=audit_graph(accepted),
            edges=edges,
        )
        panels.append(panel)
        print(
            json.dumps({k: v for k, v in panel.items() if k != 'edges'}, indent=2),
            flush=True,
        )
    (OUT / 'phase_rules.json').write_text(json.dumps(panels, indent=2) + '\n')


if __name__ == '__main__':
    main()
