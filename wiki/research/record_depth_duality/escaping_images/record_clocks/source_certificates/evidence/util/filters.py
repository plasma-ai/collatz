"""Exact binary domain of a finite integer polynomial filter."""
from fractions import Fraction as F
from itertools import product
from util.carries import P, Q, audit, sccs

def domain(c):
    m = len(c) - 1
    mask = (1 << m) - 1
    g = {u: [] for u in range(1 << m)}
    for u in g:
        bits = [u >> i & 1 for i in range(m)]
        for b in (0, 1):
            v = sum((x * y for x, y in zip(c, bits + [b])))
            if v in (0, 1):
                g[u].append(((u >> 1) + (b << m - 1), b, v))
    comps = sccs(g)
    branches = []
    for s in comps:
        for u in s:
            es = [row for row in g[u] if row[0] in s]
            if len(es) > 1:
                branches.append(dict(state=u, edges=es, component_size=len(s)))
    return dict(coefficients=c, degree=m, value=str(sum((F(a) * F(P, Q) ** i for i, a in enumerate(c)))), recurrent_states=sum(map(len, comps)), component_sizes=sorted(map(len, comps)), branches=branches)
