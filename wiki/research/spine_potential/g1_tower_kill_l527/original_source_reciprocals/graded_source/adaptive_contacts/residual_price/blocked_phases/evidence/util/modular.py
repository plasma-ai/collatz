"""Exact arithmetic helpers; every certificate obligation is checked under Python -O."""

from math import gcd
from flint import fmpz_mat
from .exact import kernel


def combine(t, rows):
    return [sum((a * b for a, b in zip(t, col))) for col in zip(*rows)]


def modular_kernel(K, vals, G):
    coords = kernel([vals + [-G]], len(K) + 1)
    B = [combine(t[:-1], K) for t in coords]
    if not len(B) == len(K):
        raise ArithmeticError('Exact obligation failed: len(B) == len(K)')
    if not all(
        (sum((a * b for a, b in zip(t[:-1], vals))) == G * t[-1] for t in coords)
    ):
        raise ArithmeticError(
            'Exact obligation failed: all((sum((a * b for a, b in zip(t[:-1], vals))) == G * t[-1] for t in coords))'
        )
    index = abs(int(fmpz_mat([t[:-1] for t in coords]).det()))
    delta = gcd(*vals)
    if not index == G // gcd(G, delta):
        raise ArithmeticError('Exact obligation failed: index == G // gcd(G, delta)')
    return B


def value_section(K, vals):
    A = fmpz_mat([[a] for a in vals])
    H, U = A.hnf(transform=True)
    if not (U * A == H and abs(int(U.det())) == 1):
        raise ArithmeticError(
            'Exact obligation failed: U * A == H and abs(int(U.det())) == 1'
        )
    i = next((i for i in range(len(K)) if H[i, 0]))
    v = combine([int(U[i, j]) for j in range(len(K))], K)
    if not int(H[i, 0]) == gcd(*vals):
        raise ArithmeticError('Exact obligation failed: int(H[i, 0]) == gcd(*vals)')
    return v
