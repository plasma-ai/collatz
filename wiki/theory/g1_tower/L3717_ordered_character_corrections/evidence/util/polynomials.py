"""Exact rational-character polynomials; all norms retain complete support."""

from collections import defaultdict
from fractions import Fraction as Q
from tools import Checker

checker = Checker(quiet=True)


def require(condition, description):
    if not checker.check(description, bool(condition)):
        raise ValueError(description)


def orbit(n, a=3, c=1, N=None):
    out, seen = ([], set())
    while len(out) < (N if N is not None else 100000):
        if N is None and n in seen:
            break
        seen.add(n)
        out.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return out


def mul(f, g):
    h = defaultdict(int)
    for (t, x), b in f.items():
        for (v, y), c in g.items():
            h[t + v, x * y] += b * c
    return {k: v for k, v in h.items() if v}


def norm(f):
    return sum((v * v for v in f.values()))


def inner(f, g):
    if len(f) > len(g):
        f, g = (g, f)
    return sum((v * g.get(k, 0) for k, v in f.items()))


def positive_weight(pair):
    """All positive time coefficients of the complete pair weight."""
    out = defaultdict(int)
    for f in pair:
        items = list(f.items())
        for (t, x), b in items:
            for (v, y), c in items:
                if v > t:
                    out[v - t, y / x] += b * c
    return {k: v for k, v in out.items() if v}


def gram(columns):
    """Exact coefficient dot products, using the complete row incidence."""
    rows = defaultdict(list)
    m = len(columns)
    for i, col in enumerate(columns):
        for key, value in col.items():
            rows[key].append((i, value))
    G = [[0] * m for _ in range(m)]
    for row in rows.values():
        for k, (i, b) in enumerate(row):
            for j, c in row[k:]:
                G[i][j] += b * c
    for i in range(m):
        for j in range(i):
            G[i][j] = G[j][i]
    return (G, len(rows))


def solve_bareiss(G, b):
    m = len(b)
    A = [row[:] + [rhs] for row, rhs in zip(G, b)]
    previous = 1
    for k in range(m - 1):
        pivot = A[k][k]
        if pivot <= 0:
            raise ArithmeticError("nonpositive SPD pivot")
        for i in range(k + 1, m):
            for j in range(k + 1, m + 1):
                numerator = pivot * A[i][j] - A[i][k] * A[k][j]
                value, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError("Bareiss division not exact")
                A[i][j] = value
            A[i][k] = 0
        previous = pivot
    x = [Q(0)] * m
    for i in range(m - 1, -1, -1):
        x[i] = (A[i][m] - sum((A[i][j] * x[j] for j in range(i + 1, m)))) / Q(A[i][i])
    for i, row in enumerate(G):
        if sum((v * z for v, z in zip(row, x))) != b[i]:
            raise ArithmeticError("normal equations failed")
    return x


def summary(x):
    return {"value": float(x), "exact": str(x)}


def independent_columns(candidates):
    pivots, selected = ({}, [])
    for original in candidates:
        col = {key: Q(value) for key, value in original.items()}
        while col:
            key = min(col)
            factor = col[key]
            if key not in pivots:
                pivots[key] = {k: v / factor for k, v in col.items()}
                selected.append(original)
                break
            for k, v in pivots[key].items():
                value = col.get(k, 0) - factor * v
                if value:
                    col[k] = value
                else:
                    col.pop(k, None)
    return selected
