"""Exact word arithmetic; no assertions are disabled by optimized Python."""
from math import gcd


def need(condition, message):
    if not condition:
        raise ValueError(message)


def carry(word, multiplier=3):
    c = clock = 0
    for exponent in word:
        need(exponent >= 1, 'positive exponent')
        c = multiplier*c + (1 << clock)
        clock += exponent
    return c


def determinant(word, multiplier=3):
    return (1 << sum(word))-multiplier**len(word)


def conductor(word, multiplier=3):
    d = determinant(word, multiplier)
    return abs(d)//gcd(d, carry(word, multiplier))


def orbit(word, forcing=None, multiplier=3):
    den = determinant(word, multiplier)
    if forcing is None:
        forcing = conductor(word, multiplier)
    numerator = forcing*carry(word, multiplier)
    need(numerator % den == 0, 'full fixed-point admission')
    x = numerator//den
    start = x
    result = []
    for e in word:
        need(x > 0 and x % 2 == 1, 'positive odd phase')
        result.append(x)
        n = multiplier*x+forcing
        need(n > 0 and n % (1 << e) == 0, 'literal edge divisibility')
        x = n >> e
        need(x % 2 == 1, 'exact odd valuation')
    need(x == start, 'literal cyclic closure')
    return result


def period(word):
    w = tuple(word)
    return next(p for p in range(1, len(w)+1)
                if len(w) % p == 0 and w == w[:p]*(len(w)//p))


def compositions(k, a):
    if k == 1:
        if a >= 1:
            yield (a,)
        return
    for e in range(1, a-k+2):
        for tail in compositions(k-1, a-e):
            yield (e,)+tail


def balanced(k, a):
    return tuple((j+1)*a//k-j*a//k for j in range(k))


def canonical(word):
    w = tuple(word)
    return min(w[i:]+w[:i] for i in range(len(w)))


def blocks(u, v, w):
    source = (1,)+(2,)*(u+1)+(5,)+(1,)*v+(4,)+(1,)*(w+3)+(2,)
    target = (1,)+(2,)*u+(3,)+(1,)*(v+2)+(2,5)+(1,)*w+(3,1)
    return source, target


def transition(state, e, f, multiplier=3):
    a, b, c = state
    t = min(a+e, b+f)
    n = multiplier*c+(1 << a)-(1 << b)
    need(n % (1 << t) == 0, 'integral carry transition')
    return (a+e-t, b+f-t, n >> t)


def v2(n):
    need(n > 0, 'valuation of positive integer')
    return (n & -n).bit_length()-1


def step(x, d, multiplier=3):
    n = multiplier*x+d
    e = v2(n)
    return n >> e, e


def decode(c, k, a):
    result = []
    while k > 1:
        diff = c-3**(k-1)
        if diff <= 0 or diff % 2:
            return None
        e = v2(diff)
        if e > a-k+1:
            return None
        result.append(e)
        c = diff >> e
        k -= 1
        a -= e
    if c != 1 or a < 1:
        return None
    return tuple(result+[a])
