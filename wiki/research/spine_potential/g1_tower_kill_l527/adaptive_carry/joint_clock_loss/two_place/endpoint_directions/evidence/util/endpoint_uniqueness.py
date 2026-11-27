"""Exact finite first test for the determinant/height-shell uniqueness lemma."""
from checks import require
from fractions import Fraction as F
from itertools import product
import json
import math
from endpoint_centers import LOCAL, H, val
rows = []
total = 0
for m, delta0, w, s in product([1, 5, 13], [F(-5, 8), F(7, 16), F(-23, 2)], range(1, 7), range(4)):
    mod = (1 << s) * 3 ** w
    shells = {}
    for d in range(1, 49):
        if val(d, 2) != s:
            continue
        for u in range(-48, 49):
            if math.gcd(u, d) != 1 or (m * d + u) % 3 ** w:
                continue
            h = max(abs(u), d)
            error = abs(u - delta0 * d)
            theta = F(h, mod) * error
            total += 1
            if theta >= F(1, 4):
                continue
            shell = h.bit_length() - 1
            shells.setdefault(shell, []).append((u, d, theta))
    require(all((len(v) <= 1 for v in shells.values())), 'endpoint_uniqueness: all((len(v) <= 1 for v in shells.values()))')
    if shells:
        rows.append(dict(m=m, delta0=str(delta0), w=w, s=s, candidates={str(k): [(u, d, str(theta)) for u, d, theta in v] for k, v in shells.items()}))
result = dict(tested_lattice_vectors=total, nonempty_parameter_cells=len(rows), rows=rows)
(LOCAL / 'endpoint_uniqueness.json').write_text(json.dumps(result, indent=2) + '\n')
print('lattice vectors', total, 'nonempty cells', len(rows), 'all shells at most one')
