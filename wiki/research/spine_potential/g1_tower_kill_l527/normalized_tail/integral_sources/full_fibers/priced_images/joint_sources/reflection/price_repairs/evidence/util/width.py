"""Exact first tests for a four-state free-width coefficient price bound.

This computes assignment maxima and prescribed divisors, not an image census
or a lower bound on actual short-vector height.
"""

from __future__ import annotations

import json
from math import gcd

from flint import fmpz_mat

from .checks import require


def e(k, complement=0):
    answer = k * (k + 1) // 2 - sum((j.bit_count() % 2 for j in range(k)))
    return k * k - answer if complement else answer


def matching(weights):
    n, m = (len(weights), len(weights[0]))
    u = [0] * (n + 1)
    v = [0] * (m + 1)
    p = [0] * (m + 1)
    way = [0] * (m + 1)
    infinity = 10**12
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [infinity] * (m + 1)
        used = [False] * (m + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = infinity
            j1 = 0
            for j in range(1, m + 1):
                if not used[j]:
                    cost = -weights[i0 - 1][j - 1]
                    cur = cost - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(m + 1):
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
    ans = sum((weights[p[j] - 1][j - 1] for j in range(1, m + 1) if p[j]))
    require('width: ans > -infinity // 2', ans > -infinity // 2)
    return ans


def matrix(h, r, f, b):
    N = h + r
    rows = []
    weights = []
    totalE = 0
    for side, indices, state in ((0, range(h), f), (1, range(N - h + 1, N + 1), b)):
        for n in indices:
            distance = n if side == 0 else N - n
            E = e(distance, state)
            totalE += E
            row = [0] * (2 * N + 2)
            weight = [-(10**12)] * (2 * N + 2)
            row[N + 1 + n] = 2 * 3**E
            weight[N + 1 + n] = 0
            js = range(n) if side == 0 else range(n, N + 1)
            for j in js:
                ed = e(abs(j - n), state)
                row[j] = (-1 if side == 0 else 1) * (1 << ed) * 3 ** (E - ed)
                weight[j] = ed
            common = gcd(*row)
            rows.append([x // common for x in row])
            weights.append(weight)
    return (rows, weights, totalE)


def val(x, p):
    if not x:
        return 10**9
    result = 0
    while x % p == 0:
        x //= p
        result += 1
    return result


def assignments():
    count = 0
    for h in range(2, 25):
        for r in (0, h // 3, h - 1):
            for f in (0, 1):
                for b in (0, 1):
                    rows, weights, totalE = matrix(h, r, f, b)
                    W = matching(weights)
                    predicted = sum((e(k, f) + e(k, b) for k in range(h - 1, 0, -2)))
                    require('width: W == predicted', W == predicted)
                    sigma = sum(((-1) ** (j.bit_count() % 2) for j in range(h // 2)))
                    closed = h * (h * h - 1) // 6
                    if h % 2 == 0:
                        closed += (1 - f - b) * sigma
                    require('width: predicted == closed', predicted == closed)
                    count += 1
    print(json.dumps(dict(kind='assignment_formula', cases=count)), flush=True)
    for h, r in ((4, 0), (4, 1), (6, 1), (8, 2)):
        for f in (0, 1):
            for b in (0, 1):
                rows, weights, totalE = matrix(h, r, f, b)
                W = matching(weights)
                hn = fmpz_mat(rows).transpose().hnf()
                rank = sum(
                    (any((hn[i, j] for j in range(2 * h))) for i in range(hn.nrows()))
                )
                if rank < 2 * h:
                    print(
                        json.dumps(
                            dict(kind='singular', h=h, r=r, f=f, b=b, rank=rank)
                        ),
                        flush=True,
                    )
                    continue
                g = 1
                for j in range(2 * h):
                    g *= int(hn[j, j])
                require('width: g', g)
                vg = val(abs(g), 3)
                require('width: vg >= totalE - W', vg >= totalE - W)
                print(
                    json.dumps(
                        dict(
                            kind='minor_content',
                            h=h,
                            r=r,
                            f=f,
                            b=b,
                            Gamma=totalE - W,
                            v3g=vg,
                            W=W,
                        )
                    ),
                    flush=True,
                )


def divisor(anchor, h, r):
    N = h + r
    rows, _, _ = matrix(h, r, 0, 0)
    hn, trans = fmpz_mat(rows).transpose().hnf(transform=True)
    require(
        'width: trans * fmpz_mat(rows).transpose() == hn',
        trans * fmpz_mat(rows).transpose() == hn,
    )
    kernel = [
        [int(trans[i, j]) for j in range(2 * N + 2)]
        for i in range(2 * N + 2)
        if not any((hn[i, j] for j in range(2 * h)))
    ]
    require('width: len(kernel) == 2 * r + 2', len(kernel) == 2 * r + 2)
    S = T = E = 0
    for j in range(anchor):
        dj = 6 + j + j.bit_count() % 2
        E = 3**dj * E + (1 << T)
        S += dj
        T += 1 + 7 + j + (j + 1).bit_count() % 2
    d = 6 + anchor + anchor.bit_count() % 2
    G = (d - 1) * h - e(h)
    require('width: G <= S', G <= S)
    powers = [(1 << d * j) * 3 ** ((d - 1) * (N - j)) for j in range(N + 1)]
    values = []
    for vec in kernel:
        ae = sum((vec[j] * powers[j] for j in range(N + 1)))
        be = sum((vec[N + 1 + j] * powers[j] for j in range(N + 1)))
        U = 3**S * ae
        V = E * ae + (1 << T - d) * be
        content = gcd(U, V)
        require(
            'width: content and content % 3 ** G == 0', content and content % 3**G == 0
        )
        values.append(val(content, 3))
    print(
        json.dumps(
            dict(kind='prefix_divisor', anchor=anchor, h=h, r=r, G=G, v3contents=values)
        ),
        flush=True,
    )
