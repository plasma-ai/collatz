"""First Cauchy--Binet packet versus the next packet, with exact valuations."""

from __future__ import annotations
from flint import fmpz_mat
from .core import tape, vp


def assignment(cost):
    n = len(cost)
    u, v, p, way = ([0] * (n + 1), [0] * (n + 1), [0] * (n + 1), [0] * (n + 1))
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [10**100] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = (p[j0], 10**100, 0)
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = (cur, j0)
                    if minv[j] < delta:
                        delta, j1 = (minv[j], j)
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    if not all((cost[i][j] >= u[i + 1] + v[j + 1] for i in range(n) for j in range(n))):
        raise ValueError(
            'Exact evidence obligation failed: all((cost[i][j] >= u[i + 1] + v[j + 1] for i in range(n) for j in range(n)))'
        )
    if not sum((cost[p[j] - 1][j - 1] for j in range(1, n + 1))) == -v[0]:
        raise ValueError(
            'Exact evidence obligation failed: sum((cost[p[j] - 1][j - 1] for j in range(1, n + 1))) == -v[0]'
        )
    return (-v[0], u[1:], v[1:])


def packet(n, nodes, a=3, precision=128, include_matrix=False):
    d, g = tape(10, 3 * n + 10)
    S, G = ([0], [0])
    for di, gi in zip(d, g):
        S.append(S[-1] + di)
        G.append(G[-1] + gi)

    def exponents(i, r):
        k = (r + 1) // 2
        h = S[i + k + (r % 2 == 0)] - S[i]
        e = G[i + k] - G[i] + h
        return (e, h)

    cost = [[exponents(i, r)[0] for r in nodes] for i in range(n)]
    minimum, ur, vc = assignment(cost)
    mod = 1 << precision
    matrix = []
    for i in range(n):
        row = []
        for j, r in enumerate(nodes):
            e, h = exponents(i, r)
            e -= ur[i] + vc[j]
            row.append(0 if e >= precision else pow(2, e, mod) * pow(a, -h, mod) % mod)
        matrix.append(row)
    value = int(fmpz_mat(matrix).det()) % mod
    extra = None if not value else vp(value, 2)
    nodevals = [13 * ((r + 1) // 2) + (10 if r % 2 == 0 else 0) for r in nodes]
    vand = sum(((n - 1 - j) * x for j, x in enumerate(nodevals)))
    if include_matrix:
        return (minimum + vand, matrix, cost, ur, vc)
    return (minimum + vand, extra)
