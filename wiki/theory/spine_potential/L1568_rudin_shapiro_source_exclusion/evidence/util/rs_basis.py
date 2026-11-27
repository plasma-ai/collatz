"""Exact approximants for (1,Rudin-Shapiro,Rudin-Shapiro(-X))."""

from functools import reduce
from math import gcd


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(a, b):
    return trim(
        [
            (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))
        ]
    )


def scale(a, c):
    return trim([x * c for x in a])


def mul(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            o[i + j] += x * y
    return trim(o)


def deg(row):
    return max(len(x) - 1 for x in row)


def primitive(row):
    g = reduce(gcd, (abs(v) for p in row for v in p), 0)
    return [[v // g for v in p] for p in row]


def subrow(a, b, da, db):
    return primitive([add(scale(x, db), scale(y, -da)) for x, y in zip(a, b)])


def rs(n):
    return 1 - 2 * ((n & (n >> 1)).bit_count() % 2)


def dotcoeff(row, seq, k):
    return sum(
        v * seq[j][k - i]
        for j, p in enumerate(row)
        for i, v in enumerate(p)
        if 0 <= k - i < len(seq[j])
    )


def basis(w):
    seq = [
        [1] + [0] * (2 * w + 20),
        [rs(n) for n in range(2 * w + 21)],
        [(-1) ** n * rs(n) for n in range(2 * w + 21)],
    ]
    Q = [[[int(i == j)] for j in range(3)] for i in range(3)]
    for k in range(w):
        ds = [dotcoeff(r, seq, k) for r in Q]
        piv = min((i for i, d in enumerate(ds) if d), key=lambda i: (deg(Q[i]), i))
        old = Q[piv]
        for j in range(3):
            if j != piv and ds[j]:
                Q[j] = subrow(Q[j], old, ds[j], ds[piv])
        Q[piv] = [[0] + p for p in old]
    Q.sort(key=deg)
    det = [0]
    for a, b, c, s in [
        (0, 1, 2, 1),
        (1, 2, 0, 1),
        (2, 0, 1, 1),
        (2, 1, 0, -1),
        (1, 0, 2, -1),
        (0, 2, 1, -1),
    ]:
        det = add(det, scale(mul(mul(Q[0][a], Q[1][b]), Q[2][c]), s))
    orders = []
    for row in Q:
        coeff = [dotcoeff(row, seq, k) for k in range(2 * w + 1)]
        order = next(i for i, c in enumerate(coeff) if c)
        if order < w:
            raise ValueError('contact')
        orders.append([order, coeff[order]])
    if [i for i, x in enumerate(det) if x] != [w]:
        raise ValueError('det not monomial')
    return dict(
        w=w,
        rows=Q,
        degrees=[deg(r) for r in Q],
        orders=orders,
        det=det[w],
        norms=[sum(abs(x) for p in r for x in p) for r in Q],
    )
