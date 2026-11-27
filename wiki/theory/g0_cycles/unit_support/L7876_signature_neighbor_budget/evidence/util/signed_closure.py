"""Support-preserving triple closure allowing both unit-gap orientations.

The source is still one specified literal orbit/path. Both signs are counted
as positive integer-neighbor pairs, not as new positive-Collatz rows.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations_with_replacement
from math import prod
from pathlib import Path

from .checks import factor, literal, need

ROOT = Path(__file__).resolve().parents[1] / 'output'


def close(name, n, m, c, length=None, signs=(-1, 1), cap=150):
    ns, aa, end = literal(n, m, c, length)
    k = len(ns)
    initial = [Fraction(m * t + c, m * t) for t in ns]
    S = set().union(
        *(set(factor(r.numerator)) | set(factor(r.denominator)) for r in initial)
    )
    current = {r: tuple(int(i == j) for i in range(k)) for j, r in enumerate(initial)}
    need(len(current) == k, 'distinct source rows')
    source_canonical = set(current)
    records = []
    stages = [len(current)]
    tested = set()
    complete = False
    while len(current) <= cap:
        old = list(current)
        added = {}
        for a, b in combinations_with_replacement(old, 2):
            for z in old:
                if z == a or z == b:
                    continue
                key = (a, b, z)
                if key in tested:
                    continue
                tested.add(key)
                r = a * b / z
                if (
                    r in current
                    or r in added
                    or r.numerator - r.denominator not in signs
                ):
                    continue
                P, Q = r.numerator, r.denominator
                # Numerator even, denominator odd; fixed multiplier valuation -1.
                if P % 2 or Q % 2 == 0 or Q % m or Q % (m * m) == 0:
                    continue
                h = tuple(
                    x + y - w for x, y, w in zip(current[a], current[b], current[z])
                )
                E = sum(x * y for x, y in zip(h, aa))
                need(sum(h) == 1 and E > 0, 'eligible weight')
                need(
                    prod((r0**z0 for r0, z0 in zip(initial, h)), start=Fraction(1))
                    == r,
                    'literal signed-source product',
                )
                need(set(factor(P)) | set(factor(Q)) <= S, 'fixed source support')
                nn, yy = Q // m, P // 2**E
                need(m * nn + (P - Q) == 2**E * yy and yy % 2, 'actual signed unit row')
                added[r] = h
                records.append(
                    dict(
                        n=nn,
                        sign=P - Q,
                        exponent=E,
                        next=yy,
                        h=h,
                        parents=list(map(str, (a, b, z))),
                    )
                )
        if not added:
            complete = True
            break
        current.update(added)
        stages.append(len(current))
    need(complete, 'signed closure safety cap reached')
    positive = []
    negative = []
    allrows = []
    for r, h in current.items():
        P, Q = r.numerator, r.denominator
        sign = P - Q
        # R47 source rows have nonunit gaps; keep them as generators only.
        if sign not in (-1, 1):
            continue
        E = sum(x * y for x, y in zip(h, aa))
        need(Q % m == 0 and Q % 2 and Q % (m * m) and E > 0, 'final eligible row')
        row = dict(
            n=Q // m,
            sign=sign,
            exponent=E,
            next=P // 2**E,
            h=h,
            source=r in source_canonical,
        )
        allrows.append(row)
        (positive if sign == 1 else negative).append(row['n'])
    ans = dict(
        name=name,
        states=ns,
        exponents=aa,
        endpoint=end,
        multiplier=m,
        offset=c,
        allowed_new_signs=list(signs),
        support=sorted(S),
        complete=complete,
        stages=stages,
        tested_products=len(tested),
        positive_inputs=sorted(positive),
        negative_inputs=sorted(negative),
        new_rows=records,
        all_rows=sorted(allrows, key=lambda row: (row['sign'], row['n'])),
    )
    key = name + ('_both' if len(signs) == 2 else '_source_sign')
    (ROOT / (key + '.json')).write_text(json.dumps(ans, indent=2) + '\n')
    print(
        key,
        'stages',
        stages,
        'positive',
        len(positive),
        'negative',
        len(negative),
        'complete',
        complete,
        flush=True,
    )
    return ans


def main():
    summary = {}
    for name, n, m, c, length in [
        ('T1', 1, 3, 1, None),
        ('M5', 5, 3, -1, None),
        ('M17', 17, 3, -1, None),
        ('F13', 13, 5, 1, None),
        ('F17', 17, 5, 1, None),
        ('R47', 65, 3, 47, None),
        ('P7_four', 7, 3, 1, 4),
        ('P7_full', 7, 3, 1, None),
        ('P31', 31, 3, 1, 3),
        ('P143', 143, 3, 1, 5),
        ('P2375', 2375, 3, 1, 7),
    ]:
        signs = (c,) if abs(c) == 1 else (1,)
        fixed = close(name, n, m, c, length, signs=signs)
        both = close(name, n, m, c, length)
        summary[name] = dict(
            source_sign_stages=fixed['stages'],
            both_stages=both['stages'],
            both_positive=both['positive_inputs'],
            both_negative=both['negative_inputs'],
        )
    (ROOT / 'signed_closure_summary.json').write_text(
        json.dumps(summary, indent=2) + '\n'
    )


if __name__ == '__main__':
    main()
