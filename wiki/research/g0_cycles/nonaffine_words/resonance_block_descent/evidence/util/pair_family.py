from block_redistribution import need
"""First repair test: literal dyadic pair returns beyond the resonant lag class."""
from math import gcd
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import json
OUT = Path(__file__).resolve().parents[1] / 'output'

def source(h, B):
    E = B - h + 1
    w = ((1,) * (h - 1) + (E,)) * 4 + (1,) * (h - 1) + (E + 4,)
    a, b = (3 ** h, 2 ** B)
    C = (a - 2 ** h) * sum((a ** (4 - i) * b ** i for i in range(5)))
    D = 2 ** sum(w) - 3 ** len(w)
    g = gcd(D, C)
    d = D // g
    x = C // g
    X = []
    for e in w:
        X.append(x)
        q, r = divmod(3 * x + d, 2 ** e)
        need(not r and q % 2, 'exact arithmetic check')
        x = q
    need(x == X[0], 'exact arithmetic check')
    return (w, d, X)

def step(x, d):
    y = 3 * x + d
    e = (y & -y).bit_length() - 1
    return (y >> e, e)

def test(h, B, limit=12000):
    w, d, X = source(h, B)
    K = len(w)
    M = max(X)
    phases = sorted({a * h + b for a in range(5) for b in (0, h - 1)})
    seeds = {}
    for i in phases:
        for j in phases:
            if i == j:
                continue
            for r in range(5):
                for sign in (1, -1):
                    z = abs(2 ** r * X[i] + sign * X[j])
                    if not z:
                        continue
                    z >>= (z & -z).bit_length() - 1
                    seeds.setdefault(z, (i, j, r, sign))
    stats = Counter()
    witness = None
    closed_cache = {}
    for z, labels in seeds.items():
        path = []
        pos = {}
        x = z
        target = None
        while len(path) < limit and x not in pos and (x not in closed_cache):
            pos[x] = len(path)
            path.append(x)
            x, _ = step(x, d)
        if x in closed_cache:
            target = closed_cache[x]
        elif x in pos:
            cycle = path[pos[x]:]
            mm = min(cycle)
            i = cycle.index(mm)
            cycle = cycle[i:] + cycle[:i]
            target = tuple(cycle)
        if target is None:
            stats['unclosed_at_cap'] += 1
            continue
        for y in path:
            closed_cache[y] = target
        stats['closed'] += 1
        useful = len(target) > 1 and (len(target), max(target)) < (K, M)
        stats['nonconstant_rank_drop'] += useful
        stats['scaled_fixed'] += len(target) == 1 and target[0] == d
        if useful and witness is None:
            x = z
            transient = []
            while x != target[0]:
                transient.append(x)
                x, _ = step(x, d)
            tw = [step(x, d)[1] for x in target]
            need(all((step(x, d)[0] == target[(j + 1) % len(target)] for j, x in enumerate(target))), 'exact arithmetic check')
            witness = dict(labels=labels, seed=str(z), transient_length=len(transient), source_K=K, target_K=len(target), source_M=str(M), target_M=str(max(target)), target_word=tw, forcing=str(d), target_min_over_forcing=str(F(min(target), d)))
        if len(closed_cache) > 1000000:
            closed_cache.clear()
    return dict(h=h, B=B, source_K=K, source_A=sum(w), source_min_over_forcing=str(F(min(X), d)), seeds=len(seeds), limit=limit, stats=stats, witness=witness)
out = []
for h, B in ((3, 5), (11, 17), (121, 191)):
    r = test(h, B)
    out.append(r)
    print(h, B, r['stats'], 'witness', None if r['witness'] is None else r['witness']['labels'], flush=True)
(OUT / 'pair_family.json').write_text(json.dumps(out, indent=2) + '\n')
