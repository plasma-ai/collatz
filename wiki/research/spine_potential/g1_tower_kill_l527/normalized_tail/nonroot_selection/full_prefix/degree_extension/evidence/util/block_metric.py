"""Exact one-degree Schur and full block Gram comparisons."""

from fractions import Fraction as F
from common import c, fast_lattice, require
from rectangle import rectangle


def psd(A):
    return A[0, 0] >= 0 and A[1, 1] >= 0 and (A.det() >= 0)


def scale(A, t):
    t = F(t)
    return A * c.fmpq(t.numerator, t.denominator)


def matrices(f, n, a=3):
    K, I, Q, S = fast_lattice(f, n, a)
    W = c.qm(
        [[int(K[i, l]) * 2**l * a ** (n - l) for l in range(n + 1)] for i in range(2)]
    )
    E = W * W.transpose()
    T = c.qm(
        [
            [
                sum((c.fq(W[i, l]) * c.fq(W[j, l - 1]) for l in range(1, n + 1)))
                for j in range(2)
            ]
            for i in range(2)
        ]
    )
    D = 2 * E - T - T.transpose()
    C = T - E
    Z = (T - T.transpose()) / 2
    t = F(1, 4) + c.fq(Z[0, 1]) ** 2 / c.fq(D.det())
    G = E - C * D.inv() * C.transpose()
    require(G == E - scale(D, t), 'G == E - scale(D, t)')
    require(
        psd(D - scale(E, F(2, (n + 1) * (n + 2)))),
        'psd(D - scale(E, F(2, (n + 1) * (n + 2))))',
    )
    require(
        psd(scale(E, 1 - F(1, 2 * (n + 1) * (n + 2))) - G),
        'psd(scale(E, 1 - F(1, 2 * (n + 1) * (n + 2))) - G)',
    )
    new = I.inv() * G * I.inv().transpose()
    return (E, D, G, new, t)


def block(f, n, k, a=3):
    K, I, Q0, S0 = fast_lattice(f, n, a)
    rows = []
    images = []
    for j in range(k + 1):
        for i in range(2):
            rows.append(
                [0] * j
                + [int(K[i, l]) * 2**l * a ** (n - l) for l in range(n + 1)]
                + [0] * (k - j)
            )
            images.append([c.fq(I[i, l]) for l in range(2)])
    W = c.qm(rows)
    G = W * W.transpose()
    II = c.qm(images)
    Q = (II.transpose() * G.inv() * II).inv()
    Q2, *_ = rectangle(f, n, n + k, a)
    require(Q == Q2, 'Q == Q2')
    return psd(scale(Q0, F(3, 4)) - Q)
