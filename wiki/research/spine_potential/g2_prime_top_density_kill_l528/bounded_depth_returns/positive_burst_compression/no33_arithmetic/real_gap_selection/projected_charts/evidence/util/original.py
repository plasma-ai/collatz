"""Complete original-chart coefficient lattices and their paid evaluated images."""

import json
import math
from flint import fmpz_mat, fmpq_mat, fmpz_poly, nmod_poly, nmod_mat
from algebra import integer_matrix, require
from common import numerator_matrix, val


def verify_projected(path):
    data = json.loads(path.read_text())
    n = data['n']
    D = data['D']
    r = n + 1
    w = data['word']
    phi, J, Jc, delta, N = numerator_matrix(n, w)
    P = fmpz_mat(data['P'])
    k = P.nrows()
    width = r * (D + 1)
    require(
        P.ncols() == width and P.rank() == k, 'P.ncols() == width and P.rank() == k'
    )
    snf = P.snf()
    require(
        all((abs(int(snf[i, i])) == 1 for i in range(k))),
        'all((abs(int(snf[i, i])) == 1 for i in range(k)))',
    )
    for row in P.tolist():
        polys = [fmpz_poly(row[j * (D + 1) : (j + 1) * (D + 1)]) for j in range(r)]
        for i in range(n):
            _, rem = divmod(
                sum((N[i][j] * polys[j] for j in range(r)), fmpz_poly([])), delta
            )
            require(not rem, 'not rem')
    prime = 2**61 - 1
    dp = nmod_poly(list(map(int, delta)), prime)
    Y = nmod_poly([0, 1], prime)
    require(dp.degree() == delta.degree(), 'dp.degree() == delta.degree()')
    C = nmod_mat(n * delta.degree(), width, prime)
    for i in range(n):
        for j in range(r):
            rem = nmod_poly(list(map(int, N[i][j])), prime) % dp
            for a in range(D + 1):
                for l, c in enumerate(rem):
                    C[i * delta.degree() + l, j * (D + 1) + a] = c
                rem = rem * Y % dp
    require(C.rank() == width - k, 'C.rank() == width - k')
    weights = [8**j * 9 ** (D - j) for j in range(D + 1)]
    ev = fmpz_mat(
        [
            [
                sum((int(row[j * (D + 1) + a]) * weights[a] for a in range(D + 1)))
                for j in range(r)
            ]
            for row in P.tolist()
        ]
    )
    h = ev.hnf()
    image = fmpz_mat([row for row in h.tolist() if any(row)])
    require(
        image == fmpz_mat(data['PD']).hnf() and image.nrows() == r,
        "image == fmpz_mat(data['PD']).hnf() and image.nrows() == r",
    )
    A = integer_matrix(w, n)
    L, U = A.transpose().lll(transform=True)
    require(
        U * A.transpose() == L and abs(int(U.det())) == 1,
        'U * A.transpose() == L and abs(int(U.det())) == 1',
    )
    K = fmpz_mat(
        [
            U.tolist()[i]
            for i in range(U.nrows())
            if not any((L[i, j] for j in range(n)))
        ]
    )
    SJ = fmpz_mat([[row[j] for j in Jc] for row in K.tolist()])
    AJ = fmpz_mat([[A[i, j] for j in J] for i in range(n)])
    AC = fmpz_mat([[A[i, j] for j in Jc] for i in range(n)])
    G = fmpq_mat(AJ).solve(fmpq_mat(AC))
    m = 1
    for g in G.entries():
        d = int(g.q)
        d //= 3 ** val(d, 3)
        require(d % 2, 'd % 2')
        m = math.lcm(m, d)
    H = fmpz_mat(
        SJ.tolist() + [[m * int(i == j) for j in range(r)] for i in range(r)]
    ).hnf()
    S6 = fmpz_mat([row for row in H.tolist() if any(row)])
    require(S6 == fmpz_mat(data['S6']).hnf(), "S6 == fmpz_mat(data['S6']).hnf()")
    require(
        all((x.q == 1 for x in (fmpq_mat(image) * fmpq_mat(S6).inv()).entries())),
        'all((x.q == 1 for x in (fmpq_mat(image) * fmpq_mat(S6).inv()).entries()))',
    )
    index = abs(int(image.det())) // abs(int(S6.det()))
    require(index == int(data['index_ratio']), "index == int(data['index_ratio'])")
    a3 = max((val(g.q, 3) for g in G.entries()))
    rows = []
    for row in data['PD']:
        v = [0] * (2 * n + 1)
        for j, x in zip(Jc, row):
            v[j] = 3**a3 * x
        dep = -G * fmpq_mat([[3**a3 * x] for x in row])
        require(
            all((x.q == 1 for x in dep.entries())),
            'all((x.q == 1 for x in dep.entries()))',
        )
        for j, x in zip(J, dep.entries()):
            v[j] = int(x.p)
        rows.append(v)
    B = fmpz_mat(rows)
    require(
        A * B.transpose() == fmpz_mat(n, r) and B.rank() == r,
        'A * B.transpose() == fmpz_mat(n, r) and B.rank() == r',
    )
    E = 68 * n * n + 46 * n
    V = 120 * n * n + 75 * n + 7
    height = max((abs(int(x)) for x in B.entries()))
    paid_floor = data['paid_bits']
    require(
        5 * height * 3**E * 2**paid_floor < 2**V,
        '5 * height * 3 ** E * 2 ** paid_floor < 2 ** V',
    )
    return dict(
        n=n,
        name=data['name'],
        D=D,
        rank=k,
        index_bits=int(index).bit_length(),
        paid_bits=paid_floor,
    )
