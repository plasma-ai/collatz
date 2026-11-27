"""Exact two-component-separated polynomial kernels and their complete source pairs."""
from __future__ import annotations

import json
import math
import sys
import time
from fractions import Fraction as F
from functools import reduce
from pathlib import Path

from flint import fmpq, fmpq_poly

sys.set_int_max_str_digits(0)
from . import recurrent_sources as pc
from .checks import require


def fq(x):
    x = F(x)
    return fmpq(x.numerator, x.denominator)


def pol(x):
    return fmpq_poly([fq(x)])


def det(A):
    A = [row[:] for row in A]
    n = len(A)
    prev = pol(1)
    sign = 1
    for k in range(n - 1):
        if not A[k][k]:
            ix = next((i for i in range(k + 1, n) if A[i][k]))
            A[ix], A[k] = (A[k], A[ix])
            sign = -sign
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                val = A[i][j] * pivot - A[i][k] * A[k][j]
                quotient, remainder = divmod(val, prev)
                require(not remainder, 'Exact obligation: not remainder')
                A[i][j] = quotient
        for i in range(k + 1, n):
            A[i][k] = pol(0)
        prev = pivot
    return A[-1][-1] * sign


def source_pair(P, n, J):
    d = len(P) - 1
    values = [F(str(p(fq(pc.q)))) for p in P]
    lam = [x * pc.z ** (-j) for j, x in enumerate(values)]
    for t in range(n):
        for b in (0, 1):
            require(
                sum(
                    (
                        pc.q ** (t * j)
                        * pc.rho ** (b * j)
                        * pc.r ** pc.tape(J + t + j, 'thue')
                        * values[j]
                        for j in range(d + 1)
                    )
                )
                == 0,
                "Exact obligation: sum((pc.q ** (t * j) * pc.rho ** (b * j) * pc.r ** pc.tape(J + t + j, 'thue') * values[j] for j in range(d + 1))) == 0",
            )
    heads = [F(0)]
    for k in range(J + d):
        heads.append(heads[-1] + pc.q ** pc.C(k) * pc.h(k, 'actual'))
    mu = [lam[j] * pc.q ** (-pc.C(j) - J * j) for j in range(d + 1)]
    U = sum(mu)
    V = sum((mu[j] * heads[J + j] for j in range(d + 1)))
    raw = [27 * U, 35 * U + pc.c * V]
    den = math.lcm(*(x.denominator for x in raw))
    ints = [int(x * den) for x in raw]
    g = math.gcd(*ints)
    pair = [x // g for x in ints]
    H = max((abs(x).bit_length() for x in pair))
    nu = (
        10 * pc.C(J + n)
        + 38 * (J + n)
        + 5 * pc.C(2 * n)
        + pc.tape(J + 2 * n, 'thue')
        + pc.tape(J + 2 * n - 1, 'thue')
        - pc.tape(J + n - 1, 'thue')
        + pc.v2(values[2 * n])
    )
    for t in range(n, n + 3):
        R = sum(
            (pc.q ** (t * j) * pc.h(J + t + j, 'actual') * lam[j] for j in range(d + 1))
        )
        expect = (
            nu
            + 10 * (pc.C(J + t) - pc.C(J + n))
            + 38 * (t - n)
            + pc.tape(J + t, 'thue')
            - pc.tape(J + n, 'thue')
        )
        require(
            pc.v2(pc.q ** pc.C(J + t) * R) == expect,
            'Exact obligation: pc.v2(pc.q ** pc.C(J + t) * R) == expect',
        )
    K = pc.v2(den) + 11 + nu - pc.v2(g)
    residue = (pair[0] * pc.residue(K + 3, 'actual') + pair[1]) % (1 << K + 3)
    require(
        residue and pc.v2(residue) == K,
        'Exact obligation: residue and pc.v2(residue) == K',
    )
    return dict(
        K=K,
        H=H,
        margin=K - H,
        pair=list(map(str, pair)),
        denominator=str(den),
        content=str(g),
    )


def run(n, J):
    start = time.monotonic()
    d = 2 * n
    print('START', n, J, flush=True)
    A = []
    for t in range(n):
        for b in (0, 1):
            row = []
            for j in range(d + 1):
                coef = pc.r ** pc.tape(J + t + j, 'thue') * pc.rho ** (b * j)
                row.append(fmpq_poly([0] * (t * j) + [fq(coef)]))
            A.append(row)
    minors = [
        det([[row[k] for k in range(d + 1) if k != j] for row in A]) * (-1) ** j
        for j in range(d + 1)
    ]
    divisor = reduce(lambda a, b: a.gcd(b), minors)
    P = [m // divisor for m in minors]
    for row in A:
        require(
            sum((a * p for a, p in zip(row, P)), pol(0)) == 0,
            'Exact obligation: sum((a * p for a, p in zip(row, P)), pol(0)) == 0',
        )
    den = math.lcm(*(int(p[i].denominator) for p in P for i in range(p.degree() + 1)))
    contents = math.gcd(*(int(p[i] * den) for p in P for i in range(p.degree() + 1)))
    P = [
        p * (den // contents) if den % contents == 0 else p * fq(F(den, contents))
        for p in P
    ]
    require(
        all((p[i].denominator == 1 for p in P for i in range(p.degree() + 1))),
        'Exact obligation: all((p[i].denominator == 1 for p in P for i in range(p.degree() + 1)))',
    )
    deg = max((p.degree() for p in P))
    bits = max((abs(int(p[i])).bit_length() for p in P for i in range(p.degree() + 1)))
    rec = source_pair(P, n, J)
    summary = dict(
        n=n,
        d=d,
        J=J,
        degree=deg,
        coefficient_bits=bits,
        common_polynomial_degree=divisor.degree(),
        K=rec['K'],
        H=rec['H'],
        margin=rec['margin'],
        seconds=round(time.monotonic() - start, 3),
    )
    print(json.dumps(summary), flush=True)
    return dict(
        summary=summary,
        polynomials=[[str(p[i]) for i in range(p.degree() + 1)] for p in P],
        pair=rec,
    )


def replay():
    base = Path(__file__).resolve().parents[1] / 'assets'
    for n, J in [(2, 3), (3, 5), (4, 7), (5, 8), (6, 10), (8, 14)]:
        saved = json.loads((base / f'recurrent_separated_{n}_{J}.json').read_text())
        actual = run(n, J)
        actual['summary'].pop('seconds')
        require(
            actual == saved,
            'primitive separated generator, full polynomial gcd and actual pair',
        )
    return {'separated_generators': 6}
