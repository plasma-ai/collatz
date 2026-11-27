"""Monic remainder equations and exact full-lift replay."""

import json
import math
from flint import fmpz_poly, fmpz_mat, nmod_mat
from algebra import integer_matrix, require
from common import origin


def data(n, w):
    phi, _, _ = origin(n, w)
    J = list(range(0, 2 * n, 2))
    Jc = [k for k in range(2 * n + 1) if k not in J]
    T = [[fmpz_poly([0] * phi[i - k] + [1]) for k in J + Jc] for i in range(1, n + 1)]
    B = [list(x) for x in T]
    old = fmpz_poly([1])
    for k in range(n - 1):
        p = B[k][k]
        require(p, 'p')
        for i in range(k + 1, n):
            for j in range(k + 1, 2 * n + 1):
                B[i][j], rem = divmod(p * B[i][j] - B[i][k] * B[k][j], old)
                require(not rem, 'not rem')
            B[i][k] = fmpz_poly([])
        old = p
    delta = B[-1][n - 1]
    mn = sum((phi[i - J[i - 1]] for i in range(1, n + 1)))
    mm = sum((phi[i - J[n - i]] for i in range(1, n + 1)))
    require(
        delta.degree() == mm and abs(int(delta[mm])) == 1,
        'delta.degree() == mm and abs(int(delta[mm])) == 1',
    )
    require(
        all((delta[j] == 0 for j in range(mn))) and int(delta[mn]) == 1,
        'all((delta[j] == 0 for j in range(mn))) and int(delta[mn]) == 1',
    )
    N = [[fmpz_poly([]) for _ in Jc] for _ in J]
    for i in reversed(range(n)):
        for k in range(n + 1):
            rhs = delta * B[i][n + k] - sum(
                (B[i][j] * N[j][k] for j in range(i + 1, n)), fmpz_poly([])
            )
            N[i][k], rem = divmod(rhs, B[i][i])
            require(not rem, 'not rem')
    for i in range(n):
        for k in range(n + 1):
            require(
                sum((T[i][j] * N[j][k] for j in range(n)), fmpz_poly([]))
                == delta * T[i][n + k],
                'sum((T[i][j] * N[j][k] for j in range(n)), fmpz_poly([])) == delta * T[i][n + k]',
            )
    gain = max([0] + [f.degree() - mm for row in N for f in row])
    require(gain <= 4 * n * n // 3, 'gain <= 4 * n * n // 3')
    return (phi, J, Jc, delta, N, gain)


def constraints(n, D, delta, N):
    r = n + 1
    width = r * (D + 1)
    dh = delta.degree()
    Y = fmpz_poly([0, 1])
    C = [[0] * width for _ in range(n * dh)]
    for i in range(n):
        for k in range(r):
            rem = N[i][k] % delta
            for a in range(D + 1):
                for j, c in enumerate(rem):
                    C[i * dh + j][k * (D + 1) + a] = int(c)
                rem = rem * Y % delta
    rows = [x for x in C if any(x)]
    return fmpz_mat(rows) if rows else fmpz_mat(0, width)


def verify(path):
    out = json.loads(path.read_text())
    n = out['n']
    D = out['D']
    r = n + 1
    phi, J, Jc, delta, N, gain = data(n, out['word'])
    P = fmpz_mat(out['P'])
    C = constraints(n, D, delta, N)
    require(
        C * P.transpose() == fmpz_mat(C.nrows(), P.nrows()),
        'C * P.transpose() == fmpz_mat(C.nrows(), P.nrows())',
    )
    require(P.rank() == P.nrows(), 'P.rank() == P.nrows()')
    S = P.snf()
    require(
        all((abs(int(S[i, i])) == 1 for i in range(P.nrows()))),
        'all((abs(int(S[i, i])) == 1 for i in range(P.nrows())))',
    )
    require(
        nmod_mat(C.tolist(), 2**61 - 1).rank() == C.ncols() - P.nrows(),
        'nmod_mat(C.tolist(), 2 ** 61 - 1).rank() == C.ncols() - P.nrows()',
    )
    K = D + gain
    H = max((abs(int(x)) for x in P.entries()))
    R = []
    for row in P.tolist():
        pp = [fmpz_poly(row[j * (D + 1) : (j + 1) * (D + 1)]) for j in range(r)]
        rr = [fmpz_poly([]) for _ in range(2 * n + 1)]
        for k, f in zip(Jc, pp):
            rr[k] = f
        for i, k in enumerate(J):
            rr[k], rem = divmod(
                -sum((N[i][j] * pp[j] for j in range(r)), fmpz_poly([])), delta
            )
            require(not rem and rr[k].degree() <= K, 'not rem and rr[k].degree() <= K')
        R.append(
            [sum((int(c) * 8**a * 9 ** (K - a) for a, c in enumerate(f))) for f in rr]
        )
    R = fmpz_mat(R)
    require(R.rank() == r, 'R.rank() == r')
    require(
        integer_matrix(out['word'], n) * R.transpose() == fmpz_mat(n, R.nrows()),
        "integer_matrix(out['word'], n) * R.transpose() == fmpz_mat(n, R.nrows())",
    )
    hbound = 17**K * r * math.factorial(n) * (D + 1) * H
    require(
        max((abs(int(x)) for x in R.entries())) <= hbound,
        'max((abs(int(x)) for x in R.entries())) <= hbound',
    )
    surplus = out['paid_bits']
    E = 68 * n * n + 46 * n
    V = 120 * n * n + 75 * n + 7
    if surplus >= 0:
        require(
            5 * hbound * 3**E * 2**surplus < 2**V,
            '5 * hbound * 3 ** E * 2 ** surplus < 2 ** V',
        )
    return {k: out[k] for k in ('n', 'name', 'D', 'paid_bits')}
