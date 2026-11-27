"""Exact cyclotomic divisibility of the full Thue determinant pencil."""

from __future__ import annotations

import json

from flint import fmpz_mat, fmpz_poly

from .checks import require
from .determinant import run as margin
from .polynomial_content import run as polynomial_content


def tau(j):
    return j.bit_count() % 2


def full_rank(n, h, m, X):
    modulus = fmpz_poly.cyclotomic(m)
    degree = modulus.degree()
    q = fmpz_poly([0, 1])
    powers = [fmpz_poly([1])]
    for j in range(1, m):
        powers.append(powers[-1] * q % modulus)
    J = (h + 1) * (n - 1)
    p = 0
    ws = []
    prefix = fmpz_poly([])
    for j in range(J + 1):
        prefix += (1 << j) * powers[-p % m]
        ws.append(powers[p % m] * (X - prefix) % modulus)
        p += 6 + j + tau(j)
    rows = [[0] * (degree * n) for _ in range(degree * n)]
    for i in range(n):
        for j in range(n):
            element = ws[i + h * j]
            for a in range(degree):
                col = element * powers[a] % modulus
                for b in range(degree):
                    rows[i * degree + b][j * degree + a] = int(col[b])
    return fmpz_mat(rows).rank() // degree


def run():
    for n, m in (
        (5, 2),
        (5, 6),
        (9, 2),
        (9, 4),
        (9, 12),
        (17, 2),
        (17, 8),
        (17, 24),
        (33, 2),
        (33, 16),
    ):
        ranks = [full_rank(n, 3, m, X) for X in range(n + 1)]
        require('cyclotomic: max(ranks) < n', max(ranks) < n)
        print(
            json.dumps(
                dict(
                    kind='exact_divisibility',
                    n=n,
                    h=3,
                    m=m,
                    max_rank=max(ranks),
                    X_count=n + 1,
                )
            ),
            flush=True,
        )
    for n in (5, 9):
        print(json.dumps(polynomial_content('thue', 6, n, 3, 0)), flush=True)
    for n in (5, 9, 17):
        print(json.dumps(margin('thue', 6, n, 3, 0)), flush=True)
