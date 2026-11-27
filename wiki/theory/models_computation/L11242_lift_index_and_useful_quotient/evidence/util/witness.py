"""Complete ordinary-source prices for the nontrivial toric-lift fixtures."""

import importlib.util
import json
import math
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

from . import schur as s

qd = s.qd


def v2(x):
    x = abs(x)
    if not x:
        raise ValueError('zero valuation')
    return (x & -x).bit_length() - 1


def make(word, j, expected, adjacent):
    d = j + 1
    k = 2 * j
    p, q, r = 243, 128, 115
    E, monos, _ = qd.reduced_generators(word, d)
    A = qd.efficient_contacts(word, E, monos, k)
    T = s.block(A, range(j), range(j))
    U = s.block(A, range(j), range(j, 3 * j + 2))
    V = s.block(A, range(j, 2 * j), range(j))
    W = s.block(A, range(j, 2 * j), range(j, 3 * j + 2))
    det = int(T.det())
    R = fmpq_mat(T).inv() * fmpq_mat(U)
    schur = fmpq_mat(W) - fmpq_mat(V) * R
    den = math.lcm(*(int(x.denominator) for row in schur.tolist() for x in row))
    SI = fmpz_mat([[int(x * den) for x in row] for row in schur.tolist()])
    K0 = qd.kernel(SI)
    ys = qd.native(word)
    y0 = ys[0]
    n = 36 * ((y0 + 9) // 115) - 5
    for row in [adjacent]:
        c = list(map(int, row))
        toric = -(R * fmpq_mat([[x] for x in c]))
        order = math.lcm(*(int(x.denominator) for line in toric.tolist() for x in line))
        if order != expected:
            continue
        mixed = [int(order * toric[i, 0]) for i in range(j)] + [order * x for x in c]
        quad = [
            sum(mixed[i] * int(E[i, h]) for i in range(len(mixed)))
            for h in range(E.ncols())
        ]
        linear = qd.lowering(quad, monos, word, d)
        value = sum(a * y for a, y in zip(linear, ys))
        if not value:
            continue
        an = sum(linear[i] * p**i * q ** (d - i) for i in range(d + 1))
        bn = sum(
            linear[i]
            * q ** (d - i)
            * sum(word[h] * q**h * p ** (i - 1 - h) for h in range(i))
            for i in range(d + 1)
        )
        g = math.gcd(115 * an, 251 * an + 36 * 115 * bn)
        pair = [115 * an // g, (251 * an + 36 * 115 * bn) // g]
        pv = pair[0] * n + pair[1]
        precision = 7 * (k + d) + 2 - v2(g)
        height = sum(abs(a) * F(p, q) ** i for i, a in enumerate(linear))
        s.need(
            A * fmpz_mat([[x] for x in mixed]) == fmpz_mat(k, 1), 'exact mixed contacts'
        )
        s.need(q**d * value == an * y0 + 115 * bn, 'exact source polynomial')
        s.need(pv * g == 36 * q**d * value, 'primitive original value')
        s.need(value % q**k == 0 and v2(pv) >= precision, 'paid primitive precision')
        s.need((y0 + 1) * height >= q**k, 'necessary useful height')
        return dict(
            J=j,
            word=word,
            source=str(y0),
            original=str(n),
            endpoints=[str(y) for y in ys],
            hankel_det=det,
            lift_index=s.inspect(word, j)['lift_index'],
            relaxed_adjacent=c,
            relaxed_toric=[str(toric[i, 0]) for i in range(j)],
            order=order,
            mixed=mixed,
            quadratic=quad,
            linear=linear,
            linear_value=str(value),
            source_A=str(an),
            source_B=str(bn),
            content=str(g),
            primitive_pair=[str(x) for x in pair],
            primitive_value=str(pv),
            precision=precision,
            actual_valuation=v2(pv),
            coefficient_norm=sum(abs(x) for x in quad),
            linear_height=str(height),
        )
    raise RuntimeError('no useful nonintegral relaxed row')
