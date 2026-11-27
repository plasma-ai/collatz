"""Exact actual-source deep-pd relation search; finite examples only."""
from fractions import Fraction as Q
from functools import lru_cache
from math import lcm
from pathlib import Path
import json
import time
from sympy import factorint
from .pd_dependency_search import orbit, v2
OUT = Path(__file__).resolve().parents[1] / 'output'

@lru_cache(None)
def factors(n):
    return {int(p): int(e) for p, e in factorint(n).items()}

def subtract(row, source, q):
    for p, e in source.items():
        row[p] = row.get(p, Q(0)) - q * e
        if row[p] == 0:
            del row[p]

class CertifiedRank:

    def __init__(self):
        self.basis = {}

    def add(self, vector, k):
        row = {p: Q(e) for p, e in vector.items() if e}
        relation = {k: Q(1)}
        for p in sorted(self.basis):
            if p in row:
                v, r = self.basis[p]
                q = row[p]
                subtract(row, v, q)
                subtract(relation, r, q)
        if not row:
            return relation
        p = min(row)
        q = row[p]
        self.basis[p] = ({f: e / q for f, e in row.items()}, {f: e / q for f, e in relation.items()})
        return None

def case(n):
    xs, cycle = orbit(n)
    require(cycle is not None, 'exact mathematical obligation')
    ds = [v2(x + 1) for x in xs]
    scores = [3 * d - 2 * t for t, d in enumerate(ds)]
    suffix, best = ([None] * len(xs), -10 ** 9)
    for t in range(len(xs) - 1, -1, -1):
        best = max(best, scores[t])
        suffix[t] = best
    starts = [0] + [t + 1 for t in range(len(xs) - 1) if xs[t] % 2 == 0]
    fac0 = factors(n + 1)
    rank = CertifiedRank()
    cols = [{0: 1, 2: -1, 3: 1}]
    rank.add(cols[0], 0)
    found, dependent = ([], 0)
    for j, t in enumerate(starts[1:], 1):
        fac = factors(xs[t] + 1)
        col = {p: fac.get(p, 0) - fac0.get(p, 0) for p in fac.keys() | fac0.keys()}
        col[0] = t
        cols.append(col)
        rel = rank.add(col, j)
        if rel is None:
            continue
        dependent += 1
        check = {}
        for k, q in rel.items():
            subtract(check, cols[k], q)
        require(not check and rel[j] == 1, 'exact mathematical obligation')
        if t < cycle and ds[t] >= 4 and (scores[t] == suffix[t]):
            m = lcm(*(q.denominator for q in rel.values()))
            found.append(dict(n=str(n), time=t, head=str(xs[t] + 1), depth=ds[t], head_index=j, order_divides=m, relation={k: str(q) for k, q in rel.items()}, relation_heads={k: dict(time=starts[k], value=str(xs[starts[k]] + 1)) for k in rel if k != 0}, source_value=str(n + 1), N=len(xs), cycle_start=cycle, global_pd=True, score=scores[t], future_max=suffix[t]))
    return (found, dict(n=str(n), N=len(xs), heads=len(starts), rank=len(rank.basis), dependent=dependent))

def main():
    seeds = [27, 41, 97, 703, 871, 6171, 77031, 837799, 63728127, 670617279, 9780657630]
    seeds += [2 ** u - 1 for u in range(4, 41)]
    seeds += [2 ** u * 3 ** v - 1 for u in range(1, 21) for v in range(1, 13)]
    out, summaries = ([], [])
    start = time.monotonic()
    for j, n in enumerate(dict.fromkeys(seeds)):
        found, summary = case(n)
        out += found
        summaries.append(summary)
        if found:
            print('found', n, [(r['time'], r['depth'], r['order_divides']) for r in found], flush=True)
        if j % 20 == 0:
            print('progress', j + 1, 'seconds', round(time.monotonic() - start, 2), flush=True)
    (OUT / 'pd_full_search.json').write_text(json.dumps(dict(cases=summaries, candidates=out), indent=2) + '\n')
    print('done', len(summaries), 'candidates', len(out), flush=True)
if __name__ == '__main__':
    main()

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
