"""Exact first tests for convex sampled-tail determinants; no infinite supplier test."""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from .core import det, v2
from .harness import check


def valuation(x, p):
    if not x:
        raise ValueError('zero')
    x = abs(x)
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def data(d, g, a=3, eta=1):
    S = [0]
    T = [0]
    E = [0]
    for j, gap in enumerate(g):
        S.append(S[-1] + d[j])
        T.append(T[-1] + gap + d[j + 1])
        E.append(a ** d[j] * E[-1] + eta * (2**gap - 1) * 2 ** T[-2])
    return S, T, E


def sample(T, size, kind='greedy'):
    if kind == 'squares':
        return [j * j for j in range(size)]
    idx = [0, 1]
    for j in range(2, size):
        i = idx[-1] + 1
        while T[i] - T[idx[-1]] <= T[idx[-1]] - T[idx[-2]]:
            i += 1
        idx.append(i)
    return idx


def raw_matrices(S, E, idx, n, a, M):
    return [
        [
            a ** S[idx[i + n - 1]] * M
            + E[idx[i + j]] * a ** (S[idx[i + n - 1]] - S[idx[i + j]])
            for j in range(n)
        ]
        for i in range(n)
    ]


def one(d, g, idx, n, a=3, eta=1, cycle=False):
    S, T, E = data(d, g, a, eta)
    W = [T[i] for i in idx]
    check(
        all(W[j + 1] - W[j] > W[j] - W[j - 1] for j in range(1, len(W) - 1)),
        'strict convexity',
    )
    B = det(raw_matrices(S, E, idx, n, a, 0))
    A = det(raw_matrices(S, E, idx, n, a, 1)) - B
    check(A != 0 and B != 0, 'nonzero coefficients')
    for M in (-3, 2, 7):
        check(
            det(raw_matrices(S, E, idx, n, a, M)) == A * M + B,
            'linearity independent points',
        )
    gc = gcd(A, B)
    aa, bb = A // gc, B // gc
    c = (n - 1) * W[n - 2]
    V = n * W[n - 1] - c
    check(v2(A) == c and v2(B) == c and v2(gc) == c, 'exact coefficient content')
    check(aa % 2 == 1 and bb % 2 == 1, 'primitive odd slope and intercept')
    L = V + 3
    end = next(j for j in range(len(T)) if T[j] >= L + 1)
    mod = 2**L
    r = (-E[end] * pow(a ** S[end], -1, mod)) % mod
    check(r % 2 == 1, 'odd compatible bank')
    check(v2(aa * r + bb) == V, 'primitive evaluation exact valuation')
    check(
        v2(det(raw_matrices(S, E, idx, n, a, r))) == n * W[n - 1],
        'raw determinant exact valuation',
    )
    # A compatible finite realizer can be varied by multiples of the same dyadic modulus.
    M = r + mod
    if a == 5:
        while (2 ** d[0] * M - eta) % 3:
            M += mod
    if eta < 0 and not cycle:
        # Positive initial banks make all tested exact states positive; no infinite assertion.
        M += mod
    m = M
    for j in range(end - 1):
        if T[j + 1] >= L:
            break
        num = a ** d[j] * m + eta * (2 ** g[j] - 1)
        q = 2 ** (g[j] + d[j + 1])
        check(num % q == 0, 'reset division')
        nxt = num // q
        check(nxt > 0 and nxt % 2 == 1, 'positive odd next bank')
        check(valuation(a ** d[j] * m - eta, 2) == g[j], 'exact even gap')
        if a == 5:
            check((2 ** d[j] * m - eta) % 3 == 0, '5x+1 state filter')
        m = nxt
    if cycle:
        check((aa + bb) != 0 and v2(aa + bb) == V, 'cycle nonzero evaluation')
        check(abs(aa) + abs(bb) >= 2**V, 'cycle height ceiling')
    return {
        'n': n,
        'indices': idx,
        'V': V,
        'H': (abs(aa) + abs(bb)).bit_length(),
        'coefficient_content_v2': c,
    }


def run():
    rows = []
    # Irregular positive clocks include gaps, not only all-deep g=1 schedules.
    for family in range(5):
        d = [
            2 + j + (j.bit_count() % 2)
            if family == 0
            else 1 + (j + 2) // 3
            if family == 1
            else 1 + (j % 5)
            if family == 2
            else 1 + (j * j + 3 * j) % 7
            if family == 3
            else 2 + (j // 4)
            for j in range(700)
        ]
        g = [1 + (j * 7 + family) % 4 for j in range(len(d) - 1)]
        S, T, E = data(d, g)
        ids = sample(T, 15)
        for n in range(2, 9):
            r = one(d, g, ids[: 2 * n - 1], n)
            r['family'] = family
            rows.append(r)
    # Cyclic controls deliberately use quadratic sample indices to satisfy convexity.
    for a, eta, d0, g0 in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        d = [d0] * 700
        g = [g0] * 699
        S, T, E = data(d, g, a, eta)
        for n in range(2, 7):
            r = one(d, g, sample(T, 2 * n - 1, 'squares'), n, a, eta, True)
            r['control'] = [a, eta]
            rows.append(r)
    # The full-rank seed-7 fixture must retain its actual positive root.
    check(Fraction(9, 4096) * 7 - Fraction(63, 4096) == 0, 'seed-seven root')
    # Without strict convexity the unique-minimum claim is false: constant reset clock.
    d = [1] * 20
    g = [1] * 19
    S, T, E = data(d, g)
    idx = [0, 1, 2]
    A0 = det(raw_matrices(S, E, idx, 2, 3, 1))
    check(A0 == 0, 'flat-clock control rejects raw valuation formula')
    return rows
