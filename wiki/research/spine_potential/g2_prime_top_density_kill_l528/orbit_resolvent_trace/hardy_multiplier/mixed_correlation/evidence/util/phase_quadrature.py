"""Exact moments and certified Gauss/Radau bounds for the source correction.

For f(x)=log(1+N*x), Gauss (m nodes) is an upper bound and left
Radau (0 plus m nodes) a lower bound, by the Hermite remainder sign.
All moments are recomputed from the original and lifted finite polynomials.
"""

from phase_guard import require
from flint import arb, arb_mat, fmpq_mat, fmpq_poly, ctx

ctx.prec = 256
ctx.threads = 1


def nodes(mu, m, shift):
    mat = fmpq_mat([[mu[i + j + shift] for j in range(m)] for i in range(m)])
    rhs = fmpq_mat([[-mu[i + m + shift]] for i in range(m)])
    c = mat.solve(rhs)
    poly = fmpq_poly([c[i, 0] for i in range(m)] + [1])
    require(
        all(
            (
                sum((poly[j] * mu[i + j + shift] for j in range(m + 1))) == 0
                for i in range(m)
            )
        ),
        'all((sum((poly[j] * mu[i + j + shift] for j in range(m + 1))) == 0 for i in range(m)))',
    )
    rr = poly.complex_roots()
    require(
        len(rr) == m and all((mult == 1 for _, mult in rr)),
        'len(rr) == m and all((mult == 1 for _, mult in rr))',
    )
    require(
        all((z.imag.contains(0) and z.real > 0 for z, _ in rr)),
        'all((z.imag.contains(0) and z.real > 0 for z, _ in rr))',
    )
    xs = sorted([z.real for z, _ in rr], key=float)
    require(
        all((xs[i + 1] - xs[i] > 0 for i in range(len(xs) - 1))),
        'all((xs[i + 1] - xs[i] > 0 for i in range(len(xs) - 1)))',
    )
    return xs


def quadrature(mu, m, N, shift):
    xs = nodes(mu, m, shift)
    if shift:
        xs = [arb(0)] + xs
    nn = len(xs)
    V = arb_mat([[x**i for x in xs] for i in range(nn)])
    w = V.solve(arb_mat([[arb(mu[i])] for i in range(nn)]))
    require(
        all((w[j, 0] > 0 for j in range(nn))), 'all((w[j, 0] > 0 for j in range(nn)))'
    )
    out = sum((w[j, 0] * (1 + N * xs[j]).log() for j in range(nn)))
    return out
