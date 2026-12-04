"""Exact word numerators, signed insertion certificates and rational phases."""
from fractions import Fraction as F
from math import gcd
from itertools import combinations, product

def data(W):
    a, s, q = (1, 0, 1)
    for c in W:
        if c == 1:
            a, s = (3 * a, 3 * s + q)
        q *= 2
    return (a, s, q)

def phases(W, d=1):
    a, s, q = data(W)
    x = F(d * s, q - a)
    xs = []
    for c in W:
        xs.append(x)
        x = (3 * x + d) / 2 if c == 1 else x / 2
    if not x == xs[0]:
        raise RuntimeError('x == xs[0]')
    return xs

def native(W, d=1):
    xs = phases(W, d)
    return all((x > 0 and x.denominator == 1 and (x.numerator % 2 == c) for x, c in zip(xs, W)))

def w_(s):
    return [int(c) for c in s]

def s_(W):
    return ''.join(map(str, W))

def build(source, n, slots):
    """slots: list of (cut, block) in temporal order; cut in [0, n*p]."""
    src = source * n
    W, loc = ([], 0)
    for c, u in slots:
        W += src[loc:c]
        W += list(u)
        loc = c
    W += src[loc:]
    return W

def cert(source, d, n, slots):
    p = len(source)
    xs = phases(source, d)
    W = build(source, n, slots)
    A, S, Q = data(W)
    Dp = Q - A
    blocks = [data(u) for _, u in slots]
    N = F(0)
    src = source * n
    for j, (c, u) in enumerate(slots):
        a, s, q = blocks[j]
        H = (q - a) * xs[c % p] - d * s
        kap = 1
        for t in blocks[:j]:
            kap *= t[2]
        for t in blocks[j + 1:]:
            kap *= t[0]
        kap *= 2 ** c * 3 ** sum(src[c:])
        N += kap * H
    ys = phases(W, d)
    if not Dp * (xs[0] - ys[0]) == N:
        raise RuntimeError('Dp * (xs[0] - ys[0]) == N')
    return (W, Dp, N, ys)

def least_period(W):
    L = len(W)
    for q in range(1, L + 1):
        if L % q == 0 and W == W[q:] + W[:q]:
            return q
    return L

def christoffel(p, k):
    return [(i + 1) * k // p - i * k // p for i in range(p)]

def rotations(W):
    return [W[i:] + W[:i] for i in range(len(W))]

def canon(W):
    return min((s_(r) for r in rotations(W)))
