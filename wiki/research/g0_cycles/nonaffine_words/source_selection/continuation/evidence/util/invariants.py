"""Integer-only window-domain and pair-transport checks for seed 11."""

import json
import math
from common import HERE, ASSETS, load, need, numerators, strip

w = load(ASSETS / 'dip_11.json')
K, A = (len(w), sum(w))
D, cs = numerators(w)
P = 0
hs = []
for i, a in enumerate(w):
    hs.append(K * P - A * i)
    P += a
height_range = max(hs) - min(hs)
need(height_range > 51 * K, 'height_range > 51 * K')
need(
    height_range * 3**K + 4 * K * D < 52 * K * 3**K,
    'height_range * 3 ** K + 4 * K * D < 52 * K * 3 ** K',
)
need(K * 3**K > 3 * D * 2**28, 'K * 3 ** K > 3 * D * 2 ** 28')
need(K * 2**A < 3 * D * 2**29, 'K * 2 ** A < 3 * D * 2 ** 29')
ww = bytes(w) * 2
need(
    len({ww[i : i + 32] for i in range(K)}) == K,
    'len({ww[i:i + 32] for i in range(K)}) == K',
)
need(
    math.gcd(K, A) == 1 and K % 2 and (math.gcd(D, cs[0]) == 1),
    'math.gcd(K, A) == 1 and K % 2 and (math.gcd(D, cs[0]) == 1)',
)
need(min(cs) // D == 376867, 'min(cs) // D == 376867')
rows = json.loads((HERE / 'repairs.json').read_text())['pairs']
pairs = {tuple(sorted(r['phases'])) for r in rows}
classes = {}
for i, j in pairs:
    core, vals = strip(cs[i] - cs[j])
    need(core < D, 'core < D')
    classes.setdefault(core, []).append((i, j))
need(len(classes) == 2, 'len(classes) == 2')
links = []
for i, j in pairs:
    if w[i] == w[j]:
        nxt = tuple(sorted(((i + 1) % K, (j + 1) % K)))
        need(nxt in pairs, 'nxt in pairs')
        need(
            strip(cs[i] - cs[j])[0] == strip(cs[nxt[0]] - cs[nxt[1]])[0],
            'strip(cs[i] - cs[j])[0] == strip(cs[nxt[0]] - cs[nxt[1]])[0]',
        )
        links.append(((i, j), nxt))
parent = {p: p for p in pairs}


def find(p):
    while parent[p] != p:
        p = parent[p]
    return p


for p, q in links:
    parent[find(p)] = find(q)
need(len({find(p) for p in pairs}) == 2, 'len({find(p) for p in pairs}) == 2')
result = dict(
    K=K,
    A=A,
    ordinary_minimum_floor=min(cs) // D,
    Omega_bounds=[51, 52],
    log_height_bounds=[28, 29],
    sufficient_L_bounds=[65, 132],
    injective_length=32,
    pairs=len(pairs),
    exact_core_classes=2,
    transport_component_sizes=sorted(map(len, classes.values())),
)
(HERE / 'invariants.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result))
