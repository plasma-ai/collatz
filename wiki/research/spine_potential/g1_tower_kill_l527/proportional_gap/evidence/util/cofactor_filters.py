"""Finite q-cofactor differences with complete denominators and content."""

from __future__ import annotations

import math
import time

from flint import fmpq

from .affine_norm import require
from .core import bank, sequence
from .rectangular import clocks, primitive_minor


def v2(x):
    require(x, 'Exact finite obligation: x')
    x = abs(int(x))
    return (x & -x).bit_length() - 1


def inspect(row, rho, prec):
    den = math.lcm(*(int(v.denominator) for v in row))
    ints = [int(v * den) for v in row]
    g = math.gcd(*ints)
    require(g, 'Exact finite obligation: g')
    prim = [v // g for v in ints]
    while prim[-1] == 0:
        prim.pop()
    value = 0
    mod = 1 << prec
    for c in reversed(prim):
        value = (value * rho + c) % mod
    require(
        value and v2(value) < prec - 50,
        'Exact finite obligation: value and v2(value) < prec - 50',
    )
    H = sum(map(abs, prim)).bit_length()
    return dict(
        degree=len(prim) - 1,
        V=v2(value),
        H=H,
        margin=v2(value) - H,
        rawV=v2(value) - v2(den) + v2(g),
        denominator_bits=den.bit_length(),
        denominator_v2=v2(den),
        content_bits=g.bit_length(),
        content_v2=v2(g),
    )


def run(n, maxr=4, shifts=(0,), a=3, eta=1):
    start = time.monotonic()
    A, B = sequence(a, eta, 10, 10 * (max(shifts) + n + maxr) + n + maxr + 10)
    prec = clocks(n)(tuple(range(max(shifts), max(shifts) + n))) + 10000
    rho = bank(a, eta, 10, prec)
    X = fmpq(2**13, a**10)
    allrows = []
    for s in shifts:
        Fs = []
        for r in range(maxr + 1):
            p = primitive_minor(A, B, n + r, tuple(range(s, s + n + r)))
            f = [fmpq(math.comb(j + r, r) * p[j + r], p[-1]) for j in range(n + 1)]
            inverseC = fmpq(1)
            for i in range(1, n + 1):
                for j in range(1, r + 1):
                    inverseC *= 1 - X ** (i + j - 1)
            Fs.append([x * inverseC for x in f])
        coeffs = [fmpq(1)]
        for R in range(maxr + 1):
            if R:
                root = X ** (R - 1)
                coeffs = (
                    [-root * coeffs[0]]
                    + [coeffs[i - 1] - root * coeffs[i] for i in range(1, len(coeffs))]
                    + [coeffs[-1]]
                )
            row = [
                sum((coeffs[r] * Fs[r][j] for r in range(R + 1)), fmpq(0))
                for j in range(n + 1)
            ]
            ans = dict(
                n=n,
                s=s,
                R=R,
                a=a,
                eta=eta,
                result=inspect(row, rho, prec),
                seconds=round(time.monotonic() - start, 3),
            )
            allrows.append(ans)
    return allrows
