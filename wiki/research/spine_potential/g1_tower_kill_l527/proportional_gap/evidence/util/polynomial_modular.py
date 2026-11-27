"""Exact finite-field rank certificates for rational-parameter descent."""

from __future__ import annotations

import time

from flint import nmod_mat, nmod_poly

from util.polynomial_parameter import WEIGHTS, Q, require


def emit(**values):
    pass


def polys(h, m, delta, a, p):
    """Return F_delta*(A,C), with F=z0^(h+d)z1^(h-d)r^S.

    Each of 20 coordinates is a polynomial in x=r**10.  Rational
    coefficients are reduced modulo p; 2*a is a unit there.
    """
    zs = [pow(2, 14, p) * pow(a, -11, p) % p, pow(2, 13, p) * pow(a, -10, p) % p]
    ms = [m - delta, m + delta]
    es = [nmod_poly([1], p)]
    for s in range(2):
        for k in range(ms[s] + 1, m + h + 1):
            es.append(nmod_poly([], p))
            for i in range(len(es) - 1, 0, -1):
                es[i] += es[i - 1].left_shift(k) * zs[s]
    data = [[{} for _ in range(20)] for _ in range(3)]

    def add(out, e, k, c):
        kx, kr = divmod(k, 10)
        require(kx >= 0, 'exact obligation: kx >= 0')
        carry, er = divmod(e + 26 * kr, 20)
        c = c * pow(2, carry, p) * pow(a, -kr, p) % p
        out[er][kx] = (out[er].get(kx, 0) + c) % p

    for i, ep in enumerate(es):
        av = ep.right_shift(i * (i + 1) // 2) * (-1) ** i
        for k, c in enumerate(av):
            if not c:
                continue
            add(data[0], 15 * i, k, int(c))
            for s in range(2):
                for j in range(ms[s] - i + 1):
                    add(
                        data[s + 1],
                        15 * (i + j),
                        k + j * (j - 1) // 2,
                        int(c) * pow(zs[s], j, p),
                    )

    def dense(ds):
        return nmod_poly([ds.get(k, 0) for k in range(max(ds, default=-1) + 1)], p)

    A, B0, B1 = [[dense(d) for d in row] for row in data]
    beta10 = pow(a * pow(2, -1, p), 10, p)
    C = [(B0[e] - beta10 * B1[e] + beta10 * A[e]) * pow(a, -10, p) for e in range(20)]
    return (A, C)


def t_shift(v, j, p):
    out = [nmod_poly([], p) for _ in range(20)]
    for e, c in enumerate(v):
        q, r = divmod(e + j, 20)
        out[r] += c * pow(2, q, p)
    return out


def project(v, p):
    return sum((v[e] * w for e, w in WEIGHTS.items()), nmod_poly([], p))


def scout(h, a, degrees, p):
    start = time.monotonic()
    m, D = (18 * h // 5, h // 6)
    ds = list(range(-D, D + 2))
    rows, outs = ([], [])
    x0 = pow(2, 13, p) * pow(a, -10, p) % p
    for delta in ds:
        A, C = polys(h, m, delta, a, p)
        directA, directC, _, _ = Q.forms(h, m, delta, a)
        r, z0, z1 = (Q.monomial(26, a), Q.monomial(295, a**11), Q.monomial(275, a**10))
        S = 2 * h * m + h * h + h - delta * delta
        F = Q.mul(Q.mul(Q.power(z0, h + delta), Q.power(z1, h - delta)), Q.power(r, S))
        for v, direct in ((A, directA), (C, directC)):
            expected = Q.coords(Q.mul(F, direct))
            require(
                [int(P(x0)) for P in v]
                == [int(c.p) * pow(int(c.q), -1, p) % p for c in expected],
                'exact obligation: [int(P(x0)) for P in v] == [int(c.p) * pow(int(c.q), -1, p) % p for c in expected]',
            )
        for j in range(20):
            AA, CC = (t_shift(A, j, p), t_shift(C, j, p))
            pA = project(AA, p)
            rows.append(
                [
                    project(t_shift(AA, e, p), p) - w * pA
                    for e, w in list(WEIGHTS.items())[1:]
                ]
            )
            outs.append((int(pA(x0)), int(project(CC, p)(x0))))
    n = len(rows)
    L = max(P.degree() for row in rows for P in row)
    emit(
        stage='polynomial_setup',
        h=h,
        a=a,
        p=p,
        inputs=n,
        constraint_degree=L,
        seconds=time.monotonic() - start,
    )
    records = []
    for degree in degrees:
        nr, nc = (5 * (L + degree + 1), n * (degree + 1))
        mat = nmod_mat(nr + 2, nc, p)
        for j, row in enumerate(rows):
            for shift in range(degree + 1):
                col = j * (degree + 1) + shift
                for e, P in enumerate(row):
                    for k, c in enumerate(P):
                        if c:
                            mat[e * (L + degree + 1) + k + shift, col] = c
                for e in range(2):
                    mat[nr + e, col] = outs[j][e] * pow(x0, shift, p) % p
        base = nmod_mat([[mat[i, j] for j in range(nc)] for i in range(nr)], p)
        rank, aug = (base.rank(), mat.rank())
        emit(
            stage='polynomial_rank',
            h=h,
            a=a,
            p=p,
            degree=degree,
            rows=nr,
            columns=nc,
            constraint_rank=rank,
            kernel_dimension=nc - rank,
            scalar_output_rank=aug - rank,
            seconds=time.monotonic() - start,
        )
        records.append((degree, nr, nc, rank, aug))
    return records
