"""Exact bounded-state graph; no claim about unbounded states."""
from collections import deque
import itertools
from support import info

def graph(H, Dmax, m=1):
    lower = 5 * m - 10 * 2 ** H
    vertices = {(d, h, Q) for d in range(Dmax + 1) for h in range(H + 1) for Q in range(3 ** d * lower, 7 * m * 3 ** d + 1) if h == 0 or Q % 2}
    options = {}
    for d in range(Dmax + 1):
        for h in range(H + 1):
            opts = []
            for hh in range(H + 1):
                L = 3 + hh - h
                if L < 0:
                    continue
                for bits in itertools.product('01', repeat=L):
                    w = ''.join(bits)
                    _, P, C = info(w)
                    dd = d + P - 2
                    if 0 <= dd <= Dmax:
                        opts.append((dd, hh, w, P, C))
            options[d, h] = opts
    edges = {v: [] for v in vertices}
    reverse = {v: [] for v in vertices}
    for d, h, Q in vertices:
        for C in (5, 7):
            for dd, hh, w, P, D in options[d, h]:
                num = 3 ** P * Q + 2 ** h * D - m * 3 ** dd * C
                to = (dd, hh, num // 8)
                if num % 8 == 0 and to in vertices:
                    edges[d, h, Q].append((C, w, to))
                    reverse[to].append((d, h, Q))
    out = {v: len(edges[v]) for v in vertices}
    queue = deque((v for v in vertices if out[v] == 0))
    dead = set(queue)
    while queue:
        v = queue.popleft()
        for old in reverse[v]:
            out[old] -= 1
            if out[old] == 0:
                dead.add(old)
                queue.append(old)
    live = vertices - dead
    return {v: [e for e in edges[v] if e[2] in live] for v in live}
