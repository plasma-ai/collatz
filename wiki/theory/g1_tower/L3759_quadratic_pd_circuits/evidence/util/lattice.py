"""Minimal joint fibre orders with exact integer Hermite bases."""

from math import lcm

from sympy import Matrix, factorint
from sympy.matrices.normalforms import hermite_normal_form

from .pd_dependency_search import orbit


def order_at(n, t):
    xs, cycle = orbit(n)
    if cycle is None or not 0 < t < cycle or xs[t - 1] % 2:
        raise RuntimeError("pre-cycle head required")
    times = [0] + [i for i in range(1, t + 1) if xs[i - 1] % 2 == 0]
    facts = [factorint(xs[i] + 1) for i in times]
    primes = sorted({2, 3, *(int(p) for f in facts for p in f)})
    w = Matrix([1] + [(p == 3) - (p == 2) for p in primes])
    cols = [Matrix([i] + [f.get(p, 0) - facts[0].get(p, 0) for p in primes])
            for i, f in zip(times[1:], facts[1:])]
    basis = hermite_normal_form(Matrix.hstack(w, *cols[:-1]))
    coord, free = basis.gauss_jordan_solve(cols[-1])
    if free.rows:
        raise RuntimeError("unique basis coordinates required")
    m = lcm(*(int(z.q) for z in coord))
    integer = [int(m * z) for z in coord]
    if basis * Matrix(integer) != m * cols[-1]:
        raise RuntimeError("integer fibre certificate failed")
    return dict(n=n, time=t, order=m, primes=primes,
                basis=[list(map(int, basis[:, j])) for j in range(basis.cols)],
                target=list(map(int, cols[-1])), coordinates=integer)
