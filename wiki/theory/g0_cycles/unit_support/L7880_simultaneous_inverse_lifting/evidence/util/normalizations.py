"""All exponent orders for the bounded balance atoms and tested atom merges."""

from .guards import need
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import json
import time

ROOT = Path(__file__).resolve().parents[1] / 'output'


def words(hist):
    counts = Counter(hist)
    keys = sorted(counts)
    prefix = []

    def visit():
        if len(prefix) == len(hist):
            w = tuple(prefix)
            if all((w <= w[j:] + w[:j] for j in range(1, len(w)))):
                yield w
            return
        for a in keys:
            if not prefix and a != keys[0]:
                continue
            if counts[a]:
                counts[a] -= 1
                prefix.append(a)
                yield from visit()
                prefix.pop()
                counts[a] += 1

    yield from visit()


def normalize(w, m, c):
    A, C = (0, 0)
    for a in w:
        C = m * C + 2**A
        A += a
    D = 2**A - m ** len(w)
    need(D * c > 0, 'exact obligation at source line 44')
    n = Fraction(c * C, D)
    ns = []
    for a in w:
        ns.append(n)
        n = (m * n + c) / 2**a
    need(n == ns[0], 'exact obligation at source line 50')
    need(len({n.denominator for n in ns}) == 1, 'exact obligation at source line 51')
    return (D, ns)


def classify(hist, m, c):
    counts, examples, integral, tested = (Counter(), {}, [], 0)
    for w in words(hist):
        D, ns = normalize(w, m, c)
        q = ns[0].denominator
        tested += 1
        counts[q] += 1
        examples.setdefault(q, dict(word=w, states=list(map(str, ns)), denominator=q))
        if q == 1:
            need(
                all((n > 0 and n.numerator % 2 and n.numerator % m for n in ns)),
                'exact obligation at source line 64',
            )
            integral.append(
                dict(
                    word=w,
                    states=[int(n) for n in ns],
                    maximum=max(map(int, ns)),
                    primitive_states=len(set(ns)),
                )
            )
    return dict(
        histogram=hist,
        k=len(hist),
        A=sum(hist),
        tested=tested,
        denominators=dict(counts),
        examples=examples,
        integral=integral,
    )


def run():
    data = json.loads((ROOT / 'balanced.json').read_text())
    cache, out = ({}, {})
    for name, d in data.items():
        results = []
        for hist in sorted({tuple(a['exponents']) for a in d['atoms']}):
            key = (d['m'], d['c'], hist)
            if key not in cache:
                cache[key] = classify(hist, d['m'], d['c'])
            results.append(cache[key])
        out[name] = dict(m=d['m'], c=d['c'], results=results)
        print(
            name,
            'histograms',
            len(results),
            'cyclic words',
            sum((r['tested'] for r in results)),
            'integral',
            [x for r in results for x in r['integral']],
            flush=True,
        )
    h5 = sorted(
        {
            tuple(a['exponents'])
            for a in data['P143_positive_bounded']['atoms']
            if a['k'] == 5
        }
    )
    merged = sorted(
        {tuple(sorted(a + b)) for a, b in combinations_with_replacement(h5, 2)}
    )
    merge_results = [classify(h, 3, 1) for h in merged]
    out['two_five_row_atoms'] = dict(results=merge_results)
    print(
        'two five-row atoms',
        'histograms',
        len(merged),
        'cyclic words',
        sum((r['tested'] for r in merge_results)),
        'denominators',
        sorted(set((q for r in merge_results for q in r['denominators']))),
        'integral',
        sum((len(r['integral']) for r in merge_results)),
        flush=True,
    )
    h8 = tuple(data['P7_positive']['atoms'][0]['exponents'])
    start = time.monotonic()
    r = classify(tuple(sorted(h8 + h8)), 3, 1)
    out['two_eight_row_atoms'] = r
    print(
        'two eight-row atoms',
        'cyclic words',
        r['tested'],
        'integral',
        len(r['integral']),
        'denominators',
        sorted(r['denominators']),
        'seconds',
        round(time.monotonic() - start, 3),
        flush=True,
    )
    (ROOT / 'normalizations.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    run()
