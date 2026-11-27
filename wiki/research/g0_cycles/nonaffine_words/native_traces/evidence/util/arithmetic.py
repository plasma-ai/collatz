"""Exact cycle arithmetic and a minimum-preserving prefix sieve."""

from fractions import Fraction
from math import gcd


def need(ok, message):
    if not ok:
        raise ValueError(message)


def oddpart(x):
    return x // (abs(x) & -abs(x)) if x else 0


def step(x, d, m=3):
    y = m*x+d
    need(y != 0, 'nonzero literal row')
    e = (abs(y) & -abs(y)).bit_length()-1
    return y // (1 << e), e


def carry(w, m=3):
    c, b = 0, 1
    for e in w:
        c = m*c+b
        b <<= e
    return c


def literal(w, d, m=3):
    need(bool(w) and all(type(e) is int and e >= 1 for e in w), 'positive exponents')
    det = 2**sum(w)-m**len(w)
    num = d*carry(w, m)
    need(det and num % det == 0, 'full determinant admission')
    x = num//det
    xs = []
    for e in w:
        xs.append(x)
        x, a = step(x, d, m)
        need(a == e, 'literal valuation')
    need(x == xs[0] and len(set(xs)) == len(w), 'actual primitive closure')
    return xs


def halves(w):
    k, a = len(w), sum(w)
    if k % 2 or a % 2:
        return []
    t, r = k//2, a//2
    minus, plus = 2**r-3**t, 2**r+3**t
    out = []
    for i in range(k):
        u, v = (w+w)[i:i+t], (w+w)[i+t:i+k]
        if sum(u) == r:
            cu, cv = carry(u), carry(v)
            out.append(dict(cut=i, cu=cu, cv=cv,
                            minus=(cu+cv) % minus == 0,
                            plus=(cu-cv) % plus == 0))
    return out


def decode(c, k, b):
    original = c
    w = []
    for j in range(k-1, 0, -1):
        delta = c-3**j
        if delta <= 0 or delta % 2:
            return None
        e = (delta & -delta).bit_length()-1
        w.append(e)
        c = delta >> e
    last = b-sum(w)
    if c != 1 or last < 1:
        return None
    w.append(last)
    need(carry(w) == original, 'decoded carry')
    return w


def follow(n, d, m=3, cap=20000):
    seen, xs, w = {}, [], []
    x = n
    for _ in range(cap):
        if x in seen:
            i = seen[x]
            return dict(transient=i, anchor=x, word=w[i:],
                        K=len(xs)-i, M=max(abs(y) for y in xs[i:]))
        need(x and abs(x).bit_length() <= 256, 'orbit guard exhausted')
        seen[x] = len(xs)
        xs.append(x)
        x, a = step(x, d, m)
        w.append(a)
    raise ValueError('literal closing cap exhausted')


def beta(k):
    a = (3**k).bit_length()
    lo, hi = 0, 1
    while (3*hi+1)**k >= 2**a*hi**k:
        hi *= 2
    while hi-lo > 1:
        b = (hi+lo)//2
        if (3*b+1)**k < 2**a*b**k:
            hi = b
        else:
            lo = b
    return hi


def prefix_sieve(depth):
    todo = [(0, 1, 1, 0, None)]
    result = []
    while todo:
        s, r, a, c, ceiling = todo.pop()
        if s == depth:
            result.append((r, ceiling))
            continue
        need((a*r+c) % (1 << s) == 0, 'prefix integer division')
        odd = ((a*r+c) >> s) & 1
        aa, cc = (3*a, 3*c+(1 << s)) if odd else (a, c)
        ss = s+1
        if aa < (1 << ss):
            h = Fraction(cc, (1 << ss)-aa)
            ceiling = h if ceiling is None else min(ceiling, h)
        todo.extend(((ss, r, aa, cc, ceiling),
                     (ss, r+(1 << ss), aa, cc, ceiling)))
    return result


def least_period(d, cap, bounds, leaves=None, depth=0):
    limit = d*max(bounds[1:cap+1])
    least, cycles = cap+1, []
    if leaves is None:
        streams = [range(1, limit, 2)]
    else:
        mod = 1 << (depth+1)
        streams = []
        for r, h in leaves:
            top = limit-1
            if h is not None:
                top = min(top, d*h.numerator//h.denominator)
            streams.append(range(d*r % mod, top+1, mod))
    for stream in streams:
        for n in stream:
            if n % 3 == 0:
                continue
            x, clock = n, 0
            for k in range(1, min(least, cap)+1):
                x, a = step(x, d)
                clock += a
                if x == n:
                    if not (k == 1 and clock == 2):
                        if k < least:
                            least, cycles = k, []
                        if k == least:
                            cycles.append((n, k, clock))
                    break
                if x < n:
                    break
    return (least if least <= cap else 0), sorted(cycles)


def conductor(w):
    det = abs(2**sum(w)-3**len(w))
    return det//gcd(det, carry(w))
