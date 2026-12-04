"""Exact integer-translate clusters of rational fixed poles for small words."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F

from .anchored_cuts import step, word


def rows_for(w):
    rows, Q, P = ([(0, 0)], 1, 1)
    for e in w:
        nxt = []
        for r, v in rows:
            ts = range(3) if e == 2 else (-v * pow(P, -1, 3) % 3,)
            for t in ts:
                nxt.append((r + Q * t, step(v + P * t, e)))
        rows, Q, P = (nxt, Q * 3, P << e)
    return (rows, Q, P)


def probe(w):
    rows, Q, P = rows_for(w)
    den = Q - P
    buckets = defaultdict(list)
    for r, v in rows:
        N = Q * v - P * r
        pole = F(N, den)
        buckets[N % abs(den)].append(pole)
    buckets = [sorted(set(ps)) for ps in buckets.values()]
    largest = max(map(len, buckets))
    groups = [ps for ps in buckets if len(ps) == largest]
    return {
        'word': ''.join('AB'[e - 1] for e in w),
        'length': len(w),
        'classes': len(rows),
        'Q_minus_P': den,
        'largest_integer_translate_cluster': largest,
        'largest_cluster_count': len(groups),
        'example': list(map(str, groups[0])),
    }


def run():
    c = word(2000)
    critical, seen = ([], set())
    for p in range(2, 18):
        for i in range(len(c) - 2 * p + 1):
            w = c[i : i + p]
            if w != c[i + p : i + 2 * p] or (p, sum(w)) in seen:
                continue
            if any(p % d == 0 and w == w[:d] * (p // d) for d in range(1, p)):
                continue
            seen.add((p, sum(w)))
            result = probe(w)
            result['square_occurs_at'] = i
            critical.append(result)
    controls = [
        probe(tuple(1 if s == 'A' else 2 for s in w))
        for w in ['B', 'BA', 'BBA', 'BABBA', 'BABABA', 'BBABBA']
    ]
    return {
        'critical_square_words': critical,
        'controls': controls,
        'scope': 'selected small word classes; rational poles are not integer cycles',
    }
