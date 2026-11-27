"""First test of the empirical-measure repair at both 2 and 3.

This uses a formal H1 word, not a positive integer orbit. Its 2-adic
coordinate is fixed by future parity and its 3-adic coordinate by the
complete past. The limiting three atoms have an explicit block proof.
"""
from exact_checks import require
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
from first_tests import source

def burst(blocks):
    w = []
    stats = []
    for i in range(blocks):
        d = 16 + i
        root = isqrt(d)
        if root * root < d:
            root += 1
        b = (3 * (d + 1) - root - 2) // 4
        clearance = 3 * (d + 1) - 2 - 4 * b
        require(root <= clearance <= root + 3, 'root <= clearance <= root + 3')
        w += [1] * d + [0] + [1, 0] * b
        stats.append((d, b, clearance))
    return (w, stats)

def run(blocks, V):
    w, stats = burst(blocks)
    q2, q3 = (2 ** V, 3 ** V)
    inv2 = pow(2, -1, q3)
    state3 = 0
    odds = 0
    counts = Counter()
    first = 0
    for t, bit in enumerate(w[:-V + 1]):
        if odds >= V:
            state2 = source(w[t:t + V])
            counts[state2, state3] += 1
        else:
            first = t + 1
        state3 = (3 * state3 + 1 if bit else state3) * inv2 % q3
        odds += bit
    total = sum(counts.values())
    atoms = [(q2 - 1, q3 - 1), (1, 1), (2, 2)]
    atomcounts = [counts[a] for a in atoms]
    mass = [F(n, total) for n in atomcounts]
    deep = sum((d for d, b, c in stats))
    shallow = sum((2 * b for d, b, c in stats))
    bad = total - sum(atomcounts)
    require(bad <= 6 * V * blocks, 'bad <= 6 * V * blocks')
    row = dict(blocks=blocks, V=V, total=total, atoms=[list(a) for a in atoms], counts=atomcounts, masses=list(map(str, mass)), decimal_masses=list(map(float, mass)), outside_atoms=bad, boundary_bound=6 * V * blocks, deep_fraction=str(F(deep, len(w))), shallow_fraction=str(F(shallow, len(w))), discarded_initial=first)
    print(blocks, V, row['decimal_masses'], 'other', float(F(bad, total)), flush=True)
    return row
