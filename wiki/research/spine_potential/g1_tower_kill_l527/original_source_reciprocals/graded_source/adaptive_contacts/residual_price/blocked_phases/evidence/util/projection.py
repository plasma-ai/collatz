"""Exact arithmetic helpers; every certificate obligation is checked under Python -O."""

from math import gcd
from flint import fmpq_mat
from .exact import hnf_rows, ev
from .lattice import lll


def basis(mod, N):
    K = mod.kernel_at(N)
    w = mod.weights()
    B = lll([[a * b for a, b in zip(v, w)] for v in K])
    coeff = [[a // b for a, b in zip(row, w)] for row in B]
    if not hnf_rows(coeff) == hnf_rows(K):
        raise ArithmeticError('Exact obligation failed: hnf_rows(coeff) == hnf_rows(K)')
    vals = [ev(mod.E(v), mod.C) for v in coeff]
    return (B, vals)


def transition(mod, n0, n1):
    B0, v0 = basis(mod, n0)
    B1, v1 = basis(mod, n1)
    M0 = fmpq_mat(B0)
    M1 = fmpq_mat(B1)
    T = M1 * M0.transpose() * (M0 * M0.transpose()).inv()
    if not T * M0 == M1:
        raise ArithmeticError('Exact obligation failed: T * M0 == M1')
    if not all(
        (T[i, j].denominator == 1 for i in range(T.nrows()) for j in range(T.ncols()))
    ):
        raise ArithmeticError(
            'Exact obligation failed: all((T[i, j].denominator == 1 for i in range(T.nrows()) for j in range(T.ncols())))'
        )
    Ti = [[int(T[i, j]) for j in range(T.ncols())] for i in range(T.nrows())]
    if not hnf_rows(list(map(list, zip(*Ti)))) == [
        [int(i == j) for j in range(len(B1))] for i in range(len(B1))
    ]:
        raise ArithmeticError(
            'Exact obligation failed: hnf_rows(list(map(list, zip(*Ti)))) == [[int(i == j) for j in range(len(B1))] for i in range(len(B1))]'
        )
    if not [sum((a * b for a, b in zip(row, v0))) for row in Ti] == v1:
        raise ArithmeticError(
            'Exact obligation failed: [sum((a * b for a, b in zip(row, v0))) for row in Ti] == v1'
        )
    d0 = gcd(*v0)
    d1 = gcd(*v1)
    if not d1 % d0 == 0:
        raise ArithmeticError('Exact obligation failed: d1 % d0 == 0')
    return dict(
        block=[n0, n1],
        rank_old=len(B0),
        rank_new=len(B1),
        value_ratio=d1 // d0,
        primitive_inclusion=Ti,
        full_dual_projection=True,
    )
