"""Centered-grid tropical packets. All indices are rational recurrence indices."""

from __future__ import annotations

from flint import fmpz_mat

from .core import vp
from .exact import require
from .packet import assignment

G0 = (0, 4, 8, 12, 17, 22, 27, 33, 39, 45)


def S(i):
    return i * (i + 19) // 2


def G(i):
    b, r = divmod(i, 10)
    return 15 * b * b + (36 + 3 * r) * b + G0[r]


def exponents(i, r):
    k = (r + 1) // 2
    h = S(i + k + (r % 2 == 0)) - S(i)
    return (G(i + k) - G(i) + h, h)


def theta(r):
    return 13 * ((r + 1) // 2) + (10 if r % 2 == 0 else 0)


def least(n, shift):
    threshold = 2 * max(1, -shift + 20)
    cap = threshold + n
    inf = 10**100
    vals, counts, paths = ([], [], [])
    for r in range(n):
        rowvals, rowcounts, rowpaths = ([], [], [])
        best, ways, bestpath = (0, 1, ()) if r == 0 else (inf, 0, ())
        t = n - 1 - r
        for j in range(cap + 1):
            if r and j:
                if vals[j - 1] < best:
                    best, ways, bestpath = (vals[j - 1], counts[j - 1], paths[j - 1])
                elif vals[j - 1] == best:
                    ways += counts[j - 1]
            cost = exponents(shift + t, j)[0] + t * theta(j)
            rowvals.append(best + cost)
            rowcounts.append(ways)
            rowpaths.append(bestpath + (j,))
        vals, counts, paths = (rowvals, rowcounts, rowpaths)
    minimum = min(vals)
    inds = [j for j, v in enumerate(vals) if v == minimum]
    chosen = paths[inds[0]]
    require(
        len(chosen) == n and list(chosen) == sorted(set(chosen)),
        'exact obligation: len(chosen) == n and list(chosen) == sorted(set(chosen))',
    )
    require(chosen[-1] < cap, 'exact obligation: chosen[-1] < cap')
    return (minimum, sum((counts[j] for j in inds)), chosen)


def packet(n, shift, nodes, a=3, precision=128):
    cost = [[exponents(shift + i, r)[0] for r in nodes] for i in range(n)]
    minimum, ur, vc = assignment(cost)
    require(
        minimum == sum((cost[n - 1 - j][j] for j in range(n))),
        'exact obligation: minimum == sum((cost[n - 1 - j][j] for j in range(n)))',
    )
    mod = 1 << precision
    matrix = []
    for i in range(n):
        row = []
        for j, r in enumerate(nodes):
            e, h = exponents(shift + i, r)
            e -= ur[i] + vc[j]
            row.append(0 if e >= precision else pow(2, e, mod) * pow(a, -h, mod) % mod)
        matrix.append(row)
    det = int(fmpz_mat(matrix).det()) % mod
    vand = sum(((n - 1 - j) * theta(r) for j, r in enumerate(nodes)))
    return (minimum + vand, None if not det else vp(det, 2))
