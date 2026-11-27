"""Test changed initial states, not only H recovery, on j=1."""
from checks import require
from defect_transport import P, J, Q, data, decode
from fractions import Fraction as F
from itertools import product
import json
qtargets = [(1, 1, 3), (1, 2, 2), (1, 3, 1), (2, 1, 2), (2, 2, 1), (3, 1, 1)]
states = []
for pt in (P, J):
    np = data(pt)[2]
    for qt in qtargets:
        nq = data(qt)[2]
        slope = F(nq + 5 * np, 48)
        offset = 5 * slope - np
        states.append((slope, offset, pt, qt))
summary = [{'map': [str(h[0]), str(h[1])], 'normal_Q_saving': 2 - sum((e >= 2 for e in h[3])), 'hits': 0, 'first_positive': None} for h in states]
attempts = 0
for count in range(13):
    for bits in product((P, Q), repeat=count):
        w = P + J + P + Q + sum(bits, ())
        k, a, n, d = data(w)
        exits = sum((e >= 2 for e in w))
        for ix, (slope, offset, _, _) in enumerate(states):
            attempts += 1
            nt = slope * n + offset * d
            if nt.denominator != 1:
                continue
            t = decode(int(nt), k, a)
            if t is None or sum((e >= 2 for e in t)) >= exits:
                continue
            summary[ix]['hits'] += 1
            if d > 0 and summary[ix]['first_positive'] is None:
                summary[ix]['first_positive'] = {'following': ''.join(('P' if b == P else 'Q' for b in bits)), 'target': t, 'K': k, 'A': a, 'loss': exits - sum((e >= 2 for e in t))}
print(json.dumps({'attempts': attempts, 'states': summary}, indent=2))
