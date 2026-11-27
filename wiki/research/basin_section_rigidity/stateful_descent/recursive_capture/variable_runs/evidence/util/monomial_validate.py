"""Finite counterexample search for the complete unbounded-t compiler."""
from paths import OUT, ASSETS
import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
base = OUT
from heads import heads

def check(ok, detail):
    if not ok:
        raise RuntimeError(detail)
tables = {d: json.loads((base / f'monomial_table_{d}.json').read_text()) for d in range(-8, 0)}

def compiled(d, t):
    return {r['C'] + 'o' * (t - r['t']) for r in tables[d]['families'] if t >= r['t']}
checked = 0
for d in tables:
    for t in range(161):
        z = -F(3) ** t * F(2) ** (d - t - 2)
        exact = {H for a, b, H in heads(z, -2) if 2 * b - 3 * a + t + 2 * d - 4 < 0}
        check(exact == compiled(d, t), ('monomial decoder comparison', d, t, exact, compiled(d, t)))
        checked += 1
targets = defaultdict(list)
expected = {}
cap = 16
for d in tables:
    for t in range(max(0, cap + d - 4)):
        z = -F(3) ** t * F(2) ** (d - t - 2)
        targets[z].append((d, t))
        expected[d, t] = set()
stack = [('', 0, 0, F(-2))]
words = 0
while stack:
    W, a, b, z = stack.pop()
    words += 1
    for d, t in targets.get(z, []):
        if 2 * b - 3 * a + t + 2 * d - 4 < 0:
            expected[d, t].add(W)
    if b + 1 <= cap:
        stack.append((W + 'o', a + 1, b + 1, 3 * z / 2))
    if b + 2 <= cap:
        stack.append((W + 'p', a, b + 2, (z + 1) / 4))
        if W != 'o':
            stack.append((W + 'u', a + 1, b + 2, (3 * z + 1) / 4))
for (d, t), exact in expected.items():
    check(exact == compiled(d, t), ('monomial direct-word comparison', d, t, exact, compiled(d, t)))
out = dict(decoder_queries=checked, direct_word_queries=len(expected), direct_words=words, binary_cap=cap, complete_parameter='t>=0, by the positive-offset recursion proof')
(base / 'monomial_validate.json').write_text(json.dumps(out, indent=1))
print(json.dumps(out))
