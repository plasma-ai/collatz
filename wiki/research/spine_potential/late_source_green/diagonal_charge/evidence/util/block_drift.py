"""First test of bounded-generation contraction of actual complete bands.

The operator is linear on diagonal energies, not on merged amplitudes.
All states are exact Python integers. Fractional energies are diagnostic
floats; every original band is complete and the core cycle is retained.
"""
from collections import defaultdict
from math import log2
import json
from progression import window, v3

def run(K):
    e = {m: 2.0 ** (1.4 * v3(m + 1) - 1.75 * log2(m + 1)) for m in range(1 << K, 2 << K)}
    rows = []
    first_core = None
    for g in range(300):
        core = max(e) <= 2
        if core and first_core is None:
            first_core = g
        rows.append(dict(g=g, mass=sum(e.values()), states=len(e), largest=max(e), core_mass=sum((a for x, a in e.items() if x < 256))))
        if first_core is not None and g >= first_core + 20:
            break
        f = defaultdict(float)
        for x, a in e.items():
            y, h, o = window(x)
            f[y] += a * 2.0 ** (0.35 * (o * log2(3) - h))
        e = dict(f)
    else:
        raise RuntimeError(('not in core, no successful omitted tail', K))
    maxima = {}
    for length in (2, 4, 8, 16):
        vals = [(rows[g + length]['mass'] / row['mass'], g) for g, row in enumerate(rows[:-length])]
        ratio, g = max(vals)
        maxima[length] = dict(ratio=ratio, g=g, from_row=rows[g], to_row=rows[g + length])
    print(json.dumps(dict(test='actual_band_block_drift', K=K, first_core=first_core, maxima=maxima, rows=rows)), flush=True)
if __name__ == '__main__':
    for K in range(2, 19):
        run(K)
