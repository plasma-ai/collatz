"""Exact exploratory test of globally shifted mixed grids in one original bank.

Negative reset indices are a rational recurrence extension, never orbit states.
All coefficient denominators and the complete content are removed explicitly.
"""

from __future__ import annotations

import time
from math import gcd, lcm

from flint import fmpq, fmpq_mat

from .core import bank, det_poly, evalmod, vp
from .exact import require


def extension(lo, hi, a=3, eta=1):
    q = fmpq(a, 2)
    A, B = ({0: fmpq(1024)}, {0: fmpq(0)})
    for i in range(max(0, hi)):
        g = (3 * (11 + i) + 9) // 10
        factor = q ** (10 + i) * fmpq(2) ** (-g)
        carry = eta * (1 - fmpq(2) ** (-g))
        A[i + 1], B[i + 1] = (factor * A[i], factor * B[i] + carry)
    for i in range(-1, min(0, lo) - 1, -1):
        g = (3 * (11 + i) + 9) // 10
        factor = q ** (10 + i) * fmpq(2) ** (-g)
        carry = eta * (1 - fmpq(2) ** (-g))
        A[i], B[i] = (A[i + 1] / factor, (B[i + 1] - carry) / factor)
    for i in range(lo, hi):
        g = (3 * (11 + i) + 9) // 10
        factor = q ** (10 + i) * fmpq(2) ** (-g)
        carry = eta * (1 - fmpq(2) ** (-g))
        require(
            A[i + 1] == factor * A[i], 'exact obligation: A[i + 1] == factor * A[i]'
        )
        require(
            B[i + 1] == factor * B[i] + carry,
            'exact obligation: B[i + 1] == factor * B[i] + carry',
        )
    return (A, B)


def shifted(n, shift, step=10, a=3, eta=1, rowstep=1):
    t0 = time.monotonic()
    lo, hi = (shift, shift + (step + rowstep) * (n - 1))
    A, B = extension(lo, hi, a, eta)
    am = fmpq_mat(
        [[A[shift + rowstep * i + step * j] for j in range(n)] for i in range(n)]
    )
    bm = fmpq_mat(
        [[B[shift + rowstep * i + step * j] for j in range(n)] for i in range(n)]
    )
    determinant = am.det()
    require(determinant != 0, 'exact obligation: determinant != 0')
    poly = (-am.solve(bm)).charpoly() * determinant
    den = lcm(*(int(c.denominator) for c in poly))
    ints = [int(c * den) for c in poly]
    content = gcd(*ints)
    prim = [c // content for c in ints]
    if prim[-1] < 0:
        prim = [-c for c in prim]
    H = sum((abs(c) for c in prim)).bit_length()
    bits = 2 * H + 256
    rho = bank(a, eta, 10, bits)
    value = evalmod(prim, rho, 1 << bits)
    require(value != 0, 'No nonvanishing certificate at chosen precision')
    V = vp(value, 2)
    require(V < bits - 16, 'exact obligation: V < bits - 16')
    c2, c3 = (vp(content, 2), vp(content, a))
    if shift == 0:
        ref = det_poly(
            [rowstep * i for i in range(n)], [step * j for j in range(n)], a, eta, 10
        )[0]
        if ref[-1] < 0:
            ref = [-x for x in ref]
        require(prim == ref, 'exact obligation: prim == ref')
    return dict(
        n=n,
        shift=shift,
        rowstep=rowstep,
        step=step,
        a=a,
        eta=eta,
        V=V,
        H=H,
        margin=V - H,
        normalized=(V - H) / n**3,
        c2=c2,
        c3=c3,
        restbits=(content // (2**c2 * a**c3)).bit_length(),
        den2=vp(den, 2),
        den3=vp(den, a),
        seconds=round(time.monotonic() - t0, 3),
    )
