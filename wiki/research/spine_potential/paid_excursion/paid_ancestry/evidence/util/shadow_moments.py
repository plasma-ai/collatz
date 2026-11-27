"""Exact finite cylinder moments, at most eight odd steps; no integer graph.

H_K counts all admitted live backward WORDS with <=K ones, plus the empty
word.  Haar averages are finite sums over 3**K residues.  They are not
automatically ordinary-integer averages of the infinite ancestry count.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from locations import OUT
rows = []
for k in range(1, 9):
    mod = 3 ** k
    values = [1] * mod
    words = []
    stack = [(1, 1, 0, 0, '')]
    while stack:
        p, q, b, o, w = stack.pop()
        for bit in (0, 1):
            oo = o + bit
            if oo > k:
                continue
            pp, qq, bb = (3 * p, 2 * q, 3 * b + q) if bit else (p, 2 * q, b)
            if pp <= qq:
                continue
            ww = w + str(bit)
            residue = bb * pow(qq, -1, pp) % pp
            for z in range(residue, mod, pp):
                values[z] += 1
            words.append((pp, qq, bb, oo, ww, residue))
            stack.append((pp, qq, bb, oo, ww))
    moments = [F(sum((v ** j for v in values)), mod) for j in range(1, 4)]
    if not F(1) + sum((F(1, p) for p, q, b, o, w, res in words), F(0)) == moments[0]:
        raise AssertionError('Exact obligation failed: F(1) + sum((F(1, p) for p, q, b, o, w, res in words), F(0)) == moments[0]')
    if not values[-1] == k + 1:
        raise AssertionError('Exact obligation failed: values[-1] == k + 1')
    conditionals = []
    for j in range(1, k + 1):
        vals = values[3 ** j - 1::3 ** j]
        conditionals.append(str(F(sum(vals), len(vals)) - j - 1))
    row = {'K': k, 'live_words': len(words), 'moments': list(map(str, moments)), 'max_H': max(values), 'shadow_H': values[-1], 'conditional_tail_means': conditionals}
    rows.append(row)
    print(k, len(words), 'moments', *[float(x) for x in moments], 'max', max(values), 'conditional', conditionals)
(OUT / 'shadow_moments.json').write_text(json.dumps(rows, indent=2) + '\n')
