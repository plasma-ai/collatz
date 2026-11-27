"""Exact set certificates and the fixed seven-window maximum repair."""
from fractions import Fraction as Q
from math import gcd

from .core import forcing_solution, masks, need, numerators, primitive
from .poles import power


def union_table(e):
    n = len(e)
    groups = {}
    for h in masks(e):
        bad = {i for i, a in enumerate(e) if a + h[(i+1) % n] - h[i] < 2}
        sizes = [len(bad | {(i-s) % n for i in bad}) for s in range(1, n)]
        key = sum(h)
        row = groups.setdefault(key, [0, len(bad), n])
        need(row[1] == len(bad), 'matching bad-set size at each pair count')
        row[0] += 1
        row[2] = min(row[2], min(sizes))
    return groups


def seven_window():
    gaps = (2, 6, 6, 6)
    zeros, position = set(), 0
    for gap in gaps:
        zeros.add(position)
        position += gap
    k = position
    e = tuple(1 if i in zeros or (i+1) % k in zeros else 2 for i in range(k))
    a = sum(e)
    ns, d = numerators(e)
    b = d // gcd(d, ns[0])
    need((k, a, d, b) == (20, 32, 808182895, 161636579), 'seven-window source data')
    need(primitive(e) == e, 'seven-window primitive source')
    xs = [Q(b*n, d) for n in ns]
    w, offset = [], 0
    for exponent in e:
        w.append(2**offset)
        offset += exponent
    h = tuple(int(i in zeros) for i in range(k))
    u = [v * 2**bit for v, bit in zip(w, h)]
    virtual = forcing_solution(e, [b * 2**bit for bit in h])
    j = [v*x for v, x in zip(w, virtual)]

    def shift(z, n):
        return [z[(i+n) % k] * 2**(a*((i+n)//k)) for i in range(k)]

    need(all(t + 2*s == 6*v for t, s, v in zip(shift(u, 1), u, w)),
         'perfect-matching forcing identity')
    need(all(t - 3*s == b*v for t, s, v in zip(shift(j, 1), j, u)),
         'virtual cofactor full wrap')
    target = [(t+2048*s)/3 for t, s in zip(shift(list(map(Q, u)), 7), u)]
    cofactor = [(t+2048*s)/3 for t, s in zip(shift(j, 7), j)]
    heights = [power(t) for t in target]
    need(None not in heights, 'seven-window output is literal powers of two')
    f = tuple(heights[(i+1) % k] - heights[i] + a*(i == k-1) for i in range(k))
    ys = [c/t for c, t in zip(cofactor, target)]
    need(set(f) == {1, 2} and primitive(f) == f, 'primitive legal seven-window target')
    need(all(y > 0 and y.denominator == 1 and y.numerator % 2 for y in ys),
         'full seven-window target admission')
    need(all(3*ys[i]+b == 2**f[i]*ys[(i+1) % k] for i in range(k)),
         'seven-window every target row')
    need(max(xs) == 13029692131 and max(ys) == 11047883491,
         'strict seven-window maximum comparison')
    need(d % 5 == 0 and any(x.denominator == 5 for x in virtual),
         'seven-window genuinely pays the conductor fifth')
    need(Q((-2)**7 + 2048, 15) == 128, 'seven-window full fifth evaluation')
    return {'gaps': gaps, 'source': e, 'target': f, 'forcing': b,
            'source_states': list(map(str, xs)), 'target_states': list(map(str, ys))}
