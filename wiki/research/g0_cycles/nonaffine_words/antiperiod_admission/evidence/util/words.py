"""Exact accelerated-word arithmetic and bounded literal orbit replay."""
from fractions import Fraction
from math import gcd

def need(ok, message):
    if not ok:
        raise ValueError(message)


def carry(w, m=3):
    c = p = 0
    for e in w:
        c = m*c + 2**p
        p += e
    return c


def det(w, m=3):
    return 2**sum(w)-m**len(w)


def conductor(w, m=3):
    d = det(w, m)
    return abs(d)//gcd(d, carry(w, m))


def phases(w, d, m=3):
    x = Fraction(d*carry(w, m), det(w, m))
    start = x
    xs = []
    for e in w:
        need(x.denominator == 1 and x.numerator % 2, 'integer odd phase')
        xs.append(int(x))
        x = (m*x+d)/2**e
    need(x == start, 'source closure')
    return xs


def step(x, d, m=3):
    z = m*x+d
    need(z != 0, 'undefined odd part of zero')
    e = (abs(z) & -abs(z)).bit_length()-1
    return z//2**e, e


def trace(y, d, m=3, cap=20000, big=2**512):
    seen = {}
    xs = []
    es = []
    for _ in range(cap):
        if y in seen:
            start = seen[y]
            return {'status':'cycle', 'preperiod':start,
                    'values':xs[start:], 'word':es[start:],
                    'prefix':xs[:start], 'prefix_word':es[:start]}
        if abs(y) > big:
            return {'status':'height_cap', 'steps':len(xs)}
        seen[y] = len(xs)
        xs.append(y)
        y, e = step(y, d, m)
        es.append(e)
    return {'status':'step_cap', 'steps':len(xs)}


def canonical(w):
    w = tuple(w)
    return min(w[i:]+w[:i] for i in range(len(w)))


def decode(c,k,a,m=3):
    result=[]
    while k>1:
        z=c-m**(k-1)
        if z<=0 or z%2:
            return None
        e=(z & -z).bit_length()-1
        if e>a-k+1:
            return None
        result.append(e)
        c=z//2**e
        k-=1
        a-=e
    if c!=1 or a<1:
        return None
    return tuple(result+[a])
