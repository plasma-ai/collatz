"""Exact rational-parameter polynomials and original-source measurement.

All checks remain active under optimized Python. Discovery/LLL is not replayed;
integer witnesses are checked against the defining polynomial equations.
"""

from __future__ import annotations

import math
from functools import cache

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat

from util import scalar_common as Q
from util.asymmetric_transfer import scale

WEIGHTS = {0: 1, 3: 1, 8: 2, 11: 2, 15: 2, 16: 2}


def require(condition, message):
    if not condition:
        raise ValueError(str(message))


@cache
def polys(h, m, delta, a):
    zs = [fmpq(2) ** 14 / a**11, fmpq(2) ** 13 / a**10]
    ms = [m - delta, m + delta]
    es = [fmpq_poly([1])]
    for s in range(2):
        for k in range(ms[s] + 1, m + h + 1):
            es.append(fmpq_poly([]))
            for i in range(len(es) - 1, 0, -1):
                es[i] += es[i - 1].left_shift(k) * zs[s]
    data = [[{} for _ in range(20)] for _ in range(3)]

    def add(out, e, k, c):
        kx, kr = divmod(k, 10)
        require(kx >= 0, 'exact obligation: kx >= 0')
        carry, er = divmod(e + 26 * kr, 20)
        c *= fmpq(2) ** carry / a**kr
        out[er][kx] = out[er].get(kx, fmpq(0)) + c

    for i, ep in enumerate(es):
        av = ep.right_shift(i * (i + 1) // 2) * (-1) ** i
        for k, c in enumerate(av):
            if not c:
                continue
            add(data[0], 15 * i, k, c)
            for s in range(2):
                for j in range(ms[s] - i + 1):
                    add(data[s + 1], 15 * (i + j), k + j * (j - 1) // 2, c * zs[s] ** j)

    def dense(ds):
        return fmpq_poly([ds.get(k, 0) for k in range(max(ds, default=-1) + 1)])

    A, B0, B1 = [[dense(d) for d in row] for row in data]
    b = fmpq(a, 2) ** 10
    C = [(B0[e] - b * B1[e] + b * A[e]) / a**10 for e in range(20)]
    return (A, C)


def tshift(v, j):
    out = [fmpq_poly([]) for _ in range(20)]
    for e, c in enumerate(v):
        q, r = divmod(e + j, 20)
        out[r] += c * 2**q
    return out


def project(v):
    return sum((v[e] * w for e, w in WEIGHTS.items()), fmpq_poly([]))


def build(h, a, d):
    m, D = (18 * h // 5, h // 6)
    ds = list(range(-D, D + 2))
    x = fmpq(2) ** 13 / a**10
    rows, outs, source, factors = ([], [], [], [])
    for delta in ds:
        A, C = polys(h, m, delta, a)
        directA, directC, _, _ = Q.forms(h, m, delta, a)
        r, z0, z1 = (Q.monomial(26, a), Q.monomial(295, a**11), Q.monomial(275, a**10))
        S = 2 * h * m + h * h + h - delta * delta
        F = Q.mul(Q.mul(Q.power(z0, h + delta), Q.power(z1, h - delta)), Q.power(r, S))
        require(
            [poly(x) for poly in A] == Q.coords(Q.mul(F, directA)),
            'exact obligation: [poly(x) for poly in A] == Q.coords(Q.mul(F, directA))',
        )
        require(
            [poly(x) for poly in C] == Q.coords(Q.mul(F, directC)),
            'exact obligation: [poly(x) for poly in C] == Q.coords(Q.mul(F, directC))',
        )
        ss = scale(h, m, delta, a)
        factors.append(F / ss)
        source.append((directA * ss, directC * ss))
        for e in range(20):
            AA, CC = (tshift(A, e), tshift(C, e))
            pA = project(AA)
            rows.append(
                [project(tshift(AA, k)) - w * pA for k, w in list(WEIGHTS.items())[1:]]
            )
            outs.append((pA(x), project(CC)(x)))
    n = len(rows)
    L = max(poly.degree() for row in rows for poly in row)
    nr, nc = (5 * (L + d + 1), n * (d + 1))
    mat = fmpq_mat(nc, nr)
    for j, row in enumerate(rows):
        for shift in range(d + 1):
            i = j * (d + 1) + shift
            for e, poly in enumerate(row):
                for k, c in enumerate(poly):
                    if c:
                        mat[i, e * (L + d + 1) + k + shift] = c
    integer = fmpz_mat(nc, nr)
    for j in range(nr):
        den = math.lcm(*(int(mat[i, j].q) for i in range(nc)))
        vals = [int(mat[i, j] * den) for i in range(nc)]
        gg = math.gcd(*vals)
        if gg:
            for i, v in enumerate(vals):
                integer[i, j] = v // gg
    return dict(
        constraints=rows,
        mat=integer,
        h=h,
        a=a,
        d=d,
        m=m,
        D=D,
        L=L,
        source=source,
        factors=factors,
        x=x,
        outs=outs,
        n=n,
        nc=nc,
        nr=nr,
    )


def measure(data, y):
    d, n = (data['d'], data['n'])
    x = data['x']
    ps = [
        sum((fmpq(int(y[j * (d + 1) + k])) * x**k for k in range(d + 1)), fmpq(0))
        for j in range(n)
    ]
    inputs = []
    for j, F in enumerate(data['factors']):
        U = sum((Q.monomial(e) * ps[20 * j + e] for e in range(20)), Q.ZERO)
        inputs.append(Q.mul(U, F))
    den = math.lcm(*(int(c.q) for U in inputs for c in Q.coords(U)))
    inputs = [U * den for U in inputs]
    iv = [int(c) for U in inputs for c in Q.coords(U)]
    gg = math.gcd(*iv)
    if not gg:
        return None
    inputs = [U / gg for U in inputs]
    iv = [int(c) for U in inputs for c in Q.coords(U)]
    answer = measure_inputs(data, iv)
    if answer:
        answer.update(
            coefficient_bits=max(abs(int(c)) for c in y).bit_length(),
            raw_denominator_bits=den.bit_length(),
            input_gcd_bits=gg.bit_length(),
            polynomial_hex=[hex(int(v)) for v in y],
        )
    return answer


def measure_inputs(data, iv):
    a = data['a']
    require(len(iv) == 20 * len(data['source']), 'complete original-input domain')
    inputs = [
        sum((Q.monomial(e) * iv[20 * j + e] for e in range(20)), Q.ZERO)
        for j in range(len(data['source']))
    ]
    A = sum((Q.mul(U, ac[0]) for U, ac in zip(inputs, data['source'])), Q.ZERO)
    C = sum((Q.mul(U, ac[1]) for U, ac in zip(inputs, data['source'])), Q.ZERO)
    for e, w in list(WEIGHTS.items())[1:]:
        require(
            Q.project(Q.mul(Q.monomial(e), A)) == w * Q.project(A),
            'exact obligation: Q.project(Q.mul(Q.monomial(e), A)) == w * Q.project(A)',
        )
    require(Q.project(A).q == Q.project(C).q == 1, 'integral scalar outputs')
    c1, c0 = (int(Q.project(A)), int(Q.project(C)))
    if not (c1 or c0):
        return None
    content = math.gcd(c1, c0)
    c1, c0 = (c1 // content, c0 // content)
    height = (abs(c1) + abs(c0)).bit_length()
    precision = max(4096, height + 512)
    rho = Q.bank(a, 1, 10, precision)
    ev = (c1 * rho - c0) % (1 << precision)
    require(ev, 'exact obligation: ev')
    val = Q.vp_int(ev, 2)
    X = [
        max(abs(int(c)) for z in ac for c in Q.coords(z)).bit_length()
        for ac in data['source']
    ]
    X0 = min(X)
    winput = max(
        (abs(v) * (1 << X[i // 20] - X0) for i, v in enumerate(iv))
    ).bit_length()
    triangle = 0
    for i, v in enumerate(iv):
        A0, C0 = data['source'][i // 20]
        e = i % 20
        triangle += abs(v) * (
            abs(int(Q.project(Q.mul(Q.monomial(e), A0))))
            + abs(int(Q.project(Q.mul(Q.monomial(e), C0))))
        )
    return dict(
        input_bits=max(abs(v) for v in iv).bit_length(),
        weighted_input_bits=winput,
        output_content_bits=content.bit_length(),
        output_content_v2=Q.vp_int(content, 2),
        content_hex=hex(content),
        c1_hex=hex(c1),
        c0_hex=hex(c0),
        input_hex=[hex(v) for v in iv],
        value=val,
        height=height,
        margin=val - height,
        triangle_height=(triangle // content).bit_length(),
    )


def check_formal(data, y, degree=None):
    """Check all five polynomial identities, before rational evaluation."""
    d = data['d'] if degree is None else degree
    require(len(y) == data['n'] * (d + 1), 'complete polynomial coefficient domain')
    totals = [fmpq_poly([]) for _ in range(5)]
    for j, row in enumerate(data['constraints']):
        u = fmpq_poly(y[j * (d + 1) : (j + 1) * (d + 1)])
        for e in range(5):
            totals[e] += u * row[e]
    require(not any(totals), 'five coefficientwise polynomial descent identities')
