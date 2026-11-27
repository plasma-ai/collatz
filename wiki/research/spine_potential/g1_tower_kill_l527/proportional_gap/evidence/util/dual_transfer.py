"""Exact first tests for transfer elimination; finite identities, not a cofinal proof."""

from __future__ import annotations

import json
import math
import time

from flint import fmpq_mat, fmpq_poly, fmpz_mat

from util.asymmetric_windows import coords, inv, log2int, monomial, mul, require
from util.covolume_determinants import norm
from util.covolume_dual import build, logq, reduce_gram


def emit(**kw):
    print(json.dumps(kw), flush=True)


def bits(x):
    cc = coords(x)
    den = math.lcm(*(int(c.q) for c in cc))
    return dict(
        den=den.bit_length(),
        num=max(abs(int(c * den)) for c in cc).bit_length(),
        one_norm=logq(sum(abs(c) for c in cc)),
    )


def matrix_of(xs):
    return fmpq_mat(
        [
            [c for x in row for c in coords(mul(monomial(e), x))]
            for row in xs
            for e in range(20)
        ]
    )


def integral_ideal(xs):
    mat = matrix_of([[x] for x in xs])
    den = math.lcm(*(int(x.q) for x in mat.entries()))
    integer = fmpz_mat(
        [[int(mat[i, j] * den) for j in range(mat.ncols())] for i in range(mat.nrows())]
    )
    H = integer.hnf()
    B = fmpz_mat([[H[i, j] for j in range(20)] for i in range(20)])
    return den, B


def main(h, a):
    start = time.monotonic()
    d = build(h, a)
    U = [
        [d['AC'][j][0], d['ss'][j] * d['fs'][j][2][0], d['ss'][j] * d['fs'][j][2][1]]
        for j in range(d['k'])
    ]
    P = matrix_of(U[:3])
    C = matrix_of(U) * P.inv()
    emit(
        stage='transfer',
        h=h,
        a=a,
        X=d['X'],
        den_bits=d['den'].bit_length(),
        one_norm=max(logq(sum(abs(C[i, j]) for j in range(60))) for i in range(d['n'])),
    )
    denI, I = integral_ideal([x[0] for x in U])
    nI = math.lcm(
        *(
            int(x.q)
            for x in (
                fmpq_mat([[int(i == 0) for i in range(20)]]) * fmpq_mat(I).inv() * denI
            ).entries()
        )
    )
    emit(
        stage='A_ideal',
        h=h,
        den=denI,
        index_log=log2int(abs(I.det())) - 20 * log2int(denI),
        scalar_log=log2int(nI),
        Xmin=min(d['X']),
    )
    Qinv = d['Q'].inv()
    T, red, lengths = reduce_gram(Qinv, passes=60)
    indices = [i for i in range(60) if all(d['EL'][i, j] == 0 for j in range(60, 65))]
    extension = fmpz_mat([[int(j == indices[i]) for i in range(55)] for j in range(60)])
    ext = fmpq_mat(d['ET']).inv() * fmpq_mat(extension) * fmpq_mat(T.transpose())
    require(all(x.q == 1 for x in ext.entries()), 'integral source dual extension')
    phys = d['L'].inv() * ext
    values = matrix_of(U) * phys
    require(
        all(x.q == 1 for x in values.entries()), 'all source coordinate traces integral'
    )

    def fromtrace(j, col):
        # Tr(gamma*t^e)=20 gamma0 for e=0, 40 gamma_(20-e) otherwise.
        return fmpq_poly(
            [values[20 * j, col] / 20]
            + [values[20 * j + 20 - e, col] / 40 for e in range(1, 20)]
        )

    x = [fromtrace(j, 0) for j in range(d['k'])]
    # A-normalized differences remove every real descent correction.
    deltas = [mul(x[j], U[0][0]) - mul(x[0], U[j][0]) for j in range(1, d['k'])]
    for j, Delta in enumerate(deltas, 1):
        require(bool(Delta), 'retained nonzero pair eliminant')
        normalized = mul(Delta, inv(mul(U[0][0], U[j][0])))
        normv = norm(Delta)
        emit(
            stage='eliminant',
            h=h,
            a=a,
            j=j,
            zero=not Delta,
            dual_length=lengths[0],
            Delta=bits(Delta),
            norm_average=logq(abs(normv)) / 20 if normv else None,
            normalized=bits(normalized),
        )
    # Full field transfer: the algebraic value differences vanish, not just their correction.
    xv = fmpq_mat([[values[i, 0]] for i in range(60)])
    residual = C * xv - fmpq_mat([[values[i, 0]] for i in range(d['n'])])
    require(
        all(not z for z in residual.entries()), 'transfer eliminant is identically zero'
    )
    detL = abs(d['L'].det())
    adj = []
    for j in range(d['k'] - 2):
        J = matrix_of(U[j : j + 3]).det()
        q = abs(J) / detL
        require(q.q == 1, 'adjacent source submodule index')
        adj.append(logq(q))
    emit(
        stage='adjacent_indices',
        h=h,
        log_indices=adj,
        source_index_log=logq(detL),
        dual_lengths=[min(lengths), max(lengths)],
        seconds=time.monotonic() - start,
    )
