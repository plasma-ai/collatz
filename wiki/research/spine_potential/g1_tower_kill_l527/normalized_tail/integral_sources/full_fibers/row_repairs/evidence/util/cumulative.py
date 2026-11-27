"""Exact finite cumulative diagnostics; entry point is ../main.py."""

from __future__ import annotations

from itertools import accumulate
from math import log2

from boundary import conv, raw_kernel, setup, weighted_graph
from checks import require
from flint import fmpq, fmpq_mat, fmpz_mat
from full_fiber import two_primary
from profiles import literal


def matrix_rows(M):
    return [[int(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())]


def kernel_of_rows(constraints, n):
    C = fmpz_mat(constraints)
    H, U = C.transpose().hnf(transform=True)
    require(
        U * C.transpose() == H and abs(int(U.det())) == 1,
        'cumulative: U * C.transpose() == H and abs(int(U.det())) == 1',
    )
    return fmpz_mat(
        [
            matrix_rows(U)[i]
            for i in range(n)
            if not any(H[i, j] for j in range(H.ncols()))
        ]
    )


def coordinates(P, K):
    rr, r = fmpq_mat(K).rref()
    require(r == K.nrows(), 'cumulative: r == K.nrows()')
    piv = [next(j for j in range(rr.ncols()) if rr[i, j]) for i in range(r)]
    small = fmpq_mat([[K[i, j] for j in piv] for i in range(r)])
    psmall = fmpq_mat([[P[i, j] for j in piv] for i in range(P.nrows())])
    V = psmall * small.inv()
    require(
        V * fmpq_mat(K) == fmpq_mat(P), 'cumulative: V * fmpq_mat(K) == fmpq_mat(P)'
    )
    require(
        all(x.denominator == 1 for x in V),
        'cumulative: all((x.denominator == 1 for x in V))',
    )
    return fmpz_mat(
        [[int(V[i, j]) for j in range(V.ncols())] for i in range(V.nrows())]
    )


def controlled(cutoff, a=3, d=3):
    p = [0]
    while p[-1] < cutoff + 100:
        j = len(p)
        p.append(p[-1] + j + 1 + j.bit_count() % 2)
    for _ in range(4):
        j = len(p)
        p.append(p[-1] + j + 1 + j.bit_count() % 2)
    T = -(a**d)
    raw = []
    for j in range(len(p) - 1):
        gap = p[j + 1] - p[j]
        q = 2 ** (gap + 1)
        lower = 3 if j == 0 else 2 * a ** (p[j] - p[j - 1]) + 3
        b = (T - q) % (2 * q)
        b += max(0, (lower - b + 2 * q - 1) // (2 * q)) * 2 * q
        require(
            lower <= b < lower + 2 * q and b % 2,
            'cumulative: lower <= b < lower + 2 * q and b % 2',
        )
        T = a**gap * ((T - b) // q)
        require(T < 0 and T % 2, 'cumulative: T < 0 and T % 2')
        raw.append(b)
    base = sum((2**j * b for j, b in enumerate(raw)))
    fix = 0
    eps = []
    for j in range(len(raw) - 2):
        require(
            (-1 - base - fix) % 2 ** (j + 2) == 0,
            'cumulative: (-1 - base - fix) % 2 ** (j + 2) == 0',
        )
        e = (-1 - base - fix) // 2 ** (j + 2) % 2
        eps.append(e)
        gap = p[j + 1] - p[j]
        fix += e * 2 ** (j + 2) * (2**gap - a**gap)
    c = [0] * cutoff
    final = []
    for j in range(len(eps)):
        b = raw[j] + 2 ** (p[j + 1] - p[j] + 2) * eps[j]
        if j:
            b -= 2 * a ** (p[j] - p[j - 1]) * eps[j - 1]
        require(b >= 3 and b % 2, 'cumulative: b >= 3 and b % 2')
        final.append(b)
        if p[j] < cutoff:
            c[p[j]] = 2**j * b
    require(final[:3] == [21, 143, 105], 'cumulative: final[:3] == [21, 143, 105]')
    return (c, (0, 0, d, [0], 2**d), 1)


def metric(G, I, V0, bank=None):
    H = I.hnf()
    rows = [r for r in matrix_rows(H) if any(r)]
    if len(rows) != 2:
        return {'image_rank': len(rows)}
    HI = fmpz_mat(rows)
    M, _, bits = two_primary(HI)
    S = (
        fmpq_mat(I.transpose()) * fmpq_mat(G * G.transpose()).inv() * fmpq_mat(I)
    ).inv()
    K = fmpq_mat(M) * S * fmpq_mat(M.transpose())
    U = fmpz_mat([[1, 0], [0, 1]])
    while True:
        if K[0, 0] > K[1, 1]:
            V = fmpz_mat([[0, 1], [1, 0]])
            K = V * K * V.transpose()
            U = V * U
        q = int((K[0, 1] / K[0, 0] + fmpq(1, 2)).floor())
        if not q:
            break
        V = fmpz_mat([[1, 0], [-q, 1]])
        K = V * K * V.transpose()
        U = V * U
    HB = U * M
    price = G.ncols() * K[1, 1]
    if bank is not None:
        require(
            bank**2 * price >= 2 ** (2 * V0),
            'cumulative: 2 ** (2 * V0) <= bank ** 2 * price',
        )
    return dict(
        image_rank=2,
        index_bits=bits,
        margin=V0 - (log2(int(price.numerator)) - log2(int(price.denominator))) / 2,
        gauss_gram=[[str(K[i, j]) for j in range(2)] for i in range(2)],
        reduced_image=matrix_rows(HB),
        roots=[str(-fmpq(HB[i, 1], HB[i, 0])) if HB[i, 0] else None for i in range(2)],
    )


def case(kind, D, anchor=0):
    L = 2 * D
    count = 4 * L + 300
    if kind == 'shallow':
        c, pre, sign = literal(kind, anchor, count)
    elif kind == 'control':
        c, pre, sign = controlled(count)
    else:
        c, pre, sign = setup(kind, count)
    require(sign == 1, 'cumulative: sign == 1')
    K = raw_kernel(c, D, L)
    psi = [1 + x for x in accumulate(c)]
    constraints = [
        [psi[k - j] if k >= j else 0 for j in range(D + 2)] for k in range(D + 1, L)
    ]
    constraints.append([1] * (D + 2))
    KP = kernel_of_rows(constraints, D + 2)
    inverse = []
    for bp in matrix_rows(KP):
        require(sum(bp) == 0, 'cumulative: sum(bp) == 0')
        B = list(accumulate(bp))[:-1]
        ap = conv(bp, psi, L)
        A = conv(B, c, D + 1)
        require(
            ap[: D + 1] == [a + b for a, b in zip(A, B)],
            'cumulative: ap[:D + 1] == [a + b for a, b in zip(A, B)]',
        )
        require(not any(ap[D + 1 :]), 'cumulative: not any(ap[D + 1:])')
        require(
            bp == [B[0]] + [B[j] - B[j - 1] for j in range(1, D + 1)] + [-B[-1]],
            'cumulative: bp == [B[0]] + [B[j] - B[j - 1] for j in range(1, D + 1)] + [-B[-1]]',
        )
        inverse.append(B)
    Ki = fmpz_mat(inverse)
    V = coordinates(Ki, K)
    W = coordinates(K, Ki)
    require(
        fmpz_mat([[int(i == j) for j in range(K.nrows())] for i in range(K.nrows())])
        == V * W,
        'cumulative: V * W == fmpz_mat([[int(i == j) for j in range(K.nrows())] for i in range(K.nrows())])',
    )
    require(
        abs(int(V.det())) == abs(int(W.det())) == 1,
        'cumulative: abs(int(V.det())) == abs(int(W.det())) == 1',
    )
    G = weighted_graph(K, c, D, pre)
    Gi = weighted_graph(Ki, c, D, pre)
    require(Gi == V * G, 'cumulative: Gi == V * G')
    require(
        Gi * Gi.transpose() == V * (G * G.transpose()) * V.transpose(),
        'cumulative: Gi * Gi.transpose() == V * (G * G.transpose()) * V.transpose()',
    )
    n = G.ncols() // 2

    def image(A):
        return fmpz_mat(
            [
                [
                    sum(int(A[i, j]) for j in range(n)),
                    sum(int(A[i, j]) for j in range(n, 2 * n)),
                ]
                for i in range(A.nrows())
            ]
        )

    I = image(G)
    Ii = image(Gi)
    require(
        Ii == V * I and I.snf() == Ii.snf() and (I.hnf() == Ii.hnf()),
        'cumulative: Ii == V * I and I.snf() == Ii.snf() and (I.hnf() == Ii.hnf())',
    )
    power_failures = []
    for i, x in enumerate(psi[:L]):
        if x & x - 1:
            power_failures.append(i)
    out = dict(
        kind=kind,
        D=D,
        L=L,
        anchor=anchor,
        source_rank=K.nrows(),
        inverse_unimodular=True,
        gram_congruent=True,
        smith_equal=True,
        full_price_equal=True,
        prefix=list(pre[:3]),
        V0=L + sum(pre[:3]),
        first_nonpower=power_failures[0] if power_failures else None,
        smith=[str(I.snf()[i, i]) for i in range(min(2, I.nrows()))],
        cumulative_first=[psi[j] for j, a in enumerate(c[:L]) if a][:8],
    )
    out.update(metric(G, I, out['V0'], pre[-1]))
    if pre[-1] is not None:
        require(
            all(
                (pre[-1] * int(I[i, 0]) + int(I[i, 1])) % 2 ** out['V0'] == 0
                for i in range(I.nrows())
            ),
            "cumulative: all(((pre[-1] * int(I[i, 0]) + int(I[i, 1])) % 2 ** out['V0'] == 0 for i in range(I.nrows())))",
        )
        out['same_bank'] = pre[-1]
    return out
