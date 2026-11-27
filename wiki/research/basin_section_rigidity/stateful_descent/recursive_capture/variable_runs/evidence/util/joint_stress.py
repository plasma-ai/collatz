"""Try exact later offset suppliers on the mixed obstruction representatives.

No huge original integer is materialized. Each successful row is an instance
of the already proved arbitrary-k/r supplier with a literal binary guard.
A failed bounded query is left open.
"""
from paths import OUT, ASSETS
import json
import sys
from fractions import Fraction as F
from functools import cache
from pathlib import Path
base = OUT
from heads import heads
from core import step
depth = 96
modulus = 1 << depth
table = json.loads((base / 'offset_match.json').read_text())['table']
cases = json.loads((base / 'mixed_guard.json').read_text())['obstruction_lifts']
alpha = (pow(9, 1 << depth - 2, 1 << 2 * depth + 1) - 1 >> depth + 1) % modulus

@cache
def suppliers(a, b, c):
    rows = []
    for ad, bd, D in heads(F(c, 1 << b), 0):
        row = table.get(str(a - ad))
        if row is not None and F(row['ratio']) < 1:
            rows.append(dict(D_word=D, offset=row))
    return rows
out = []
for case in cases:
    h = case['mixed_h']
    k = h + 1
    ah = alpha if h >= depth - 2 else (pow(9, 1 << h, 1 << h + 3 + depth) - 1 >> h + 3) % modulus
    peak = (pow(3, h + 1, modulus) * ah - 1) % modulus
    x = peak
    a = b = c = 0
    word = ''
    got = None
    while b < depth:
        y, ch = step(x)
        db = 1 if ch == 'o' else 2
        if b + db > depth:
            break
        c = 3 * c if ch == 'o' else (3 * c if ch == 'u' else c) + (1 << b)
        a += ch != 'p'
        b += db
        word += ch
        x = y
        choices = [row for row in suppliers(a, b, c) if k >= row['offset']['k_min'] and (h >= 8 or 1 << h >= row['offset']['r_min'])]
        if choices:
            row = min(choices, key=lambda row: F(row['offset']['ratio']))
            got = dict(B=word, binary_cost=b, ratio=row['offset']['ratio'], **row)
            break
    final_heads = [dict(a=ad, b=bd, word=W, d=a - ad) for ad, bd, W in heads(F(c, 1 << b), 0)]
    out.append(dict(E=case['E'], h=h, certificate=got, checked_binary_cost=b, actual_B=word, affine=dict(a=a, b=b, c=c), final_zero_heads=final_heads))
(base / 'joint_stress.json').write_text(json.dumps(out, indent=1))
print(json.dumps(dict(cases=len(out), certified=sum((x['certificate'] is not None for x in out)), unresolved=[(x['E'], x['h']) for x in out if x['certificate'] is None], maximum_paying_cost=max((x['certificate']['binary_cost'] for x in out if x['certificate']), default=0))))
last = out[-1]
print('last case', {k: v for k, v in last.items() if k != 'final_zero_heads'})
print('last zero-head deficits', [row['d'] for row in last['final_zero_heads']])
