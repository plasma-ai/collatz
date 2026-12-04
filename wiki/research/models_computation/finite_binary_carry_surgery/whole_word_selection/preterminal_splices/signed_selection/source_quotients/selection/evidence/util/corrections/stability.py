"""Complete adjacent-exchange distances in four fixed word types."""
from .word_arithmetic import *
from collections import deque, Counter
from pathlib import Path
import json

def table(p, k):
    D = 2 ** p - 3 ** k
    start = canon(christoffel(p, k))
    dist = {start: 0}
    queue = deque([start])
    while queue:
        s = queue.popleft()
        w = w_(s)
        for j in range(p):
            l = (j + 1) % p
            if w[j] == w[l]:
                continue
            v = w.copy()
            v[j], v[l] = (v[l], v[j])
            key = canon(v)
            if key not in dist:
                dist[key] = dist[s] + 1
                queue.append(key)
    rows = []
    rho = sum((3 ** (k - 1 - j) * 2 ** ((j * p + k - 1) // k) for j in range(k)))
    for s, h in sorted(dist.items()):
        w = w_(s)
        S = data(w)[1]
        g = gcd(S, D)
        if g == 1:
            continue
        xs = phases(w)
        oddmax = max((x for x, e in zip(xs, w) if e))
        if not (oddmax * D).denominator == 1:
            raise RuntimeError('(oddmax * D).denominator == 1')
        rows.append({'word': s, 'gcd': g, 'conductor': D // g, 'distance': h, 'max': str(max(xs)), 'actual_max_odd_slack': int(oddmax * D) - rho})
    return {'type': (p, k), 'D': D, 'balanced': start, 'necklaces': len(dist), 'nontrivial_fiber_rows': rows}
