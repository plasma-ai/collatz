"""Exact first tests of equal-count inversion exclusion. Standard library only."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd
import json


def numerators(w, m=3):
    k = len(w)
    d = 2 ** sum(w) - m ** k
    n = 0
    s = 0
    for a in w:
        n = m*n + 2**s
        s += a
    ns = [n]
    for a in w[:-1]:
        v = m*ns[-1] + d
        if v % (2**a):
            raise ArithmeticError('nonintegral numerator transport')
        ns.append(v // 2**a)
    if m*ns[-1]+d != 2**w[-1]*ns[0]:
        raise ArithmeticError('seam')
    return d, ns


def inversion(w, ns):
    """Return (lag, count, two roots) for a mixed-sign count fibre."""
    k = len(w)
    counts = [0]*k
    for lag in range(1, k):
        signs = {}
        for i in range(k):
            counts[i] += w[(i+lag-1) % k]
            delta = ns[(i+lag) % k] - ns[i]
            sgn = (delta > 0) - (delta < 0)
            old = signs.get(counts[i])
            if old is not None and old[0]*sgn < 0:
                return lag, counts[i], old[1], i
            signs[counts[i]] = sgn, i
    return None


def analyze(w, m=3, b=1):
    w = tuple(w)
    d, ns = numerators(w, m)
    vals = [Fraction(b*n, d) for n in ns]
    ordered = sorted(vals)
    primitive = len(set(vals)) == len(w)
    result = dict(word=w, m=m, b=b, K=len(w), A=sum(w), D=d,
                  min=str(min(vals)), max=str(max(vals)),
                  conductor=vals[0].denominator, primitive=primitive,
                  inversion=inversion(w, ns),
                  span_ratio=str((max(vals)-min(vals))/(2*(len(w)-1))) if len(w)>1 else None)
    if primitive and len(w)>1:
        result['min_gap'] = str(min(y-x for x,y in zip(ordered, ordered[1:])))
    return result


def compositions(a, k):
    for cuts in combinations(range(1,a), k-1):
        cs=(0,)+cuts+(a,)
        yield tuple(cs[i+1]-cs[i] for i in range(k))
