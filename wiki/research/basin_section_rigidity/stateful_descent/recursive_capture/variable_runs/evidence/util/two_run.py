"""Exact two-variable run-interchange first test; finite ranges only."""
from paths import OUT, ASSETS
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path
base = OUT
from core import counts
from heads import heads, forward_rational
K = int(sys.argv[1]) if len(sys.argv) > 1 else 32
start = time.monotonic()
rows = []
for k in range(1, K + 1):
    for s in range(1, K + 1):
        for last in 'pu':
            word = 'p' + 'o' * k + 'u' + 'o' * s + last
            af, bf = counts(word)
            z = forward_rational(word, -2)
            best = None
            for ah, bh, H in heads(z, -2):
                ell = (ah - af + 1) // 2
                price = F(2) ** (bh - bf - 3 * ell) * F(3) ** (af - ah + 2 * ell)
                cand = (price, len(H), H, ell)
                if best is None or cand < best:
                    best = cand
            if best is None:
                raise RuntimeError(('canonical head missing', word))
            rows.append(dict(k=k, s=s, last=last, price=str(best[0]), h=best[2], r_min=max(1, best[3])))
out = dict(K=K, rows=rows, seconds=time.monotonic() - start)
(base / f'two_run_{K}.json').write_text(json.dumps(out, indent=1))
print(json.dumps(dict(K=K, cases=len(rows), paid=sum((F(x['price']) < 1 for x in rows)), seconds=out['seconds'])))
print('first paying rows', [x for x in rows if F(x['price']) < 1][:20])
