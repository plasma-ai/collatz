"""First test of the module-Gelfond height conjecture on the terminal kernel K_L.
Saturated integral kernel of the coefficient system, LLL, heights, odd class, entire price.
"""

from __future__ import annotations

import flint

from .indices import exponents, words


def setup(n, name):
    w = (
        words(20 * n + 10)[name]
        if name in ('tm', 'p1010010101', 'fib', 'rnd1', 'rnd2', 'rnd3')
        else None
    )
    if name.startswith('alt'):
        a = int(name[3:])
        w = [(j + a) % 2 for j in range(20 * n + 10)]
    M = 18 * n
    c0 = n // 2 + 1
    c = c0 + int(w[M - c0 : M + 2 - c0] == [1, 0])
    cols = list(range(c, 2 * n + 1))
    ee = exponents(w[M + 1 - 2 * n : M + n], n)
    U = [[ee[i - k + 2 * n - 1] for k in cols] for i in range(1, n + 1)]
    return (c, cols, U)


def eqmat(U, L):
    n = len(U)
    m = len(U[0])
    mu = max((max(r) for r in U))
    E = flint.fmpz_mat(n * (L + mu + 1), m * (L + 1))
    for i in range(n):
        for kk in range(m):
            u = U[i][kk]
            for e in range(L + 1):
                E[i * (L + mu + 1) + u + e, kk * (L + 1) + e] = 1
    return E


def sat_kernel(U, L):
    E = eqmat(U, L)
    X, k = E.nullspace()
    N = E.ncols()
    Bt = flint.fmpz_mat(k, N, [int(X[i, j]) for j in range(k) for i in range(N)]).lll()
    Nm = Bt.transpose()
    H = Nm.hnf()
    Hk = flint.fmpz_mat(k, k, [int(H[i, j]) for i in range(k) for j in range(k)])
    Z = flint.fmpq_mat(Nm) * flint.fmpq_mat(Hk).inv()
    Zt = flint.fmpz_mat(k, N, [int(Z[i, j]) for j in range(k) for i in range(N)])
    return (Zt, k)


def require(condition, message):
    if not condition:
        raise AssertionError(message)
