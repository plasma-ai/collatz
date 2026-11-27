"""Try to refute uniform sub-half rounding before using it in closure."""
from .support import require
from fractions import Fraction as F
import json

def graph(H, N, m=3, cap=F(1)):
    Q = 2 ** H
    out = {}
    for u in range(1, N + 1):
        es = []
        if u % 2 == 0:
            if m * u // 2 <= N:
                es.append((m * u // 2, 0, F(0)))
        else:
            Qk, k = (Q, 1)
            while Qk < m * u:
                v = (m * u + 2 * Qk - 1) // (2 * Qk)
                R = 2 * Qk * v - m * u
                if 0 < R < cap * (Qk - 1) and v <= N:
                    es.append((v, k, F(R, Qk - 1)))
                Qk *= Q
                k += 1
        out[u] = es
    return out

def find_cycle(g, H, m=3):
    color = {}
    for root in g:
        if root in color:
            continue
        stack = [(root, iter(g[root]))]
        path = [root]
        pos = {root: 0}
        color[root] = 1
        while stack:
            u, it = stack[-1]
            try:
                v, k, r = next(it)
            except StopIteration:
                color[u] = 2
                pos.pop(u)
                stack.pop()
                path.pop()
                continue
            if color.get(v) == 1:
                cy = path[pos[v]:]
                rows = []
                for a, b in zip(cy, cy[1:] + cy[:1]):
                    kk, rr = next(((kk, rr) for vv, kk, rr in g[a] if vv == b))
                    require(2 ** (1 + H * kk) * b == m * a + rr * (2 ** (H * kk) - 1), 'rounding_test: 2 ** (1 + H * kk) * b == m * a + rr * (2 ** (H * kk) - 1)')
                    rows.append(dict(u=a, v=b, k=kk, r=str(rr)))
                return rows
            if not color.get(v):
                color[v] = 1
                pos[v] = len(path)
                path.append(v)
                stack.append((v, iter(g[v])))
    return None
