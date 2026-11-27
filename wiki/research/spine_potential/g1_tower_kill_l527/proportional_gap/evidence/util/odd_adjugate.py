"""Exact point checks of the cofinal five-column polynomial adjugate lift."""

from __future__ import annotations

import math

from flint import fmpq, fmpq_mat

from util import polynomial_parameter as P, scalar_common as Q
from util.asymmetric_transfer import scale
from util.asymmetric_windows import expected
from util.odd_descent import a_source, parity_block, require, v2


def adjugate_point(h, a):
    m, D = 18 * h // 5, h // 6
    delta = D + 1
    den = expected(h, m, delta)[4]
    e = 20 * ((den + 19) // 20) - den
    require(e in (0, 6), 'chosen outer phase')
    ps = a_source(h, a, delta)
    L = 2 * h * m - h * h - delta * delta
    J = (26 * (m - D - 1) + 275) // 20
    require(max(p.degree() for p in ps) == L, 'exact source degree')
    require([p[0] for p in ps] == [1] + [0] * 19, 'constant source')
    require(
        all(v2(c) >= J for p in ps for k, c in enumerate(p) if k and c),
        'coefficientwise dyadic stability',
    )
    evaluated = [p(1) for p in ps]
    field = sum((Q.monomial(j) * c for j, c in enumerate(evaluated)), Q.ZERO)

    def mat(x):
        cols = []
        for j in range(20):
            z = Q.mul(Q.monomial(e + j), x)
            pa = Q.project(z)
            cols.append(
                [
                    Q.project(Q.mul(Q.monomial(k), z)) - w * pa
                    for k, w in list(P.WEIGHTS.items())[1:]
                ]
            )
        return fmpq_mat(20, 5, [c for row in cols for c in row]).transpose()

    M0, M = mat(Q.ONE), mat(field)
    R, rank = M0.rref()
    require(rank == 5, 'constant rank five')
    pick = [next(j for j in range(20) if R[i, j]) for i in range(5)]
    require(0 not in pick, 'constant target in descent kernel')
    B0 = fmpq_mat([[M0[i, j] for j in pick] for i in range(5)])
    B = fmpq_mat([[M[i, j] for j in pick] for i in range(5)])
    d0 = int(B0.det())
    c = (d0 & -d0).bit_length() - 1
    W = [fmpq(0) for _ in range(20)]
    W[0] = B.det() / 2**c
    for j, idx in enumerate(pick):
        BB = fmpq_mat(
            [[M[i, 0] if k == j else B[i, k] for k in range(5)] for i in range(5)]
        )
        W[idx] = -BB.det() / 2**c
    require(not any(M * fmpq_mat(20, 1, W)), 'exact point descent')
    require(all(int(x.q) % 2 for x in W), 'odd point denominators')
    require(
        all((int(x.p) % 2) == (j == 0) for j, x in enumerate(W)),
        'coefficientwise parity at point',
    )
    normalizer = a ** (5 * (L + 22 * h))
    require(
        all((x * normalizer).q == 1 for x in W),
        'full polynomial normalization at point',
    )
    v = [0] * (20 * (2 * D + 2))
    v[-20:] = [int(x * normalizer) for x in W]
    block, value = parity_block(h)
    require(sum(v[-20 + j] for j in block) % 2 == 1, 'odd original coset')
    sources = []
    for z in range(-D, D + 2):
        A, C, _, _ = Q.forms(h, m, z, a)
        sc = scale(h, m, z, a)
        sources.append((A * sc, C * sc))
    data = dict(h=h, a=a, d=5 * L, source=sources)
    raw = P.measure_inputs(data, v)
    require(
        raw and raw['value'] + raw['output_content_v2'] == value,
        'exact least bank value',
    )
    gg = math.gcd(*v)
    require(gg % 2 == 1, 'odd input gcd')
    primitive = P.measure_inputs(data, [x // gg for x in v])
    require(
        primitive and primitive['margin'] == raw['margin'],
        'complete price after input content',
    )
    precision = max(primitive['height'] + 128, primitive['value'] + 128)
    negative_bank = Q.bank(a, -1, 10, precision)
    c1, c0 = int(primitive['c1_hex'], 16), int(primitive['c0_hex'], 16)
    negative_value = (c1 * negative_bank + c0) % (1 << precision)
    require(
        negative_value and Q.vp_int(negative_value, 2) == primitive['value'],
        'signed-offset control',
    )
    return dict(
        h=h,
        a=a,
        e=e,
        L=L,
        J=J,
        minor_columns=pick,
        constant_minor=d0,
        degree_bound=5 * L,
        polynomial_normalizer_bits=normalizer.bit_length(),
        original_input_gcd_bits=gg.bit_length(),
        eta_negation_checked=True,
        raw=raw,
        primitive_input=primitive,
    )
