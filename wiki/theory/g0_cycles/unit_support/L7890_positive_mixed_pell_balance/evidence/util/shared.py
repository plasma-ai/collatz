"""Exact eight-row shared-prime support and separation certificate."""

from sympy import Matrix
from .cones import fac, row, vector, certify_cone, pell


def run():
    rows = [row(3, n, 1) for n in [2375, 3563, 5345, 4009, 3007, 4511, 6767, 3214483]]
    S = sorted({2, 3}.union(*(set(fac(r['n'])) | set(fac(r['v'])) for r in rows)))
    cert = []
    for r in rows:
        D = 1
        t = 3 * r['n']
        for p, e in fac(t * (t + 1)).items():
            if e % 2:
                D *= p
        x, y = pell.fundamental(D)
        u, v = 1, 0
        j = 0
        while u < 2 * t + 1:
            u, v = u * x + D * v * y, u * y + v * x
            j += 1
        if u != 2 * t + 1:
            raise AssertionError(r)
        cert.append(dict(row=r, index=j, D=D, fundamental=x))
    z = dict(
        name='shared_eight',
        rows=cert,
        S=S,
        rank=Matrix.hstack(*(vector(r, S, 3) for r in rows)).rank(),
        cone=certify_cone(rows, S, 3),
        standing='The exact eight-row set is a finite-arity closure, not an all-product assertion.',
    )
    return z
