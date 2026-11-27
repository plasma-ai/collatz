"""Counterexample tests and exact critical ternary Schur reduction.

Uses the full rational source head, not only its last two modes. The
Schur remainder test is finite; the accompanying argument supplies the
uniform congruence. Uses exact rational arithmetic.
"""

from __future__ import annotations

from digit_price import gd

check = gd.check
import sys
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(
    0,
    str(ROOT / 'wiki/theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence/util'),
)
import deformation as gd

Q, sh = (gd.Q, gd.sh)
r, q = (sh.csk.R, sh.csk.q)
c0, c1 = sh.csk.cs
z0, z1 = sh.csk.zs
C = 16 * sh.csk.C7
K = C * c1 * q / z1
rho = r * z1 * z1 / q
u = (z0 / z1) ** 2
d = c0 * z1 / (c1 * z0)
v = q ** (-2)
t = q * q / (3 * r * z1)


def det_word(a, n):
    return (
        fmpz_mat(
            n, n, [3 - gd.eps(a + i + j) for i in range(n) for j in range(n)]
        ).det()
        if n
        else 1
    )


def check_remainder(a, N, x):
    al = gd.heads(a + 2 * N - 2)
    H = fmpq_mat(
        N,
        N,
        [
            q ** (-4 * gd.ch2(k)) * (27 * x + al[k]) / (K * rho**k)
            for i in range(N)
            for j in range(N)
            for k in [a + i + j]
        ],
    )
    L = fmpq_mat(N, N, [0] * (N * N))
    L[0, 0] = 1
    L[1, 1] = 1
    L[1, 0] = -1
    for i in range(2, N):
        L[i, i] = 1
        L[i, i - 1] = -(1 + u)
        L[i, i - 2] = u
    B = L * H * L.transpose()
    A = fmpq_mat(2, 2, [B[i, j] for i in range(2) for j in range(2)])
    check(gd.vq(A.det(), 3) == 13 + 6 * a, 'prime_faces.py: gd.vq(A.det(),3)==13+6*a')
    n = N - 2
    if not n:
        return None
    E = fmpq_mat(n, 2, [B[i + 2, j] for i in range(n) for j in range(2)])
    F = fmpq_mat(2, n, [B[i, j + 2] for i in range(2) for j in range(n)])
    D = fmpq_mat(n, n, [B[i + 2, j + 2] for i in range(n) for j in range(n)])
    S = D - E * A.inv() * F
    err = []
    for i in range(n):
        for j in range(n):
            w = S[i, j] / (t * v**a * u * u * v ** (i + j)) - (
                3 - gd.eps(a - 1 + i + j)
            )
            if w:
                err.append(gd.vq(w, 3))
    check(min(err) >= 10, 'prime_faces.py: min(err)>=10')
    return min(err)
