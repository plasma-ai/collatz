"""Finite extrema, degree obstructions, actual image indices and boundary ranks."""

import itertools
import json
import math
from flint import fmpz_mat, fmpq_mat, fmpz_poly, nmod_mat
from algebra import integer_matrix, require
from common import origin, val, word, numerator_matrix
from separated import data, constraints


def extrema():
    for n in (2, 3, 4):
        J = list(range(0, 2 * n, 2))
        count = 0
        for w in itertools.product((0, 1), repeat=3 * n - 1):
            phi, _, _ = origin(n, w)
            ww = [
                sum((phi[i - k] for i, k in enumerate(p, 1)))
                for p in itertools.permutations(J)
            ]
            require(
                ww.count(min(ww)) == 1 and ww.count(max(ww)) == 1,
                'ww.count(min(ww)) == 1 and ww.count(max(ww)) == 1',
            )
            top = max(ww)
            for j in J:
                for k in range(2 * n + 1):
                    JJ = sorted([x for x in J if x != j] + [k])
                    require(
                        sum((phi[i - JJ[n - i]] for i in range(1, n + 1))) - top
                        <= 4 * n * n // 3,
                        'sum((phi[i - JJ[n - i]] for i in range(1, n + 1))) - top <= 4 * n * n // 3',
                    )
            count += 1
        print(
            json.dumps(dict(test='exact extrema and exchange', n=n, words=count)),
            flush=True,
        )


def degree_counterexamples():
    for n, word in ((2, '01011'), (3, '10010110')):
        D = n * (n - 1) // 2
        w = list(map(int, word))
        r = n + 1
        _, J, Jc, delta, N, _ = data(n, w)
        ranks = []
        dims = []
        for degree in (D - 1, D, D + 1):
            C = constraints(n, degree, delta, N)
            L, U = C.transpose().lll(transform=True)
            P = fmpz_mat(
                [
                    U.tolist()[i]
                    for i in range(U.nrows())
                    if not any((L[i, j] for j in range(L.ncols())))
                ]
            )
            require(
                C * P.transpose() == fmpz_mat(C.nrows(), P.nrows()),
                'C * P.transpose() == fmpz_mat(C.nrows(), P.nrows())',
            )
            require(
                C.rank() + P.rank() == C.ncols(), 'C.rank() + P.rank() == C.ncols()'
            )
            vals = fmpz_mat(
                [
                    [
                        sum(
                            (
                                int(row[j * (degree + 1) + a])
                                * 8**a
                                * 9 ** (degree - a)
                                for a in range(degree + 1)
                            )
                        )
                        for j in range(r)
                    ]
                    for row in P.tolist()
                ]
            )
            ranks.append(vals.rank())
            dims.append(P.nrows())
        require(
            ranks[1] == r - 1 and ranks[2] == r, 'ranks[1] == r - 1 and ranks[2] == r'
        )
        print(
            json.dumps(
                dict(
                    test='half-square counterexample in even chart',
                    n=n,
                    word=word,
                    cutoffs=[D - 1, D, D + 1],
                    coefficient_dimensions=dims,
                    evaluation_ranks=ranks,
                )
            ),
            flush=True,
        )


def image_index(path):
    payload = json.loads(path.read_text())
    n = payload['n']
    D = payload['D']
    r = n + 1
    w = payload['word']
    _, J, Jc, _, _, _ = data(n, w)
    ev = fmpz_mat(
        [
            [
                sum((row[j * (D + 1) + a] * 8**a * 9 ** (D - a) for a in range(D + 1)))
                for j in range(r)
            ]
            for row in payload['P']
        ]
    )
    HH = ev.hnf()
    image = fmpz_mat([row for row in HH.tolist() if any(row)])
    A = integer_matrix(w, n)
    LL, U = A.transpose().lll(transform=True)
    require(
        U * A.transpose() == LL and abs(int(U.det())) == 1,
        'U * A.transpose() == LL and abs(int(U.det())) == 1',
    )
    KK = fmpz_mat(
        [
            U.tolist()[i]
            for i in range(U.nrows())
            if not any((LL[i, j] for j in range(n)))
        ]
    )
    SJ = fmpz_mat([[row[j] for j in Jc] for row in KK.tolist()])
    AJ = fmpz_mat([[A[i, j] for j in J] for i in range(n)])
    AC = fmpz_mat([[A[i, j] for j in Jc] for i in range(n)])
    G = fmpq_mat(AJ).solve(fmpq_mat(AC))
    m = 1
    for g in G.entries():
        dd = int(g.q)
        dd //= 2 ** val(dd, 2) * 3 ** val(dd, 3)
        m = math.lcm(m, dd)
    H = fmpz_mat(
        SJ.tolist() + [[m * int(i == j) for j in range(r)] for i in range(r)]
    ).hnf()
    S6 = fmpz_mat([row for row in H.tolist() if any(row)])
    require(
        all((x.q == 1 for x in (fmpq_mat(image) * fmpq_mat(S6).inv()).entries())),
        'all((x.q == 1 for x in (fmpq_mat(image) * fmpq_mat(S6).inv()).entries()))',
    )
    idx = abs(int(image.det())) // abs(int(S6.det()))
    return dict(
        n=n,
        name=payload['name'],
        D=D,
        index=str(idx),
        index_bits=idx.bit_length(),
        v2=val(idx, 2),
        v3=val(idx, 3),
    )


