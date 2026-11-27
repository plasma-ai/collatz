from checks import require
'Stress the unresolved narrow-height, two-region original forms.'
from collections import Counter
import json
import math
from pathlib import Path
import random
import gmpy2 as g
import forms as p

def narrow_samples(s):
    rng = random.Random(4481)
    peak = 4 * s['mc']
    desc = [i for i in range(peak + 1, s['K'] - 2)]
    climb_by_h = {}
    for i in range(1, peak - 2):
        climb_by_h.setdefault(s['h'][i], []).append(i)
    pq = [(a, b) for a in range(-3, 4) for b in range(1, 4) if a and math.gcd(a, b) == 1]
    stats = {k: dict(count=0, zero=0, strict=0, min_real=1e+99, max_v2=0, max_v3=0, minority_unit3=0, minority_unit3_checks=0) for k in ['triangles', 'bounded']}
    for _ in range(20000):
        j = rng.choice(desc)
        hh = s['h'][j]
        window = [i for h in range(hh - 10, hh + 11) for i in climb_by_h.get(h, [])]
        i, k = rng.sample(window, 2)
        tri = p.canonical(s, [i, j, k])
        choices = [(u, t) for t in tri for u in s['byh'][s['h'][t]] if u != t]
        pair = rng.choice(choices)
        a, b = rng.choice(pq)
        bounded, gg = p.bounded(tri, pair, a, b)
        for name, vec in [('triangles', tri), ('bounded', bounded)]:
            row = p.observe(s, vec)
            st = stats[name]
            st['count'] += 1
            if row['zero']:
                st['zero'] += 1
                st['zero_witness'] = row
                continue
            st['strict'] += row['strict']
            if row['real_margin'] < st['min_real']:
                st['min_real'] = row['real_margin']
                st['real_witness'] = row
            st['max_v2'] = max(st['max_v2'], row['v2'])
            st['max_v3'] = max(st['max_v3'], row['v3'])
            if name == 'triangles' and tri[j] and tri[j] % 3:
                require(row['v3'] == 0, "exact check: row['v3'] == 0")
                st['minority_unit3'] += 1
                st['minority_unit3_checks'] += 1
    out = dict(K=s['K'], E=s['E'], seed=1, samples=stats)
    return out
