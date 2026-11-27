"""Bounded integer mixing of the two original, unnormalized failure rows."""

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

sys.path.insert(0, sys.argv[1])
from util.checks import require
from util.relations import history
from util.cosets import image
from balanced_shifts import measure

data = json.loads(Path(sys.argv[2]).read_text())
records = data['examples'] + data['improvements'] + [data['best']]
seen = set()
out = []
for rec in records:
    key = (rec['seed'], tuple(rec['cuts']))
    if key in seen:
        continue
    seen.add(key)
    z0, ts, d, cc = rec['seed'], rec['cuts'], rec['d'], rec['coefficients']
    r = rec['contacts'][0]
    hist = history(z0)
    first = image(hist, ts, cc, d + 1)
    second = image(hist, ts, cc, d + r + 1)
    singles = [measure(F, z0) for F in (first, second)]
    original = max(Fraction(F['Q']) for F in singles)
    best = None
    trials = 0
    for u in range(33):
        for v in range(-32, 33):
            if not 1 <= u + abs(v) <= 32 or gcd(u, v) != 1:
                continue
            if u == 0 and v < 0:
                continue
            F = [u * a + v * b for a, b in zip(first, second)]
            m = measure(F, z0)
            trials += 1
            if m['Q'] and (
                best is None or Fraction(m['Q']) > Fraction(best['form']['Q'])
            ):
                best = dict(
                    weights=[u, v], form=m, ratio=str(Fraction(m['Q']) / original)
                )
    out.append(
        dict(
            seed=z0,
            cuts=ts,
            first_new_shift=d + r + 1,
            raw_first=first,
            raw_second=second,
            single_forms=singles,
            trials=trials,
            best=best,
        )
    )
    print(
        z0,
        ts,
        'best weights',
        best['weights'],
        'improvement',
        str(float(Fraction(best['ratio']))),
        flush=True,
    )
Path(sys.argv[3]).write_text(json.dumps(out, indent=2))
