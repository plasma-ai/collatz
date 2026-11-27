"""Finite bounded-carry graphs and iterative strongly connected components."""
from fractions import Fraction as F
P, Q, A, R = (243, 128, 106, 115)

def ceilf(x):
    return -(-x.numerator // x.denominator)

def graph(d):
    lo = ceilf(F(A - d * (A + 1), R))
    hi = F(A + 1 - d * A, R).__floor__()
    out = {e: [] for e in range(lo, hi + 1)}
    for e in out:
        for eps in (0, 1):
            for eta in (0, 1):
                z = P * e + (d - 1) * A + d * eta - eps
                if z % Q == 0 and lo <= z // Q <= hi:
                    out[e].append((z // Q, eps, eta))
    return out

def sccs(g):
    seen, order = (set(), [])
    for v in g:
        if v in seen:
            continue
        seen.add(v)
        todo = [(v, 0)]
        while todo:
            v, j = todo[-1]
            if j == len(g[v]):
                order.append(v)
                todo.pop()
            else:
                todo[-1] = (v, j + 1)
                w = g[v][j][0]
                if w not in seen:
                    seen.add(w)
                    todo.append((w, 0))
    rev = {v: [] for v in g}
    for v, es in g.items():
        for w, _, _ in es:
            rev[w].append(v)
    seen, ans = (set(), [])
    for v in reversed(order):
        if v in seen:
            continue
        comp, todo = (set(), [v])
        seen.add(v)
        while todo:
            w = todo.pop()
            comp.add(w)
            for u in rev[w]:
                if u not in seen:
                    seen.add(u)
                    todo.append(u)
        if len(comp) > 1 or any((w == v for w, _, _ in g[v])):
            ans.append(comp)
    return ans

def audit(d):
    g = graph(d)
    comps = sccs(g)
    branches = []
    for s in comps:
        for e in s:
            es = [row for row in g[e] if row[0] in s]
            if len(es) > 1:
                branches.append((e, es))
    return dict(d=d, states=len(g), recurrent_states=sum(map(len, comps)), components=len(comps), branches=branches, recurrent_edges=[(e, z, a, b) for s in comps for e in sorted(s) for z, a, b in g[e] if z in s])
