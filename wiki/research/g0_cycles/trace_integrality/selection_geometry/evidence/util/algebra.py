"""Exact rational matrices in the full cyclic coefficient algebra."""
import json, math, sys
from fractions import Fraction as Fr
from itertools import combinations

def words(K, A):
    for cuts in combinations(range(1, A), K - 1):
        c = (0,) + cuts + (A,)
        yield tuple(c[i + 1] - c[i] for i in range(K))

def rho(e):  # coefficient of Y^(K-1-i) is 2^S_i; store as vector index i
    S = 0; out = []
    for x in e:
        out.append(S); S += x
    return out

def states(e, D):  # rational states Sigma^(i)/D for every rotation
    K = len(e); res = []
    for r in range(K):
        w = e[r:] + e[:r]; S = 0; s = 0
        for i, x in enumerate(w):
            s += 3 ** (K - 1 - i) * 2 ** S; S += x
        res.append(Fr(s, D))
    return res

def mulY(vec, K, A, c):
    # vec[i] is coefficient of Y^(K-1-i). Multiply by Y^c modulo Y^K=2^A.
    out = [Fr(0)] * K
    for i, a in enumerate(vec):
        p = K - 1 - i + c
        w = Fr(1)
        while p >= K:
            p -= K; w *= 2 ** A
        out[K - 1 - p] += a * w
    return out

def matQ(K, A, c, s):
    cols = []
    for j in range(K):
        v = [Fr(0)] * K; v[j] = Fr(1)
        cols.append([x / Fr(2) ** s for x in mulY(v, K, A, c)])
    return [[cols[j][i] for j in range(K)] for i in range(K)]

def mm(X, Y):
    n = len(X)
    return [[sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def inv(M):
    n = len(M); a = [row[:] + [Fr(int(i == j)) for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        p = next(r for r in range(col, n) if a[r][col] != 0)
        a[col], a[p] = a[p], a[col]
        pv = a[col][col]; a[col] = [x / pv for x in a[col]]
        for r in range(n):
            if r != col and a[r][col] != 0:
                f = a[r][col]; a[r] = [x - f * y for x, y in zip(a[r], a[col])]
    return [row[n:] for row in a]

def odd_den(M):
    d = 1
    for row in M:
        for x in row:
            q = x.denominator
            while q % 2 == 0: q //= 2
            d = d * q // math.gcd(d, q)
    return d
