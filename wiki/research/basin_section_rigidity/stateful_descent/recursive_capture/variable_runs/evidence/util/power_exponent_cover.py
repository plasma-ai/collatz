"""Exact first test on r=2**h using stabilized cofactor guards.

For h>=D-2, A_h=(9**(2**h)-1)/2**(h+3) has one fixed residue
modulo 2**D. The peak after p o**(h+1) is 3**(h+1)*A_h-1.
Every retained paying B-prefix is therefore valid for a full h residue
class modulo 2**(D-2), once h exceeds all stated thresholds. Missing
classes are only unclassified by this finite supplier.
"""
from paths import OUT, ASSETS
import json
import sys
import time
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from heads import heads
from core import step
D = int(sys.argv[1]) if len(sys.argv) > 1 else 16
p = OUT
table = json.loads((p / 'offset_match.json').read_text())['table']
start = time.monotonic()
h0 = D - 2
modulus = 1 << D
period = 1 << D - 2
alpha = (pow(9, 1 << h0, 1 << h0 + 3 + D) - 1 >> h0 + 3) % modulus

@cache
def price(a, b, c):
    z = F(c, 1 << b)
    best = None
    for ad, bd, W in heads(z, 0):
        if not bd == b:
            raise RuntimeError('bd == b')
        d = a - ad
        row = table.get(str(d))
        if row is None or F(row['ratio']) >= 1:
            continue
        cand = (F(row['ratio']), W, row)
        if best is None or cand[:2] < best[:2]:
            best = cand
    return best
paid = []
missing = []
power = 3 % modulus
for h in range(period):
    x = (power * alpha - 1) % modulus
    word = ''
    a = b = c = 0
    certificate = None
    while b < D:
        y, ch = step(x)
        db = 1 if ch == 'o' else 2
        if b + db > D:
            break
        c = 3 * c if ch == 'o' else (3 * c if ch == 'u' else c) + (1 << b)
        a += ch != 'p'
        b += db
        word += ch
        x = y
        got = price(a, b, c)
        if got is not None:
            ratio, W, row = got
            certificate = dict(h=h, B=word, D_word=W, ratio=str(ratio), h_min=max(D - 2, row['k_min'] - 1), offset=row)
            break
    if certificate:
        paid.append(certificate)
    else:
        missing.append(h)
    power = 3 * power % modulus
out = dict(binary_depth=D, period=period, alpha=alpha, paid=len(paid), missing=len(missing), missing_classes=missing, certificates=paid, cache_entries=price.cache_info().currsize, seconds=time.monotonic() - start)
(p / f'power_exponent_cover_{D}.json').write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k not in ('certificates', 'missing_classes')}))
print('first missing', missing[:30])
