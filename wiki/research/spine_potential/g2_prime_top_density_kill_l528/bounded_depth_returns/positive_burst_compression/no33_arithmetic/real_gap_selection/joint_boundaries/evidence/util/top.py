"""Exact top-chart checks and modular original-pair filtration screens."""

from __future__ import annotations

from core import phi_bits, require
from flint import ctx, fmpz_mat

ctx.threads = 1
P = 2**61 - 1


def top(n, bits):
    ph = phi_bits(n, bits)
    s = [(4 * n * n + 4 * n * k - 3 * k * k) // 4 for k in range(2 * n + 1)]
    b = []
    for j in range(n):
        row = [s[k] + ph[n - j - k] for k in range(2 * n + 1)]
        require(row[2 * j] == max(row), 'Exact check: row[2 * j] == max(row)')
        b.append([max(row) - v for v in row])
    ev = list(range(0, 2 * n, 2))
    fr = [k for k in range(2 * n + 1) if k not in ev]
    A = fmpz_mat([[int(row[k] == 0) for k in ev] for row in b])
    require(A.det() == 1, 'Exact check: A.det() == 1')
    for j in range(n - 1):
        require(
            A[j, j + 1] * A[j + 1, j] == 0,
            'Exact check: A[j, j + 1] * A[j + 1, j] == 0',
        )
    inv = A.inv()
    require(
        all(abs(int(inv[i, j])) <= 1 for i in range(n) for j in range(n)),
        'Exact check: all((abs(int(inv[i, j])) <= 1 for i in range(n) for j in range(n)))',
    )
    C = fmpz_mat([[int(row[k] == 0) for k in fr] for row in b])
    V = inv * C
    require(
        all(abs(V[i, j]) <= 2 for i in range(n) for j in range(n + 1)),
        'Exact check: all((abs(V[i, j]) <= 2 for i in range(n) for j in range(n + 1)))',
    )
    beta = [0]
    for j in range(n - 1):
        beta.append(beta[-1] + b[j + 1][2 * j] - b[j][2 * j + 2])
    for j in range(n):
        for l in range(n):
            r = abs(l - j)
            e = 2 * b[j][2 * l] + beta[l] - beta[j]
            lo = 0 if r == 0 else 1 if r == 1 else 5 if r == 2 else 2 * r * (r - 2)
            require(e >= lo, (n, j, l, e, lo))
    return b
