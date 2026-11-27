"""First test of constant-offset run interchange at an unpaid u branch.

For f_k=p o^k B, choose D(0)=B(0), d=a_B-a_D, t>=0, s=d-t,
and C(-2)=-3**t*2**(d-t-2). Then h_k=C o**(k+s) D has
h_k(-2)=f_k(-2). The cycle cash-out price is independent of k.
The finite t search is a supplier, not a completeness assertion in t.
"""
from paths import OUT, ASSETS
import json
import time
from fractions import Fraction as F
from pathlib import Path
from core import counts
from heads import heads, forward_rational
start = time.monotonic()
table = {}
for d in range(-12, 9):
    best = None
    for t in range(129):
        target = -F(3) ** t * F(2) ** (d - t - 2)
        for ac, bc, C in heads(target, -2):
            da = ac - t
            db = bc + d - t - 2
            ceil = (da + 1) // 2
            ratio = F(2) ** (db - 3 * ceil) * F(3) ** (2 * ceil - da)
            row = dict(d=d, t=t, s=d - t, C=C, da=da, db=db, ratio=str(ratio), k_min=max(1, t - d), r_min=max(1, ceil))
            key = (ratio, len(C), t)
            if best is None or key < best[0]:
                best = (key, row)
    table[d] = None if best is None else best[1]
tails = ['u', 'uu', 'uuu', 'uou', 'uop', 'uopp', 'uopou', 'uopu', 'u' * 3 + 'ou' * 3, 'uoppu', 'upppppu']
samples = []
for B in tails:
    ab, bb = counts(B)
    z = forward_rational(B, 0)
    choices = []
    for ad, bd, D in heads(z, 0):
        if not bd == bb:
            raise RuntimeError('bd == bb')
        d = ab - ad
        if d not in table or table[d] is None:
            continue
        row = table[d]
        if F(row['ratio']) >= 1:
            continue
        for k in (row['k_min'], row['k_min'] + 1, row['k_min'] + 101):
            f = 'p' + 'o' * k + B
            h = row['C'] + 'o' * (k + row['s']) + D
            if not forward_rational(f, -2) == forward_rational(h, -2):
                raise RuntimeError('forward_rational(f, -2) == forward_rational(h, -2)')
        choices.append(dict(D=D, **row))
    samples.append(dict(B=B, candidates=choices))
out = dict(t_bound=128, d_range=[-12, 8], table=table, tail_samples=samples, seconds=time.monotonic() - start)
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=1))
