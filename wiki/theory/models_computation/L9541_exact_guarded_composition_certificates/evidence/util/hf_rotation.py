"""Integer-certified rotation arithmetic; floats only propose an order."""
from functools import lru_cache
from math import log2
L = log2(3)

def sub(u, v):
    return (u[0] - v[0], u[1] - v[1])

def val(u):
    return u[0] + u[1] * L

@lru_cache(None)
def sign(a, b):
    if not a:
        return (b > 0) - (b < 0)
    if not b:
        return (a > 0) - (a < 0)
    if a > 0 and b > 0:
        return 1
    if a < 0 and b < 0:
        return -1
    if a > 0:
        x, y = (1 << a, 3 ** (-b))
    else:
        x, y = (3 ** b, 1 << -a)
    return (x > y) - (x < y)

def cmp(u, v):
    return sign(*sub(u, v))

@lru_cache(None)
def points(n):
    out = [(0, 0)]
    p = 1
    for j in range(1, n):
        p *= 3
        out.append((p.bit_length(), -j))
    out.sort(key=val)
    if not out[0] == (0, 0):
        raise ValueError('exact evidence condition failed')
    if not all((cmp(a, b) < 0 for a, b in zip(out, out[1:]))):
        raise ValueError('exact evidence condition failed')
    if not cmp(out[-1], (1, 0)) < 0:
        raise ValueError('exact evidence condition failed')
    return tuple(out)

@lru_cache(None)
def maxgap(n):
    pp = points(n)
    gg = [sub(b, a) for a, b in zip(pp, pp[1:] + ((1, 0),))]
    mx = max(gg, key=val)
    if not all((cmp(g, mx) <= 0 for g in gg)):
        raise ValueError('exact evidence condition failed')
    return mx

def code(boundary, k, side):
    a, b = boundary
    if not (a >= 0 and b <= 0):
        raise ValueError('exact evidence condition failed')
    num, den = (1 << a, 3 ** (-b))

    def height():
        v = (num // den).bit_length() - 1
        return v - (side == 'left' and num == den * (1 << v))
    h = height()
    out = []
    for i in range(k):
        num *= 3
        nh = height()
        if not nh - h in [1, 2]:
            raise ValueError('exact evidence condition failed')
        out.append('A' if nh - h == 1 else 'B')
        h = nh
    return ''.join(out)

def descriptor(w):
    P, Q, C = (1, 1, 0)
    for c in w:
        p = 2 if c == 'A' else 4
        C = p * C + (Q if c == 'B' else 0)
        P *= p
        Q *= 3
    return (P, Q, C)

def concat(u, v):
    P, Q, C = u
    p, q, c = v
    return (p * P, q * Q, p * C + Q * c)
