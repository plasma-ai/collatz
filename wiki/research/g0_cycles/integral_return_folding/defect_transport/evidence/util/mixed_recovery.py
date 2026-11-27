"""Exploratory deeper first tests; no universal assertion."""
from checks import require
from defect_transport import data, reset, P, Q, J, literal, cylinder
from fractions import Fraction as F
from random import Random
import json
hits = []
for r in range(9):
    for s in range(1, 501):
        t = reset(Q * s, r)
        if t:
            hits.append((r, 'Q' * s, t))
print('pure_Q_hits', len(hits), flush=True)
rng = Random(591308)
attempts = 0
for _ in range(5000):
    length = rng.randrange(13, 121)
    name = 'Q' + ''.join((rng.choice('PPPPPPQQQQ') for _ in range(length - 1)))
    w = sum((P if c == 'P' else Q for c in name), ())
    for r in range(9):
        attempts += 1
        t = reset(w, r)
        if t:
            prefix = P + J + P + Q + P * r
            target_prefix = (1, 1, 2, 5, 3, 3 * r + 3)
            before = sum((e >= 2 for e in prefix + w))
            after = sum((e >= 2 for e in target_prefix + t))
            hits.append((r, name, t, before - after))
print(json.dumps({'attempts': attempts, 'hits': len(hits), 'shortest': sorted(hits, key=lambda x: len(x[1]))[:10]}, indent=2))
