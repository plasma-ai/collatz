"""First test of all degree reductions by differentiation of centered grids."""

from __future__ import annotations

from fractions import Fraction
from math import factorial, gcd, lcm

from flint import fmpq_mat

from .centered import bank, evalmod, extension, vp
from .exact import require


def primitive(coeffs):
    den = lcm(*(int(c.denominator) for c in coeffs))
    cs = [int(c * den) for c in coeffs]
    content = gcd(*cs)
    return [c // content for c in cs]


def test(n, shift, a=3, eta=1):
    A, B = extension(shift, shift + 11 * (n - 1), a, eta)
    am = fmpq_mat([[A[shift + i + 10 * j] for j in range(n)] for i in range(n)])
    bm = fmpq_mat([[B[shift + i + 10 * j] for j in range(n)] for i in range(n)])
    poly = primitive(list((-am.solve(bm)).charpoly() * am.det()))
    bits = 2 * sum((abs(c) for c in poly)).bit_length() + 1024
    rho = bank(a, eta, 10, bits)
    out = []
    for k in range(n):
        cs = [poly[j + k] * factorial(j + k) // factorial(j) for j in range(n - k + 1)]
        content = gcd(*cs)
        cs = [c // content for c in cs]
        height = sum((abs(c) for c in cs)).bit_length()
        value = evalmod(cs, rho, 1 << bits)
        require(value, 'exact obligation: value')
        val = vp(value, 2)
        require(val < bits - 16, 'exact obligation: val < bits - 16')
        out.append(
            dict(
                k=k,
                degree=n - k,
                V=val,
                H=height,
                margin=val - height,
                per_degree=(val - height) / (n - k),
            )
        )
    return dict(
        n=n,
        shift=shift,
        a=a,
        eta=eta,
        derivatives=out,
        best=max(out, key=lambda r: Fraction(r['margin'], r['degree'])),
    )
