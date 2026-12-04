"""Exact rational identities and explicitly scoped fixtures."""

from fractions import Fraction as F
from math import comb

from .checks import require
from .core import affine, decode
from .roots import pts, v2


def run():

    def poly_at(co, x):
        return sum((c * x**j for j, c in enumerate(co)))

    def poly_lin(co, a, b):
        out = [F(0)] * len(co)
        for i, c in enumerate(co):
            for j in range(i + 1):
                out[j] += c * comb(i, j) * a**j * b ** (i - j)
        return out

    w, xs, N, D = pts('121213')
    t = (1, 2, 2) * 4
    _, ys, Nt, Dt = pts(t)
    a, b = affine(w)
    c, e = affine(t)
    x = xs[0]
    y = ys[0]
    P = [x * x + y, -2 * x, F(1)]
    require(
        poly_lin(P, a, b) == [c * P[0] + e, c * P[1], c * P[2]],
        'poly_lin(P, a, b) == [c * P[0] + e, c * P[1], c * P[2]]',
    )
    require(
        poly_at(P, x) == y and 3 * max(ys) + 1 < 3 * max(xs) + 1,
        'poly_at(P, x) == y and 3 * max(ys) + 1 < 3 * max(xs) + 1',
    )
    require(
        D % 59 == 0 and D % (59 * 59) != 0 and (Dt % 59 == 0) and (Dt % (59 * 59) != 0),
        'D % 59 == 0 and D % (59 * 59) != 0 and (Dt % 59 == 0) and (Dt % (59 * 59) != 0)',
    )
    require(
        y.denominator == 5 and x.denominator == 59,
        'y.denominator == 5 and x.denominator == 59',
    )
    require(poly_at(P, 0).denominator != 1, 'poly_at(P, 0).denominator != 1')
    for ds, ws in ((11, '11221133'), (59, '121213')):
        w, xs, N, D = pts(ws)
        x = min(xs)
        p = ds
        d = x.denominator
        a = x.numerator
        R = pow(a, p, p * d)
        if not R % 2:
            R += p * d
        coeff = [F(comb(p, j) * d**j * (-a) ** (p - j), p * d) for j in range(p + 1)]
        coeff[0] += F(R, p * d)
        require(
            all((z.denominator == 1 for z in coeff)),
            'all((z.denominator == 1 for z in coeff))',
        )
        beta = poly_at(coeff, x)
        require(
            beta == F(R, p * d) and beta.denominator == p * d,
            'beta == F(R, p * d) and beta.denominator == p * d',
        )
        n = len(w) * p
        E = sum(w) * p
        Dt = 2**E - 3**n
        Ntarget = beta * Dt
        require(Ntarget.denominator == 1, 'Ntarget.denominator == 1')
        decoded = decode(Ntarget, n, E)
        fs = affine(w)
        ft = (fs[0] ** p, beta * (1 - fs[0] ** p))
        left = poly_lin(coeff, *fs)
        right = [ft[0] * z for z in coeff]
        right[0] += ft[1]
        require(left == right, 'left == right')
        z = beta
        M = 3 * max(xs) + 1
        overshoot = None
        for j in range(n):
            prod = 3 * z + 1
            if overshoot is None and prod >= M:
                overshoot = j
            e = v2(prod.numerator)
            z = prod / 2**e
        require(
            decoded is None and z != beta and (overshoot is not None),
            'decoded is None and z != beta and (overshoot is not None)',
        )
        expected = (
            (F(233, 121), 88, 154, 13) if ds == 11 else (F(6825, 3481), 354, 590, 10)
        )
        require(
            (beta, n, E, overshoot) == expected,
            'stated first-lift center and failure step',
        )