def quadratic_cutoff(path):
    payload = json.loads(path.read_text())
    n = payload['n']
    D = payload['D']
    r = n + 1
    _, _, _, _, _, gain = data(n, payload['word'])
    top = [[row[j * (D + 1) + D] for j in range(r)] for row in payload['P']]
    require(nmod_mat(top, 3).rank() == r, 'nmod_mat(top, 3).rank() == r')
    require(D <= n * n, 'D <= n * n')
    H = max((abs(x) for row in payload['P'] for x in row))
    B = 17 ** (n * n + gain) * r * math.factorial(n) * (n * n + 1) * H
    E = 68 * n * n + 46 * n
    V = 120 * n * n + 75 * n + 7
    paid = V - (5 * B * 3**E).bit_length()
    require(
        paid > 0 and 5 * B * 3**E * 2**paid < 2**V,
        'paid > 0 and 5 * B * 3 ** E * 2 ** paid < 2 ** V',
    )
    return dict(
        n=n,
        name=payload['name'],
        D=n * n,
        coefficient_height=H,
        top_rank_mod3=r,
        paid_bits=paid,
    )


def gaussian_failure():
    for n, name in ((2, 'bits:00001'), (3, 'center'), (4, 'tm'), (4, 'center')):
        _, _, _, delta, N = numerator_matrix(n, word(name, n))
        F = fmpz_poly([1])
        Y = fmpz_poly([0, 1])
        g = delta
        for j in range(1, n):
            F *= 1 - Y**j
        for row in N:
            for x in row:
                g = g.gcd(x)
        den = delta // g
        require(
            any((F * x % delta for row in N for x in row)),
            'any((F * x % delta for row in N for x in row))',
        )
        print(
            json.dumps(
                dict(
                    test='Gaussian scalar denominator fails',
                    n=n,
                    name=name,
                    common_denominator=list(map(int, den)),
                )
            ),
            flush=True,
        )


def check(n, w, D):
    _, J, Jc, delta, N, _ = data(n, w)
    C = constraints(n, D, delta, N)
    if C.nrows() == 0:
        return dict(
            D=D,
            top_rank_Q=n + 1,
            top_rank_mod={'2': n + 1, '3': n + 1},
            coefficient_rank=C.ncols(),
            coefficient_height=1,
        )
    RR, rk = nmod_mat(C.transpose().tolist(), 2**61 - 1).rref()
    idx = [next((j for j in range(RR.ncols()) if RR[i, j])) for i in range(rk)]
    Cs = fmpz_mat([C.tolist()[i] for i in idx])
    L, U = Cs.transpose().lll(transform=True)
    P = fmpz_mat(
        [
            U.tolist()[i]
            for i in range(U.nrows())
            if not any((L[i, j] for j in range(L.ncols())))
        ]
    )
    require(
        C * P.transpose() == fmpz_mat(C.nrows(), P.nrows()),
        'C * P.transpose() == fmpz_mat(C.nrows(), P.nrows())',
    )
    require(
        U * Cs.transpose() == L and abs(int(U.det())) == 1,
        'U * Cs.transpose() == L and abs(int(U.det())) == 1',
    )
    require(P.nrows() == C.ncols() - rk, 'P.nrows() == C.ncols() - rk')
    top = [[int(row[j * (D + 1) + D]) for j in range(n + 1)] for row in P.tolist()]
    ranks = {str(p): nmod_mat(top, p).rank() for p in (2, 3)}
    exact = fmpz_mat(top).rank()
    return dict(
        D=D,
        top_rank_Q=exact,
        top_rank_mod=ranks,
        coefficient_rank=P.nrows(),
        coefficient_height=max((abs(int(x)) for x in P.entries())),
    )
