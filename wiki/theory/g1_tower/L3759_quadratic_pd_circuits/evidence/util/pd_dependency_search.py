"""Find actual globally-pd smooth heads with proved old-lattice dependence.

Every source is run to a repeated state before a global pd certificate is
issued. The finite search is discovery, not an H1 existence claim.
"""
from itertools import combinations
from math import gcd
from pathlib import Path
import json
OUT = Path(__file__).resolve().parents[1] / 'output'

def v2(x):
    return (x & -x).bit_length() - 1

def smooth(v):
    b = v2(v)
    v >>= b
    d = 0
    while v % 3 == 0:
        d += 1
        v //= 3
    return (b, d) if v == 1 else None

def det(a, b, c):
    return a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])

def index(cols):
    g = 0
    for a, b, c in combinations(cols, 3):
        g = gcd(g, abs(det(a, b, c)))
    return g

def orbit(n, cap=2500):
    xs, seen = ([], {})
    x = n
    while x not in seen and len(xs) < cap:
        seen[x] = len(xs)
        xs.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return (xs, seen.get(x))

def search():
    candidates = []
    sources = 0
    closed = 0
    for u in range(1, 21):
        for v in range(0, 13):
            n = 2 ** u * 3 ** v - 1
            xs, cycle_start = orbit(n)
            sources += 1
            if cycle_start is None:
                continue
            closed += 1
            ds = [v2(x + 1) for x in xs]
            scores = [3 * d - 2 * t for t, d in enumerate(ds)]
            suffix = [0] * len(xs)
            best = -10 ** 9
            for t in range(len(xs) - 1, -1, -1):
                best = max(best, scores[t])
                suffix[t] = best
            starts = [0] + [t + 1 for t in range(len(xs) - 1) if xs[t] % 2 == 0]
            cols = [(1, -1, 1)]
            previous = []
            for t in starts:
                s = smooth(xs[t] + 1)
                if s is None:
                    continue
                col = (t, s[0] - u, s[1] - v)
                old_index = index(cols)
                if 0 < t < cycle_start and old_index and (ds[t] >= 4) and (scores[t] == suffix[t]):
                    new_index = index(cols + [col])
                    require(old_index % new_index == 0, 'exact mathematical obligation')
                    order = old_index // new_index
                    candidates.append(dict(n=str(n), initial_u=u, initial_v=v, time=t, head=str(xs[t] + 1), depth=ds[t], smooth_subgroup_order=order, old_index=old_index, old_generators=cols.copy(), target=col, previous_smooth_heads=previous.copy(), N=len(xs), cycle_start=cycle_start, score=scores[t], future_max=suffix[t]))
                cols.append(col)
                previous.append(dict(time=t, value=str(xs[t] + 1), exponents=s))
    candidates.sort(key=lambda r: (-r['depth'], r['smooth_subgroup_order'], r['time'], int(r['n'])))
    out = dict(sources=sources, sources_with_detected_cycle=closed, candidates=candidates)
    (OUT / 'pd_dependency_search.json').write_text(json.dumps(out, indent=2) + '\n')
    print('sources', sources, 'cycles', closed, 'candidates', len(candidates))
    for row in candidates[:16]:
        print({k: row[k] for k in ('n', 'time', 'head', 'depth', 'smooth_subgroup_order', 'N')})
if __name__ == '__main__':
    search()

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
