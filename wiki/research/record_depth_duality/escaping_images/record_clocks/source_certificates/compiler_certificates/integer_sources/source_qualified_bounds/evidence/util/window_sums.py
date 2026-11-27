"""First test: binary sliding-window sum comparisons.

Input and output obey e[t+a]-e[t]=eta[t+b]-eta[t].
The graph conserves sum(eta window)-sum(e window). Spectral values
are exploratory; a retained entropy lower bound is checked by exact
integer path counts in a separately specified component.
"""
from .check_support import need, output_path
from fractions import Fraction as F
import json
import numpy as np

def graph(a, b):
    ea = (1 << a) - 1
    edges = [[] for _ in range(1 << a + b)]
    charge = []
    for state in range(len(edges)):
        e = state & ea
        h = state >> a
        charge.append(h.bit_count() - e.bit_count())
        olde = e & 1
        oldh = h & 1
        for newe in (0, 1):
            newh = oldh + newe - olde
            if newh not in (0, 1):
                continue
            ne = e >> 1 | newe << a - 1
            nh = h >> 1 | newh << b - 1
            target = ne | nh << a
            need(nh.bit_count() - ne.bit_count() == charge[-1], 'nh.bit_count() - ne.bit_count() == charge[-1]')
            edges[state].append((target, newe, newh))
    return (edges, charge)

def growth(edges, selected):
    idx = {s: i for i, s in enumerate(selected)}
    starts = []
    targets = []
    for s in selected:
        for t, e, h in edges[s]:
            need(t in idx, 't in idx')
            starts.append(idx[s])
            targets.append(idx[t])
    starts = np.array(starts, dtype=np.int64)
    targets = np.array(targets, dtype=np.int64)
    x = np.ones(len(selected), dtype=float)
    rates = []
    for _ in range(500):
        y = np.bincount(starts, weights=x[targets], minlength=len(x))
        scale = float(max(y))
        x = y / scale
        rates.append(scale)
    return sum(rates[-100:]) / 100

def main():
    rows = []
    r = F(9, 8)
    for a in range(1, 7):
        for b in range(a + 1, 9):
            if a + b > 13:
                continue
            edges, charges = graph(a, b)
            vals = []
            for C in range(-a, b + 1):
                states = [s for s, c in enumerate(charges) if c == C]
                vals.append((growth(edges, states), C, len(states)))
            top = max(vals)
            row = dict(a=a, b=b, slope=str((r ** a - 1) / (r ** b - 1)), top=top, components=vals)
            rows.append(row)
    with open(output_path(__file__), 'w') as stream:
        json.dump(rows, stream, indent=2)
