"""Exact first tests of the endpoint-balanced strict-descent repair.

Finite searches are calibration only. No sampled absence proves the supplier.
"""
from fractions import Fraction
from math import gcd
import json
from core import balanced, numerators, normalize


def numerator(es, a=3, c=1):
    C = S = 0
    for e in es:
        C = a*C+c*(1 << S)
        S += e
    return C


def follow(start, es, a=3, c=1):
    y = start
    for e in es:
        v = a*y+c
        assert v > 0 and (v & -v) == 1 << e
        y = v >> e
    return y


def prefix_caps(es):
    K, E, S = len(es), sum(es), 0
    for j, e in enumerate(es, 1):
        S += e
        if S > (E*j+K-1)//K:
            return False
    return True


def residue_test(es, a=3, c=1, expected=None):
    K, E = len(es), sum(es)
    C = numerator(es, a, c)
    D, Q = (1 << E)-a**K, 1 << (E+1)
    r = C*pow(D, -1, Q) % Q
    assert r > 0 and r % 2
    end = follow(r, es, a, c)
    delta = (end-r)//2
    assert end-r == 2*delta
    assert C-D*r == Q*delta
    assert gcd(D, C) == gcd(D, delta)
    if expected is not None:
        assert r == expected and end == expected
    return dict(start=r, end=end, delta=delta, gcd=gcd(D, C), D=D,
                rational=str(Fraction(C, D)), prefix_caps=prefix_caps(es))


out = {'controls': [], 'search': {}, 'block_word': None}
for a, c, start in [(3, 1, 1), (3, -1, 5), (3, -1, 17),
                    (5, 1, 13), (5, 1, 17), (3, 5, 19),
                    (3, 5, 23), (3, 5, 187), (3, 59, 217)]:
    ys, es, y = [], [], start
    while not ys or y != start:
        ys.append(y)
        v = a*y+c
        e = (v & -v).bit_length()-1
        es.append(e)
        y = v >> e
    ee, eps, T, s = normalize(es, len(es), sum(es))
    shift = next(i for i in range(len(es)) if es[i:]+es[:i] == ee)
    p = max(range(len(es)), key=lambda i: s[i])
    peak = (shift+p) % len(es)
    rotated = es[peak:]+es[:peak]
    row = residue_test(rotated, a, c, ys[peak])
    assert row['prefix_caps']
    out['controls'].append(dict(a=a, c=c, named_start=start, **row))

out['block_word'] = residue_test([1]*4+[2]*6)
assert out['block_word']['gcd'] == 13

# Exact total exponent alone does not force descent, even away from 3-divisibility.
paradox = [2, 2, 2, 3, 2, 1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1]
assert follow(257, paradox) == 263
assert sum(paradox) == 27 and (1 << 27) > 3**17
assert not prefix_caps(paradox)
out['uncapped_counterexample'] = dict(start=257, end=263, es=paradox,
                                      failure='row 3: 6 > ceil(81/17)=5')

def search(cells):
    stats = dict(cells=0, seeds=0, endpoints=0, decreasing=[], nondecreasing=[])
    for K, E in cells:
        D = (1 << E)-3**K
        if D <= 0:
            continue
        eps, T = balanced(K, E)
        B = max(numerators([1]*K, eps, T, 3, D))//D
        stats['cells'] += 1
        for start in range(3, min(B, 100000)+1, 2):
            stats['seeds'] += 1
            y, S, es = start, 0, []
            for j in range(1, K+1):
                v = 3*y+1
                e = (v & -v).bit_length()-1
                es.append(e)
                S += e
                y = v >> e
                if S > (E*j+K-1)//K:
                    break
            else:
                if S == E:
                    stats['endpoints'] += 1
                    key = 'decreasing' if y < start else 'nondecreasing'
                    stats[key].append(dict(K=K, E=E, start=start, end=y, es=es))
    return stats

out['search']['small_all_totals'] = search((K, E) for K in range(1, 25)
                                          for E in range(1, 2*K+1))
out['search']['least_positive_gap'] = search((K, (3**K).bit_length())
                                            for K in range(25, 501))
assert out['search']['small_all_totals']['seeds'] == 404
assert out['search']['least_positive_gap']['seeds'] == 286222
assert out['search']['least_positive_gap']['endpoints'] == 5
assert all(not v['nondecreasing'] for v in out['search'].values())
print(json.dumps(out))
