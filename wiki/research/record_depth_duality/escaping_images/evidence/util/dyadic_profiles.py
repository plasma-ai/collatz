"""First tests of a dyadic rank-defect charge; all claims are finite.

Reconstruct complete native escaping forests, retaining every sibling.
delta_b(q) = max_m (N_{m+b}(2^q)-N_m(2^{q-1}))_+.
A uniform bounded Cesaro average of delta_b would supply logarithmic
depth by telescoping.  This script tests defects, never extrapolates.
"""
from .common import require
from pathlib import Path
import json
import sys
from .forest import forest, native

def count(ranks, m):
    return ranks[m] if m < len(ranks) else 0

def literal_audit(a, c, q, ranks):
    y = 1 << q
    escaping = set()
    maxexit = 0
    for source in range(1, y):
        x, seen = (source, set())
        while 0 < x < y and x not in seen:
            seen.add(x)
            x = native(a, c, x)
        if x >= y:
            escaping.add(source)
            maxexit = max(maxexit, len(seen))
    require(maxexit == len(ranks) - 1, 'certificate obligation')
    for m, n in enumerate(ranks):
        require(len(escaping) == n, (a, c, q, m, n, len(escaping)))
        escaping = {native(a, c, x) for x in escaping if native(a, c, x) < y}
    require(not escaping, 'certificate obligation')

def run(a, c, limit, bs=(8, 16, 24, 32, 64), observe=None):
    previous = [0]
    previous_forest = None
    cumulative = {b: 0 for b in bs}
    rows = []
    for q in range(1, limit + 1):
        current = forest(a, c, 1 << q)
        status, height, deepest, queue, ranks = current
        if q <= 10:
            literal_audit(a, c, q, ranks)
        defects = {}
        for b in bs:
            m = max(range(max(len(previous), len(ranks))), key=lambda m: count(ranks, m + b) - count(previous, m))
            delta = max(0, count(ranks, m + b) - count(previous, m))
            cumulative[b] += delta
            defects[b] = dict(delta=delta, m=m, large=count(ranks, m + b), small=count(previous, m), sum=cumulative[b])
        row = dict(a=a, c=c, q=q, N0=ranks[0], max_exit=len(ranks) - 1, defects=defects, terminal={str(b): count(ranks, b * q) for b in (2, 3, 4, 5, 6)}, ranks=ranks)
        rows.append(row)
        print(json.dumps({k: v for k, v in row.items() if k != 'ranks'}), flush=True)
        if observe is not None and previous_forest is not None:
            observe(q, a, c, previous_forest, current)
        previous_forest = current
        previous = ranks
        del status, height, deepest, queue
    return rows
