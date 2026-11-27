"""Independent constraints and exact weighted Gauss reduction."""

from math import gcd
from functools import reduce
from fractions import Fraction
from sympy import Matrix


def row_primitive(v):
    g = reduce(gcd, v)
    return [x // g for x in v] if g else v


def independent(C):
    inds = Matrix(C).T.rref()[1]
    return [row_primitive(C[i]) for i in inds]


def gram(w, v, rho):
    return sum((a * b * p * p for a, b, p in zip(w, v, rho)))


def nearest(q):
    return (2 * q.numerator + q.denominator) // (2 * q.denominator)


def gauss(B, rho):
    U, V = map(list, B)
    for step in range(10000):
        if gram(V, V, rho) < gram(U, U, rho):
            U, V = (V, U)
        mu = nearest(Fraction(gram(U, V, rho), gram(U, U, rho)))
        if not mu:
            return (tuple(U), tuple(V))
        V = [v - mu * u for u, v in zip(U, V)]
    raise AssertionError('reduction scope')
