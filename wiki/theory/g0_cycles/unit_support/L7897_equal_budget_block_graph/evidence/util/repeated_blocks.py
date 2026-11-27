"""Exact tests of repeated-block rigidity and its binary/ternary boundary.

All arithmetic is exact. No external theorem or S-unit completeness input.
All required arithmetic helpers and witnesses are retained beside this module.
"""

from __future__ import annotations

from itertools import combinations
from math import gcd

from .block_graph import graph
from .transfer_checks import data, literal, prime_factors, require


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(1, total - length + 2):
        for rest in compositions(total - first, length - 1):
            yield ((first,) + rest)


def certificate(blocks, indices, m=3):
    word = sum((blocks[i] for i in indices), ())
    c, d = data(word, m)
    q = d // gcd(c, d)
    xs = literal(word, q, m)
    cs = [data(w, m)[0] for w in blocks]
    x, y = (1 << sum(blocks[0]), m ** len(blocks[0]))
    spread = max(cs) - min(cs)
    return dict(
        blocks=blocks,
        indices=indices,
        m=m,
        q=q,
        word=word,
        states=xs,
        boundary_states=xs[:: len(blocks[0])],
        C=cs,
        X=x,
        Y=y,
        spread=spread,
        spread_test=abs(q) * spread < max(x, y) ** 2,
        equations=[
            dict(x=a, exponent=e, y=b, lhs=m * a + q, rhs=(1 << e) * b)
            for a, e, b in zip(xs, word, xs[1:] + xs[:1])
        ],
        support=sorted({p for a in xs for p in prime_factors(a)}),
        offset_support=prime_factors(q),
    )


def audit_cycle(record):
    blocks, indices = (record['blocks'], record['indices'])
    q, m = (record['q'], record['m'])
    x, y = (record['X'], record['Y'])
    d = x - y
    boundaries = record['boundary_states']
    count = len(indices)
    tests = []
    for i in range(count):
        if indices[i] != indices[(i + 1) % count]:
            continue
        c = data(blocks[indices[i]], m)[0]
        start, end = (boundaries[i], boundaries[(i + 2) % count])
        u, v = (d * start - q * c, d * end - q * c)
        require(u % (x * x) == 0 and v % (y * y) == 0)
        require(y * y * u == x * x * v)
        if record['spread_test']:
            require(u == v == 0, record)
        tests.append(dict(position=i, defect_start=u, defect_end=v))
    return tests


def numerator_bound_tests():
    tested = 0
    for m in (3, 5, 7):
        for length in range(1, 7):
            for exponent in range(length, length + 6):
                x, y = (1 << exponent, m**length)
                for w in compositions(exponent, length):
                    c, _ = data(w, m)
                    require(c * (m - 2) * (1 << length) <= x * (y - (1 << length)))
                    require(0 < c < x * y)
                    tested += 1
    return tested


def ternary_counterexample():
    tested = 0
    for length, exponent in ((3, 5), (4, 7), (5, 8), (5, 9), (6, 10)):
        blocks = tuple(compositions(exponent, length))
        x, y = (1 << exponent, 3**length)
        d = x - y
        require(d > 0)
        ds = x * x + x * y + y * y
        numerators = {w: data(w)[0] for w in blocks}
        for uu, vv, ww in combinations(blocks, 3):
            for u, v, w in ((uu, vv, ww), (uu, ww, vv)):
                cu, cv, cw = (numerators[z] for z in (u, v, w))
                ct = cu * y * y + cv * x * y + cw * x * x
                q = d * ds // gcd(d * ds, ct)
                spread = max(cu, cv, cw) - min(cu, cv, cw)
                tested += 1
                if q * spread < x * x:
                    rec = certificate((u, v, w), (0, 1, 2))
                    require(rec['q'] == q and len(set(rec['boundary_states'])) == 3)
                    rec['tested_until_witness'] = tested
                    rec['graph'] = graph((u, v, w), 3, q)
                    require(
                        any((len(c['boundaries']) == 3 for c in rec['graph']['cycles']))
                    )
                    return rec
    raise AssertionError((tested, 'no ternary counterexample in declared first test'))


def single_seed_graph(word, q, m=3, seed=(2,)):
    blocks = tuple(sorted({word[:i] + seed + word[i:] for i in range(len(word) + 1)}))
    result = graph(blocks, m, q)
    x, y = (result['X'], result['Y'])
    cs = [data(w, m)[0] for w in blocks]
    result['spread_test'] = abs(q) * (max(cs) - min(cs)) < max(x, y) ** 2
    if result['spread_test']:
        for cy in result['cycles']:
            edgewords = {e['x']: tuple(e['word']) for e in result['edges']}
            inds = tuple((blocks.index(edgewords[n]) for n in cy['boundaries']))
            rec = dict(
                blocks=blocks,
                indices=inds,
                q=q,
                m=m,
                X=x,
                Y=y,
                boundary_states=cy['boundaries'],
                spread_test=True,
            )
            audit_cycle(rec)
    return result


def run():
    numerical_tests = numerator_bound_tests()
    u, v = ((1, 2, 2), (2, 2, 1))
    alternating = certificate((u, v), (0, 1))
    require(alternating['q'] == 59 and alternating['spread_test'])
    long_binary = certificate((u, v), (0, 0, 1))
    require(not long_binary['spread_test'])
    audit_cycle(alternating)
    audit_cycle(long_binary)
    three = ternary_counterexample()
    require(len(set(three['states'])) == 18)
    audit_cycle(three)
    fixtures = [
        ('T1', (2,), 1, 3, (2,)),
        ('R47', (1, 1, 1, 4), 1, 3, (2,)),
        ('O47', (1, 1, 1, 4), 47, 3, (2,)),
        ('O12643', (1, 1, 1, 4), 12643, 3, (2,)),
        ('O59', (1, 2, 2, 2, 2, 1), 59, 3, (2,)),
        ('M5', (1, 2), -1, 3, (1,)),
        ('M17', (1, 1, 1, 2, 1, 1, 4), -1, 3, (1,)),
        ('F13', (1, 1, 5), 1, 5, (1, 4)),
        ('F17', (1, 3, 3), 1, 5, (1, 4)),
    ]
    seeded = {name: single_seed_graph(w, q, m, s) for name, w, q, m, s in fixtures}
    cleared = seeded['O12643']
    classes = {
        min(
            (tuple(c['word'])[i:] + tuple(c['word'])[:i] for i in range(len(c['word'])))
        )
        for c in cleared['cycles']
    }
    require(len(cleared['cycles']) == 5 and len(classes) == 4)
    cleared['primitive_ordinary_cycle_count'] = len(classes)
    result = dict(
        numerator_bound_checks=numerical_tests,
        alternating=alternating,
        nonalternating_binary=long_binary,
        ternary=three,
        seeded=seeded,
    )
    return result
