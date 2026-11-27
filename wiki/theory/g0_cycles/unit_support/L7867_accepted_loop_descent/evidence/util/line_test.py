"""Exact first tests of integer coefficient lines, not a completeness search."""

import json
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

from .first_tests import need, odd_part

ROOT = Path(__file__).resolve().parents[1] / 'output'


def test(obj, rays, radius=40):
    m, c = obj['m'], obj['c']
    rows = [(Fraction(n), e, Fraction(y)) for n, e, y in obj['rows']]
    ratios = [Fraction(m * n + c, m * n) for n, e, y in rows]
    k = len(rows)
    lines = 0
    maximum = 0
    best = None
    distinct = set()
    for i in range(k):
        for j, other in combinations(range(k), 2):
            q = ratios[j] / ratios[other]
            if q == 1:
                continue
            dz = [0] * k
            dz[j] = 1
            dz[other] = -1
            base = [0] * k
            base[i] = 1
            breaks = set()
            for ray in rays['generators']:
                a = ray['signature'][i]
                b = ray['signature'][j] - ray['signature'][other]
                if b:
                    breaks.add(Fraction(-a, b))
            hits = []
            for t in range(-radius, radius + 1):
                E = rows[i][1] + t * (rows[j][1] - rows[other][1])
                if E <= 0:
                    continue
                R = ratios[i] * q**t
                if R.numerator - R.denominator != c:
                    continue
                n = Fraction(R.denominator, m)
                if (
                    n.denominator != 1
                    or n.numerator % 2 != 1
                    or gcd(n.numerator, m) != 1
                ):
                    continue
                y, e = odd_part(m * n.numerator + c)
                need(e == E, 'literal exponent')
                hits.append(dict(t=t, n=n.numerator, e=e, y=y))
                distinct.add(n.numerator)
            bound = 2 * (len(breaks) + 1)
            need(len(hits) <= bound, 'coefficient-line unit bound')
            # Assign to closed chambers and test the sharper bound of two in
            # each. Boundary hits are counted in both neighboring chambers.
            cuts = sorted(breaks)
            ends = [None] + cuts + [None]
            for a, b in zip(ends, ends[1:]):
                inside = [
                    z
                    for z in hits
                    if (a is None or z['t'] >= a) and (b is None or z['t'] <= b)
                ]
                need(len(inside) <= 2, 'two unit pairs per linear orientation chamber')
            lines += 1
            if len(hits) > maximum:
                maximum = len(hits)
                best = dict(
                    base=i,
                    direction=[j, other],
                    breakpoints=list(map(str, cuts)),
                    bound=bound,
                    hits=hits,
                )
    return dict(
        radius=radius,
        lines=lines,
        max_hits=maximum,
        best=best,
        distinct_rows=sorted(distinct),
    )


def main():
    source = json.loads((ROOT / 'first_tests.json').read_text())
    rays = json.loads((ROOT / 'ray_budget.json').read_text())
    out = {}
    for name, obj in source.items():
        if name not in rays:
            continue
        out[name] = test(obj, rays[name])
        z = out[name]
        print(
            name,
            'lines',
            z['lines'],
            'maximum hits',
            z['max_hits'],
            'distinct rows',
            len(z['distinct_rows']),
            flush=True,
        )
    (ROOT / 'line_test.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
