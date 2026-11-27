"""Centered test of partial homogeneous annihilation.

N columns; r=N-k actual rows and k constant homogeneous rows nu^(e*j).
For E subset {0,...,r-1}, subtract M times the corresponding fixed row
from each actual row in E. The resulting pencil has degree at most r-k.
Column and row scaling keep exactly the same original-bank variable.
"""

from __future__ import annotations

import time
from math import gcd, lcm

from flint import fmpq, fmpq_mat, fmpq_poly

from .centered import extension
from .core import bank, det_poly, evalmod, vp
from .exact import require


def bordered(N, k, which='first', a=3, eta=1, shift=0):
    r = N - k
    degree = r - k
    require(degree >= 1, 'exact obligation: degree >= 1')
    if which == 'first':
        E = list(range(k))
    elif which == 'last':
        E = list(range(r - k, r))
    elif which == 'middle':
        E = list(range((r - k) // 2, (r - k) // 2 + k))
    else:
        raise ValueError(which)
    t = time.monotonic()
    A, B = extension(shift, shift + (r - 1) + 10 * (N - 1), a, eta)
    nu = fmpq(a**10, 2**13)
    am = [
        [nu ** (i * j) if i not in E else fmpq(0) for j in range(N)] for i in range(r)
    ]
    bm = [
        [
            nu ** (i * j) * B[shift + i + 10 * j] / A[shift + i + 10 * j]
            for j in range(N)
        ]
        for i in range(r)
    ]
    am.extend([[fmpq(0)] * N for e in E])
    bm.extend([[nu ** (e * j) for j in range(N)] for e in E])

    def val(x):
        return fmpq_mat(
            [[am[i][j] * x + bm[i][j] for j in range(N)] for i in range(N)]
        ).det()

    values = [val(x) for x in range(degree + 1)]
    coeff = []
    while values:
        coeff.append(values[0])
        values = [values[i + 1] - values[i] for i in range(len(values) - 1)]
    poly = fmpq_poly()
    falling = fmpq_poly([1])
    X = fmpq_poly([0, 1])
    fac = 1
    for j, c in enumerate(coeff):
        if j:
            fac *= j
            falling *= X - (j - 1)
        poly += falling * c / fac
    require(
        poly(-1) == val(-1) and poly(degree + 2) == val(degree + 2),
        'exact obligation: poly(-1) == val(-1) and poly(degree + 2) == val(degree + 2)',
    )
    require(poly != 0, 'exact obligation: poly != 0')
    den = lcm(*(int(c.denominator) for c in poly))
    ints = [int(c * den) for c in poly]
    content = gcd(*ints)
    p = [c // content for c in ints]
    if p[-1] < 0:
        p = [-c for c in p]
    H = sum((abs(c) for c in p)).bit_length()
    bits = 2 * H + 512
    v = evalmod(p, bank(a, eta, 10, bits), 1 << bits)
    require(v != 0, 'exact obligation: v != 0')
    V = vp(v, 2)
    if k == 0 and shift == 0:
        ref = det_poly(list(range(N)), [10 * j for j in range(N)], a, eta, 10)[0]
        if ref[-1] < 0:
            ref = [-c for c in ref]
        require(p == ref, 'exact obligation: p == ref')
    return dict(
        N=N,
        k=k,
        r=r,
        E=E,
        shift=shift,
        a=a,
        eta=eta,
        degree=len(p) - 1,
        V=V,
        H=H,
        margin=V - H,
        perdegree=(V - H) / (len(p) - 1),
        seconds=time.monotonic() - t,
    )
