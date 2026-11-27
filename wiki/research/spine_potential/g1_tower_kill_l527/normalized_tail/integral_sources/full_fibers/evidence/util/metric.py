"""Metric: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from math import gcd, log2, floor
from flint import fmpq_mat, fmpz_mat, fmpq
from full_fiber import setup, raw_kernel, weighted_graph, two_primary
from boundary import source


def case(kind, D, J=0, m=None):
    L = 2 * D - J
    if m is None:
        c, pre, sign = setup(kind, 10 * L + 200)
    else:
        c, pre = source('ramp', 4 * (m - 2), 10 * L + 200)
        sign = 1
    require(sign == 1, 'metric: exact obligation 16')
    K = raw_kernel(c, D, L)
    G = weighted_graph(K, c, D, pre)
    n = G.ncols() // 2
    I = fmpz_mat(
        [
            [
                sum((int(G[i, j]) for j in range(n))),
                sum((int(G[i, j]) for j in range(n, 2 * n))),
            ]
            for i in range(G.nrows())
        ]
    )
    HH = I.hnf()
    ix = [i for i in range(HH.nrows()) if any((HH[i, j] for j in range(2)))]
    if len(ix) != 2:
        return dict(kind=kind, D=D, J=J, m=m, image_rank=len(ix))
    II = fmpz_mat([[int(HH[i, j]) for j in range(2)] for i in ix])
    H, _, bits = two_primary(II)
    Q = fmpq_mat(G * G.transpose())
    S = (fmpq_mat(I.transpose()) * Q.inv() * fmpq_mat(I)).inv()
    original = fmpq_mat(H) * S * fmpq_mat(H.transpose())
    gram = original
    U = fmpz_mat([[1, 0], [0, 1]])
    iterations = 0
    while True:
        if gram[0, 0] > gram[1, 1]:
            V = fmpz_mat([[0, 1], [1, 0]])
            U = V * U
            gram = V * gram * V.transpose()
        require(gram[0, 0] > 0, 'metric: exact obligation 33')
        mm = int((gram[0, 1] / gram[0, 0] + fmpq(1, 2)).floor())
        if not mm:
            break
        V = fmpz_mat([[1, 0], [-mm, 1]])
        U = V * U
        gram = V * gram * V.transpose()
        iterations += 1
        require(iterations < 10000, 'metric: exact obligation 38')
    require(
        U * original * U.transpose() == gram and abs(int(U.det())) == 1,
        'metric: exact obligation 39',
    )
    require(
        gram[0, 0] <= gram[1, 1] and 2 * abs(gram[0, 1]) <= gram[0, 0],
        'metric: exact obligation 40',
    )
    HB = U * H
    require(abs(int(HB.det())) == 2**bits, 'metric: exact obligation 42')
    for i in range(2):
        gg = gcd(int(HB[i, 0]), int(HB[i, 1]))
        require(gg and gg & gg - 1 == 0, 'metric: exact obligation 44')
    V0 = L + pre[0] + pre[1] + pre[2]
    paid2 = G.ncols() * gram[1, 1]
    lg = log2(int(paid2.numerator)) - log2(int(paid2.denominator))
    margin = V0 - lg / 2
    certified = floor(margin)
    exp = 2 * (V0 - certified)
    require(
        2 ** max(0, exp) * int(paid2.denominator)
        > 2 ** max(0, -exp) * int(paid2.numerator),
        'metric: exact obligation 51',
    )
    if pre[-1] is not None:
        require(
            fmpq(2) ** (2 * V0) <= pre[-1] ** 2 * paid2, 'metric: exact obligation 53'
        )
    return dict(
        kind=kind,
        D=D,
        L=L,
        J=J,
        m=m,
        image_rank=2,
        source_rank=K.nrows(),
        graph_coordinates=G.ncols(),
        V0=V0,
        two_index=bits,
        gauss_steps=iterations,
        margin_lower=margin,
        certified_bits=certified,
        gram=[[str(gram[i, j]) for j in range(2)] for i in range(2)],
        image_basis=[[str(HB[i, j]) for j in range(2)] for i in range(2)],
    )
