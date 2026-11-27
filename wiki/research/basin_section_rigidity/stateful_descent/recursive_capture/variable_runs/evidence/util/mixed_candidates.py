"""Find, never certify absence of, mixed payments on no-adjacent-u words.

Complete for reduced endpoints x=0,1,2 and for heads reaching the three
listed negative cycles. Other negative first-integer endpoints are omitted;
a negative search result is deliberately not an avoidance certificate.
"""
from paths import OUT, ASSETS
import json
import random
import time
from fractions import Fraction as F
from pathlib import Path
from core import counts
from heads import heads, decode, CYCLES

def find_payment(z, af, bf):
    d = z.denominator.bit_length() - 1
    for wc in (0, -2, -8):
        hh = heads(z, wc)
        if hh:
            ah, bh, h = hh[0]
            ac, bc = counts(CYCLES[wc])
            k = 0
            while F(3) ** (af - ah - k * ac) * F(2) ** (bh + k * bc - bf) >= 1:
                k += 1
            return dict(kind='negative cycle', wc=wc, h=h, cycles=k)
    for mw in (1, 2, 3):
        for b in range(d, d + 5):
            top = z.numerator << b - d
            for a in range(b + 1):
                slope = F(3) ** (af - a) * F(2) ** (b - bf)
                if slope > 1 or (slope == 1 and mw > 1):
                    continue
                D = top - mw * 3 ** a
                if D < 0:
                    break
                h = decode(a, b, D)
                if h is not None:
                    return dict(kind='small positive', endpoint=mw - 1, h=h, slope=str(slope))
    return None
start = time.monotonic()
rng = random.Random(20261028)
words = set()
for i in range(1, 7):
    for j in range(1, 7):
        for k in (2, 4, 8, 16):
            words.add(('o' * i + 'u' + 'o' * j + 'u') * k)
for _ in range(300):
    chars = ['o']
    for _ in range(rng.randrange(25, 121)):
        chars.append('o' if chars[-1] == 'u' or rng.randrange(2) else 'u')
    words.add(''.join(chars))
bad = []
checked = 0
for f in sorted(words, key=lambda w: (len(w), w)):
    z = F(2)
    af = bf = 0
    for ch in f:
        if ch == 'o':
            z = 3 * z / 2
            af += 1
            bf += 1
        else:
            z = (3 * z + 1) / 4
            af += 1
            bf += 2
    result = find_payment(z, af, bf)
    checked += 1
    if result:
        bad.append(dict(word=f, z=str(z), a=af, b=bf, certificate=result))
        break
out = dict(checked=checked, total=len(words), counterexamples=bad, seconds=time.monotonic() - start, scope='known cycle heads and positive endpoints 0,1,2; no absence claim')
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=1))
