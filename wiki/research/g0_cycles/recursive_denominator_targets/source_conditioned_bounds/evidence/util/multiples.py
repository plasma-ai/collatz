"""Exact coprime polynomial arithmetic and fraction-free determinants."""
import sys
from fractions import Fraction
from math import gcd
from itertools import combinations

def comps(A, K):
    for cuts in combinations(range(1, A), K - 1):
        prev = 0; w = []
        for c in cuts + (A,):
            w.append(c - prev); prev = c
        yield tuple(w)

def canon(w):
    return min(w[i:] + w[:i] for i in range(len(w)))

def poly(w, K, A):
    if gcd(K, A) != 1:
        raise ValueError("coprime counts required")
    S = 0; d = []
    for i, e in enumerate(w):
        d.append(K * S - A * i); S += e
    m = min(x // K for x in d)
    c = [0] * K
    for x in d:
        r = x % K; q = x // K - m
        if c[r] != 0:
            raise ValueError("coprime normalization requires distinct residues")
        c[r] = 2 ** q
    return c

def mulmat(c, K):
    # column j = coefficients of P * theta^j
    M = [[0] * K for _ in range(K)]
    for j in range(K):
        for r, a in enumerate(c):
            s = r + j
            if s >= K:
                M[s - K][j] += 2 * a
            else:
                M[s][j] += a
    return M

def det(M):
    M = [row[:] for row in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]; sign = -sign; break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = M[i][j] * M[k][k] - M[i][k] * M[k][j]
                quotient, remainder = divmod(value, prev)
                if remainder:
                    raise ValueError("nonexact Bareiss division")
                M[i][j] = quotient
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def free6(n):
    n = abs(n)
    if n == 0:
        return 0
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n

def solve(M, v):
    n = len(M)
    A = [[Fraction(x) for x in row] + [Fraction(y)] for row, y in zip(M, v)]
    for k in range(n):
        p = next(i for i in range(k, n) if A[i][k] != 0)
        A[k], A[p] = A[p], A[k]
        for i in range(n):
            if i != k and A[i][k] != 0:
                f = A[i][k] / A[k][k]
                A[i] = [a - f * b for a, b in zip(A[i], A[k])]
    return [A[i][n] / A[i][i] for i in range(n)]

def smooth6(q):
    return free6(q.denominator) == 1
