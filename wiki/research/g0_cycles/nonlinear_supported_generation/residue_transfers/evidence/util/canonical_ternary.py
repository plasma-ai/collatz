"""Multiplier-power denominator repair: lambda=16/27, ordinary boundaries.

Every U tile erases the incoming residue modulo 27.  The rounded target
boundary residue is therefore fixed by the previous tile exponent.
"""

from audit import need, OUT
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from phase_rules import carry, decode, word, affines
from uniform_shifts import scc


def oddlift(j):
    j %= 27
    return j if j % 2 else j + 27


def endj(b):
    return oddlift(-16 * 1121 * pow(2, -b - 7, 27))


def comparison(w, t, j):
    ss = affines(w)
    tt = affines(tuple(t) + (1,), Q(16, 27), Q(j, 27))
    bound = Q(0)
    indices = []
    for alpha, beta in ss:
        options = []
        for index, (a, b) in enumerate(tt):
            if a < alpha:
                options.append(((b - beta) / (alpha - a), index))
            elif a == alpha and b < beta:
                options.append((Q(0), index))
        if not options:
            return None
        cut, index = min(options)
        bound = max(bound, cut)
        indices.append(index)
    threshold = max(55, bound.numerator // bound.denominator + 1)
    return dict(threshold=threshold, indices=indices)


def main():
    panels = []
    for alphabet, max_len in [(range(1, 7), 2), ((2, 3), 10)]:
        js = sorted(set((endj(b) for b in alphabet)))
        edges = []
        counts = Counter()
        for length in range(1, max_len + 1):
            for bs in product(alphabet, repeat=length):
                w = word(bs)
                C, K, A = (carry(w), len(w), sum(w))
                jp = endj(bs[-1])
                for j in js:
                    counts['tested'] += 1
                    num = 16 * C + 2**A * jp - 3**K * j
                    need(num % 27 == 0, 'num % 27 == 0')
                    t = decode(num // 27, K, A)
                    if t is None:
                        continue
                    counts['decoded'] += 1
                    comp = comparison(w, t, j)
                    counts['compared'] += comp is not None
                    edges.append(dict(j=j, jp=jp, bs=bs, target=t, comparison=comp))
        cc = scc(js, edges)
        good = [e for e in edges if e['comparison'] is not None]
        cg = scc(js, good)
        summary = dict(
            alphabet=list(alphabet),
            max_tiles=max_len,
            states=js,
            counts=dict(counts),
            components=cc,
            compared_components=cg,
            accepted_clock_pairs=sorted(
                set(((len(e['bs']), sum((3 - b for b in e['bs']))) for e in edges))
            ),
        )
        panels.append(dict(summary=summary, edges=edges))
        print(json.dumps(summary, indent=2), flush=True)
    (OUT / 'canonical_ternary.json').write_text(json.dumps(panels, indent=2) + '\n')
