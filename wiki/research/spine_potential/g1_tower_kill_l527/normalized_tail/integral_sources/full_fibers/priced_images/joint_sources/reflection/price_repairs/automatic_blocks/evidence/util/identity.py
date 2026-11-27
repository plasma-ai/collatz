"""Independent recurrence checks for the carry-free block decomposition."""

from .checks import require
import json


def tau(j):
    return j.bit_count() & 1


def check(Q, X, L):
    w = [X - 1]
    for j in range(L * L):
        w.append(Q ** (6 + j + tau(j)) * w[-1] - 2 ** (j + 1))
    for b in range(L):
        t = tau(b)
        P = [0]
        for a in range(L):
            P.append(P[-1] + 6 + a + (tau(a) ^ t))
        z = Q ** (L * b)
        for a in range(L):
            H = Q ** P[a] * z**a
            K = -sum(
                (
                    2**ell * Q ** (P[a] - P[ell]) * z ** (a - ell)
                    for ell in range(1, a + 1)
                )
            )
            require(
                w[L * b + a] == H * w[L * b] + 2 ** (L * b) * K,
                'w[L * b + a] == H * w[L * b] + 2 ** (L * b) * K',
            )
    return dict(Q=Q, X=X, L=L, entries=L * L)
