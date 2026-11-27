"""Exact exhaustive screens for universal profile rank and bottom jets."""

from __future__ import annotations

from flint import nmod_mat


def system(n, ph, t):
    coords = [
        (k, j)
        for k in range(2 * n + 1)
        for j in range(
            (4 * n * n - k * k + 3) // 4,
            (4 * n * n + 4 * n * k - 3 * k * k) // 4 + t + 1,
        )
    ]
    rows = {}
    for v, (k, j) in enumerate(coords):
        for i in range(1, n + 1):
            key = (i, j + ph[i - k])
            rows[key] = rows.get(key, 0) ^ 1 << v
    return (coords, rows)


def rk2(rows):
    piv = {}
    for v in rows:
        while v:
            p = v.bit_length() - 1
            if p in piv:
                v ^= piv[p]
            else:
                piv[p] = v
                break
    return len(piv)


def rankp(rows, N):
    A = nmod_mat(len(rows), N, 2**61 - 1)
    for i, r in enumerate(rows):
        while r:
            b = r & -r
            A[i, b.bit_length() - 1] = 1
            r -= b
    return A.rank()
