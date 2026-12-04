"""Finite same-clock graphs with native odd denominators."""
from itertools import product
from collections import deque
from fractions import Fraction as F
from math import ceil, floor, gcd
from .words import info, carries

def graph(k, d, u):
    P, Q = (9 ** k, 8 ** k)
    inputs = {''.join(w): info(''.join(('110' if c == 'A' else '101' for c in w)))[2] for w in product('AB', repeat=k)}
    outputs = carries(3 * k, 2 * k)
    lo = ceil(F(u * min(inputs.values()) - d * max(outputs), P - Q))
    hi = floor(F(u * max(inputs.values()) - d * min(outputs), P - Q))
    edges = {c: {} for c in inputs}
    for c, ci in inputs.items():
        for co in outputs:
            res = (u * ci - d * co) * pow(P, -1, Q) % Q
            for h in range(lo + (res - lo) % Q, hi + 1, Q):
                hp = (P * h + d * co - u * ci) // Q
                if lo <= hp <= hi:
                    edges[c].setdefault(h, set()).add(hp)
    live = set(range(lo, hi + 1))
    while True:
        nl = {h for h in live if any((hp in live for c in inputs for hp in edges[c].get(h, ())))}
        if nl == live:
            break
        live = nl
    return (live, edges)

def decide(live, edges, cap):
    start = frozenset(live)
    seen = {start}
    todo = deque([(start, '')])
    while todo and len(seen) <= cap:
        S, w = todo.popleft()
        for c in edges:
            sp = frozenset((hp for h in S for hp in edges[c].get(h, ()) if hp in live))
            if not sp:
                return ('dead', w + c, len(seen))
            if sp not in seen:
                seen.add(sp)
                todo.append((sp, w + c))
    return ('cap' if todo else 'universal', None, len(seen))
