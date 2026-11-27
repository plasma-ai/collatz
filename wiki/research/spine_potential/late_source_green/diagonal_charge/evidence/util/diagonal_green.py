"""Complete original-price diagonal Green tests, with explicit cycle payment.

The integer orbits and fractions for multipliers are exact; reported real
norms use floats. No horizon-truncated result is called a complete future.
The positive centered-excess budget tests the proposed Cramer telescope.
"""
from collections import defaultdict
from fractions import Fraction
from math import log2
import json
from progression import window, v3, walk
P = 7 / 5
S = 1 / 4
SIGMA = P * S
PHI = (0.5 ** SIGMA + 1.5 ** SIGMA) / 2

def run(sources, label, core_height=8):
    diagonal = 0.0
    exterior = 0.0
    initial = 0.0
    max_entry = 0
    rows = defaultdict(lambda: [0.0] * 5)
    for x in sources:
        w = (2.0 ** v3(x + 1) / (x + 1) ** 1.25) ** P
        initial += w
        z = x
        for g in range(1000):
            if z in (1, 2):
                factor = (1 + (1.5 if z == 1 else 0.5) ** SIGMA) / (1 - (3 / 4) ** SIGMA)
                diagonal += w * factor
                max_entry = max(max_entry, g)
                break
            y, h, o = window(z)
            lam = (3.0 ** o / 2.0 ** h) ** SIGMA
            diagonal += w
            if h >= core_height:
                exterior += w
                row = rows[g]
                row[0] += w
                row[1] += w * lam
                row[2] += w * PHI ** h
                row[3] += w * max(0.0, lam - PHI ** h)
            w *= lam
            z = y
        else:
            raise RuntimeError(('unpaid future', x, z))
    pos_after_grouping = sum((max(0, r[1] - r[2]) for r in rows.values()))
    atomwise_positive = sum((r[3] for r in rows.values()))
    print(json.dumps(dict(test='complete_diagonal', source=label, sigma=SIGMA, initial=initial, full=diagonal, full_over_seed=diagonal / initial, exterior=exterior, max_core_entry_generation=max_entry, positive_generation_excess=pos_after_grouping, atomwise_positive_excess=atomwise_positive, generation_rows=[dict(g=g, mass=r[0], actual=r[1], flat=r[2], ratio=r[1] / r[2], atom_positive=r[3]) for g, r in sorted(rows.items())])), flush=True)

def exact_two_window_collisions():
    examples = []
    for K in range(2, 13):
        fibres = defaultdict(list)
        for m in range(1 << K, 2 << K):
            y, h, o = window(m)
            fibres[y].append(m)
        arg = max(fibres, key=lambda y: len(fibres[y]))
        y2, h, o = window(arg)
        examples.append(dict(K=K, first_image=arg, multiplicity=len(fibres[arg]), sources=fibres[arg][:20], second_height=h, second_odds=o, second_image=y2))
    print(json.dumps(dict(test='source_multiplicity', rows=examples)))
if __name__ == '__main__':
    run([13, 20, 27, 31, 2047, 63728127], 'required_controls')
    for K in (8, 12, 16):
        run(range(1 << K, 2 << K), 'B_' + str(K))
    exact_two_window_collisions()
