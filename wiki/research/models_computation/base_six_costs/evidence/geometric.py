"""The complete suffix-potential inequalities, with no solver calls."""
from collections import Counter
from pathlib import Path
import sys

WIKI = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(WIKI/'theory/models_computation/L9490_base_six_cost_census/evidence'))
from util.radix import product


def problem(dt, lam, mult=3, offset=1, units=True):
    states, edges, terminals, good = product(dt, multiplier=mult, offset=offset, units=units)
    nw = 7 * len(dt)
    ids = {s: nw + i for i, s in enumerate(sorted(good))}
    rows, rhs = ([{j: -1} for j in range(nw)], [0] * nw)

    def add(ts, bound):
        row = Counter()
        for j, a in ts:
            row[j] += a
        rows.append({j: a for j, a in row.items() if a})
        rhs.append(bound)
    add([(ids[0], 1)], 0)
    add([(ids[0], -1)], 0)
    for s, t, ts, b, d in edges:
        margin = b & 1 if s == 0 else 0
        add([(ids[s], 1), (ids[t], -lam)] + [(j, -a) for j, a in ts], -margin)
    for s, ts, strict in terminals:
        add([(ids[s], 1)] + [(j, -a) for j, a in ts], 0)
    return (rows, rhs, nw + len(good), (states, edges, terminals, good))
