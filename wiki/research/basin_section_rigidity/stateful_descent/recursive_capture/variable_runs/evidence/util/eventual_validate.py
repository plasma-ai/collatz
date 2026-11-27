"""Cross-check the all-k head compiler against two finite constructions."""
from paths import OUT, ASSETS
import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
base = OUT
from heads import heads, forward_rational
from core import counts

def check(condition, detail):
    if not condition:
        raise RuntimeError(detail)
Bs = ['p', 'u', 'uu', 'uop', 'uou', 'uoop', 'uoou', 'uoppu']
reports = {B: json.loads((base / f'eventual_heads_{B}.json').read_text()) for B in Bs}

def compiled(B, k):
    got = set()
    for row in reports[B]['families']:
        if k < row['k_min']:
            continue
        js = row['fixed_js'] + [k + v for v in row['relative_js']]
        previous = 0
        pieces = []
        for j, ch in zip(js, row['pattern']):
            pieces += ['o' * (j - previous), ch]
            previous = j
        pieces.append('o' * (k + row['gamma'] - previous))
        H = ''.join(pieces)
        if not H.startswith('ou'):
            got.add(H)
    got.update((row['head'] for row in reports[B]['finite_paying_heads'] if row['k'] == k))
    return got
checked = 0
for B in Bs:
    ab, bb = counts(B)
    for k in range(1, 257):
        z = forward_rational('p' + 'o' * k + B, -2)
        exact = {H for a, b, H in heads(z, -2) if 2 * b - 3 * a < 2 * (k + bb + 2) - 3 * (k + ab)}
        check(exact == compiled(B, k), ('fixed-count decoder comparison', B, k, exact, compiled(B, k)))
        checked += 1
cap = 16
targets = defaultdict(list)
expected = {}
for B in Bs:
    ab, bb = counts(B)
    for k in range(1, cap - bb - 4):
        z = forward_rational('p' + 'o' * k + B, -2)
        targets[z].append((B, k, 2 * (k + bb + 2) - 3 * (k + ab)))
        expected[B, k] = set()
stack = [('', 0, 0, F(-2))]
visited = 0
while stack:
    word, a, b, z = stack.pop()
    visited += 1
    for B, k, cost in targets.get(z, []):
        if 2 * b - 3 * a < cost:
            expected[B, k].add(word)
    if b + 1 <= cap:
        stack.append((word + 'o', a + 1, b + 1, 3 * z / 2))
    if b + 2 <= cap:
        stack.append((word + 'p', a, b + 2, (z + 1) / 4))
        if word != 'o':
            stack.append((word + 'u', a + 1, b + 2, (3 * z + 1) / 4))
for (B, k), exact in expected.items():
    check(exact == compiled(B, k), ('direct word comparison', B, k, exact, compiled(B, k)))
out = dict(decoder_queries=checked, direct_word_queries=len(expected), direct_words=visited, binary_cap=cap, global_k_claim='positive-sum proof and finite recursion, not the query sample')
(base / 'eventual_validate.json').write_text(json.dumps(out, indent=1))
print(json.dumps(out))
