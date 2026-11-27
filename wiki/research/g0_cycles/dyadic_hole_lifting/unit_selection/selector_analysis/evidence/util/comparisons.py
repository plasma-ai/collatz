"""Finite retained comparisons, not an absence claim or a complete census."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import json

from .exact import annular, cycle, load, need, norm, strip


def run():
    path = Path(__file__).resolve().parents[1]/'assets/small_denominator_words.json'
    records = json.loads(path.read_text())
    need(len(records) == 492, '492 explicitly retained comparison inputs')
    contents = set()
    for row in records:
        eps, D, d, ns, xs = cycle(row['word'])
        need(eps == 1 and d == row['d'] and ns[0] == row['n0'] and min(xs) > 1,
             'retained small-denominator input reconstructs literally')
        G = gcd(*(n-ns[0] for n in ns))
        contents.add(strip(G))
        need(any(strip(a-b) < d for a, b in combinations(ns, 2)), 'this particular comparison source has a strict pair')
    need(contents == {1, 7, 31}, 'ordinary stripped content among the retained inputs')
    failures = {}
    for name, ids, expected in (('W1', (1, 2, 3), 11), ('W3', (0, 2, 3), 19), ('W4', (1, 2, 3), 15)):
        _, _, d, ns, xs = cycle(load(name))
        ls, us = annular(xs)
        need(len({ls[i] for i in ids}) == 1, 'the three fixed labels have equal annular weights')
        minimum = None
        for a in range(-128, 129):
            for b in range(-128, 129):
                c = -a-b
                height = max(abs(a), abs(b), abs(c))
                if height == 0 or height > 128 or gcd(a, b, c) != 1:
                    continue
                v = a*ns[ids[0]]+b*ns[ids[1]]+c*ns[ids[2]]
                if v and strip(v) < d:
                    minimum = height if minimum is None else min(minimum, height)
        need(minimum == expected, 'complete primitive coefficient box on the fixed support has its stated first success')
        failures[name] = minimum
    _, _, _, _, xs = cycle(load('W1'))
    c = [1073, -715, 1074, -1432]
    need(sum(c) == 0 and 0 < abs(sum(a*x for a, x in zip(c, xs))) < 1, 'W1 actual real-small window combination')
    need(sum(a*x for a, x in zip(c, xs)) == (8*xs[0]-11448)/16 and xs[0] > 1431,
         'window bound retains its coefficient-dependent affine term')
    return {'comparison_inputs': len(records), 'contents': sorted(contents), 'same_support_minima': failures}
