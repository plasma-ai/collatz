"""Exact same-clock lookahead-k macro families, with symbolic slope.

A family: states s = next k macros (de Bruijn), maps F_s(x) = p x + q_s, and for
every transition s=(u1..uk) -> s'=(u2..uk,u) reading u1, an output word v with
|v|=|u1|, O(v)=O(u1):  C_v = p C_u1 + 2^N q_s' - 3^O q_s.
Self-loops fix q on constant states; all p found exactly (no denominator cap).
"""
import sys, json
from fractions import Fraction as Fr
from itertools import product
from .words import info, carries, A, B
MAC = {'A': A, 'AB': A + B, 'ABB': A + B + B}

class Lin:
    """a + b p"""
    __slots__ = ('a', 'b')

    def __init__(s, a, b):
        s.a, s.b = (Fr(a), Fr(b))

    def at(s, p):
        return s.a + s.b * p

def solve(names, k, pfix=None):
    st = list(product(names, repeat=k))
    edges = [(s, s[1:] + (u,), s[0]) for s in st for u in names]
    incident = {s: [edge for edge in edges if s in edge[:2]] for s in st}
    I = {m: info(MAC[m]) for m in names}
    V = {m: sorted(carries(I[m][0], I[m][1])) for m in names}
    Vs = {m: set(V[m]) for m in names}
    sols = []

    def candidates():
        root = (names[0],) * k
        order, parent, seen = ([root], {}, {root})
        i = 0
        while i < len(order):
            s = order[i]
            i += 1
            for a, b, u in edges:
                if a == s and b not in seen:
                    seen.add(b)
                    parent[b] = (a, u)
                    order.append(b)
        return (root, order, parent)
    root, order, parent = candidates()
    N0, O0, C0 = I[root[0]]
    found = set()

    def check_edges(assign, p, new_state=None):
        newp = set()
        # Earlier edges were checked before descending. When a new slope is
        # fixed, and again at a leaf, the caller checks the full edge set.
        active = edges if new_state is None else incident[new_state]
        for a, b, u in active:
            if a in assign and b in assign:
                N, O, C = I[u]
                qa, qb = (assign[a], assign[b])
                alpha = C + 2 ** N * qb.b - 3 ** O * qa.b
                beta = 2 ** N * qb.a - 3 ** O * qa.a
                if p is None:
                    if alpha == 0:
                        if beta not in Vs[u]:
                            return (False, None)
                    else:
                        ps = {(c - beta) / alpha for c in V[u]}
                        newp = ps if not newp else newp & ps
                        if not newp:
                            return (False, None)
                else:
                    c = alpha * p + beta
                    if c.denominator != 1 or c.numerator not in Vs[u]:
                        return (False, None)
        return (True, newp)
    results = []

    def dfs(idx, assign, p):
        if idx == len(order):
            ok, _ = check_edges(assign, p)
            if ok:
                results.append((p, {s: assign[s] for s in order}))
            return
        s = order[idx]
        if idx == 0:
            opts = [Lin(Fr(c, 2 ** N0 - 3 ** O0), Fr(-C0, 2 ** N0 - 3 ** O0)) for c in V[s[0]]]
        else:
            a, u = parent[s]
            N, O, C = I[u]
            qa = assign[a]
            opts = [Lin((3 ** O * qa.a + c) / 2 ** N, (3 ** O * qa.b - C) / 2 ** N) for c in V[u]]
        for q in opts:
            assign[s] = q
            ok, newp = check_edges(assign, p, s)
            if ok:
                if p is None and newp:
                    for pp in sorted(newp):
                        if pfix is not None and pp != pfix:
                            continue
                        ok2, _ = check_edges(assign, pp)
                        if ok2:
                            dfs(idx + 1, assign, pp)
                else:
                    dfs(idx + 1, assign, p)
            del assign[s]
    dfs(0, {}, pfix)
    return results
