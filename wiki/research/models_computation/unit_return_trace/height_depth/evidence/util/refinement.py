"""Exact source-height refinement, including intermediate upper exits."""
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)

def path(n, k):
    edges = []
    A = 0
    for _ in range(k):
        t = 3 * n + 1
        a = (t & -t).bit_length() - 1
        nxt = t >> a
        edges.append([n, a, nxt])
        A += a
        n = nxt
    return (n, F(6 ** k, 3 ** A), edges)
results = []
for B in (255, 1023, 4095, 16383):
    ell, k = (2, 4)
    direct = defaultdict(F)
    K = defaultdict(F)
    witness = None
    for n in range(1, 2 * B + 2, 2):
        y, w, es = path(n, ell + k)
        direct[y] += w
        z, w1, prefix = path(n, ell)
        K[z] += w1
        if z > B and 1 < y <= B and (witness is None):
            witness = dict(source=n, intermediate=z, endpoint=y, full_edges=es, density_weight=str(w), actual_maximum_height=max([n] + [e[2] for e in es]))
    inside, outside = (defaultdict(F), defaultdict(F))
    for z, w1 in K.items():
        y, w2, _ = path(z, k)
        (inside if z <= B else outside)[y] += w1 * w2
    require(set(direct) == set(inside) | set(outside), 'failed check at source line 43')
    require(all((direct[y] == inside[y] + outside[y] for y in direct)), 'failed check at source line 44')
    require(witness is not None, 'failed check at source line 45')
    require(outside[witness['endpoint']] > 0, 'failed check at source line 46')
    rows = {str(y): dict(total=str(direct[y]), lower=str(inside[y]), upper=str(outside[y])) for y in (19, 25, 31, 1025, 1027, 3077, witness['endpoint'])}
    results.append(dict(B=B, ell=ell, k=k, evaluated_targets=len(direct), selected_coefficients=rows, upper_return_witness=witness))
    print('Exact refinement and positive upper return:', B, witness, flush=True)
L = 512
B = 2 ** L - 1
n = 2 * B + 1
v = n
for j in range(L):
    require(v == 3 ** j * 2 ** (L + 1 - j) - 1, 'failed check at source line 60')
    t = 3 * v + 1
    require(t % 4 == 2, 'failed check at source line 62')
    v = t // 2
require(v == 2 * 3 ** L - 1 and v > B, 'failed check at source line 64')
out = dict(refinements=results, containment_counterexample=dict(L=L, B=str(B), source=str(n), final=str(v), all_valuations_one=True, source_ladder_index=L - 8, scope='Refutes local source containment; does not refute the fixed-target ladder condition.'))
(BASE / 'refinement.json').write_text(json.dumps(out, indent=2))
