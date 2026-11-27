"""Finite exact determinant-exchange and few-shift tests.

Called by the main checker at order eight. The same deterministic function
accepts orders 12 or 24 for larger diagnostic reproduction. Its integer
price and original kernel equations, not printed logarithms, are checks.
"""

import itertools
import math
from flint import fmpz_mat, fmpq_mat
from algebra import integer_matrix, require
from common import origin, word, val, bits


def block_test(n, name):
    w = word(name, n)
    phi, J, Jc = origin(n, w)
    A = integer_matrix(w, n)
    N = 2 * n + 1
    r = n + 1
    L, U = A.transpose().lll(transform=True)
    K = fmpz_mat(
        [U.tolist()[i] for i in range(N) if not any((L[i, j] for j in range(n)))]
    )
    require(
        K.nrows() == r and A * K.transpose() == fmpz_mat(n, r),
        'K.nrows() == r and A * K.transpose() == fmpz_mat(n, r)',
    )

    def block(J):
        Jc = [k for k in range(N) if k not in J]
        AJ = fmpz_mat([[A[i, k] for k in J] for i in range(n)])
        AJc = fmpz_mat([[A[i, k] for k in Jc] for i in range(n)])
        return (Jc, int(AJ.det()), fmpq_mat(AJ).solve(fmpq_mat(AJc)))

    Jo = list(J)
    Jc, do, G = block(J)
    S0 = fmpz_mat([[K[i, k] for k in Jc] for i in range(r)])
    gcd_minor = abs(do) // abs(int(S0.det()))
    charts = []
    for shift in (-1, 0, 1, 2):
        C = [j + shift for j in Jo]
        if min(C) >= 0 and max(C) < N:
            _, dt, _ = block(C)
            idx = abs(dt) // gcd_minor
            for p in (2, 3):
                idx //= p ** val(idx, p)
            charts.append((shift, idx))
    moves = []
    while True:
        i, j = max(itertools.product(range(n), range(r)), key=lambda ij: abs(G[ij]))
        if abs(G[i, j]) <= 1:
            break
        moves.append((J[i], Jc[j]))
        J[i] = Jc[j]
        J.sort()
        Jc, dt, G = block(J)
        require(len(moves) < 1000, 'len(moves) < 1000')
    a2 = max((val(g.q, 2) for g in G.entries()))
    a3 = max((val(g.q, 3) for g in G.entries()))
    m = 1
    for g in G.entries():
        d = int(g.q)
        d //= 2 ** val(d, 2) * 3 ** val(d, 3)
        m = math.lcm(m, d)
    SJ = fmpz_mat([[K[i, k] for k in Jc] for i in range(r)])
    H = fmpz_mat(
        SJ.tolist() + [[m * int(i == j) for j in range(r)] for i in range(r)]
    ).hnf()
    S6 = fmpz_mat([row for row in H.tolist() if any(row)]).lll()
    scale = 2**a2 * 3**a3
    R = []
    for row in S6.tolist():
        v = [0] * N
        for k, x in zip(Jc, row):
            v[k] = scale * int(x)
        dep = -G * fmpq_mat([[scale * int(x)] for x in row])
        require(
            all((x.q == 1 for x in dep.entries())),
            'all((x.q == 1 for x in dep.entries()))',
        )
        for k, x in zip(J, dep.entries()):
            v[k] = int(x.p)
        R.append(v)
    RR = fmpz_mat(R)
    require(
        A * RR.transpose() == fmpz_mat(n, r) and RR.rank() == r,
        'A * RR.transpose() == fmpz_mat(n, r) and RR.rank() == r',
    )
    height_bound = r * scale * max(abs(int(x)) for x in S6.entries())
    E = 68 * n * n + 46 * n
    V = 120 * n * n + 75 * n + 7
    paid_integer = V - (5 * height_bound * 3**E).bit_length()
    require(
        paid_integer > 0 and 5 * height_bound * 3**E * 2**paid_integer < 2**V,
        'Paid determinant-exchange original span',
    )
    lam6 = max((bits(x) for x in S6.entries()))
    bound = math.log2(r) + a2 + a3 * math.log2(3) + lam6
    E = 68 * n * n + 46 * n
    V = 120 * n * n + 75 * n + 7
    paid = V - E * math.log2(3) - math.log2(5) - bound
    out = dict(
        paid_bits=paid_integer,
        n=n,
        name=name,
        J=J,
        moves=moves,
        a2=a2,
        a3=a3,
        S6_bits=lam6,
        index_S6_bits=bits(S6.det()),
        bound_bits=bound,
        margin_bits=paid,
        actual_height_bits=max((bits(x) for x in RR.entries())),
        chart_indices=[(s, str(i)) for s, i in charts],
        chart_gcd=str(math.gcd(*(i for _, i in charts))),
    )
    return out
