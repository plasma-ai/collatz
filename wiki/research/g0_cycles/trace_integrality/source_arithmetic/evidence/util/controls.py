"""Exact source words; every retained value is regenerated and checked."""

import json
from math import gcd
from pathlib import Path
from .common import carry, literal, need



def controls():
    specs = [(3, -1, (1, 2)), (3, -1, (1, 1, 1, 2, 1, 1, 4)),
             (5, 1, (1, 1, 5)), (5, 1, (1, 3, 3)),
             (181, 1, (3, 12)), (181, 1, (6, 9))]
    # The pre-existing control owner holds the complete source witnesses.
    assets = Path(__file__).resolve().parents[3] / 'evidence/assets/ranks.json'
    witnesses = json.loads(assets.read_text())
    need(sorted(r['forcing'] for r in witnesses) == [191, 233, 251, 277, 499],
         'complete changed-forcing control domain')
    for row in witnesses:
        specs.append((3, row['forcing'], tuple(row['source'])))
    for e in [(2, 2, 2, 1, 2, 1, 2, 2, 1),
              (3, 2, 1, 1, 1, 2, 2, 2, 2, 1, 1, 3, 1, 1, 2, 2, 1, 2)]:
        D = (1 << sum(e)) - 3**len(e)
        specs.append((3, D // gcd(D, carry(e, 3)), e))
    result = []
    for m, b, e in specs:
        xs = literal(e, m, b)
        need(xs is not None and len(set(xs)) == len(e), 'primitive literal control')
        if b == -1:
            need(all(3*(-x)+1 == (1 << a)*(-y)
                     for x, a, y in zip(xs, e, xs[1:]+xs[:1])),
                 'negative ordinary mirror has literal forcing one')
        result.append(dict(m=m, b=b, source=e, source_values=xs))
    return result
