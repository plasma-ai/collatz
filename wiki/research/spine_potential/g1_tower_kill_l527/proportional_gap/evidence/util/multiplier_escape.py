"""Exact rational tests of fixed field-multiplier escape from descent kernels."""

from __future__ import annotations

import json

from flint import fmpq_mat

from util.asymmetric_windows import require
from util.field_descent import ZERO, monomial, mul, project


def null_rows(M):
    H, r = M.rref()
    piv = [next(j for j in range(M.ncols()) if H[i, j]) for i in range(r)]
    free = [j for j in range(M.ncols()) if j not in piv]
    rows = []
    for j in free:
        row = [0] * M.ncols()
        row[j] = 1
        for i, p in enumerate(piv):
            row[p] = -H[i, j]
        rows.append(row)
    B = fmpq_mat(rows)
    require(
        M * B.transpose() == fmpq_mat(M.nrows(), len(rows)), 'exact nullspace basis'
    )
    return B


def makefield(row):
    return sum((monomial(j) * x for j, x in enumerate(row)), ZERO)


def run():
    E = [3, 8, 11, 15, 16]
    weights = [1, 2, 2, 2, 2]
    D = fmpq_mat(
        [
            [project(monomial(j + e)) - w * project(monomial(j)) for j in range(20)]
            for e, w in zip(E, weights)
        ]
    )
    K = null_rows(D)
    WD = fmpq_mat(
        [[D[i, j] for j in range(20)] for i in range(5)]
        + [[project(monomial(j)) for j in range(20)]]
    )
    W = null_rows(WD)
    out = {'dim_K5': K.nrows(), 'dim_W': W.nrows()}
    for name, base, extra in [
        ('stabilize_K5', K, False),
        ('W_to_K5', W, False),
        ('stabilize_W', W, True),
    ]:
        equations = []
        for i in range(base.nrows()):
            A = makefield([base[i, j] for j in range(20)])
            equations.extend(
                [
                    [
                        project(mul(monomial(j + e), A))
                        - w * project(mul(monomial(j), A))
                        for j in range(20)
                    ]
                    for e, w in zip(E, weights)
                ]
            )
            if extra:
                equations.append([project(mul(monomial(j), A)) for j in range(20)])
        MM = fmpq_mat(equations)
        B = null_rows(MM)
        NN = fmpq_mat([[MM[i, j] for j in range(1, 20)] for i in range(MM.nrows())])
        RR, rank = NN.transpose().rref()
        selected = [next(j for j in range(RR.ncols()) if RR[i, j]) for i in range(rank)]
        minor = fmpq_mat([[NN[i, j] for j in range(19)] for i in selected])
        require(
            rank == 19
            and minor.det() != 0
            and all(not MM[i, 0] for i in range(MM.nrows())),
            'rank nineteen and rational scalar nullspace',
        )
        out[name] = {
            'dimension': B.nrows(),
            'basis': [[str(B[i, j]) for j in range(20)] for i in range(B.nrows())],
            'rank19_minor_rows': selected,
            'rank19_minor_det': str(minor.det()),
        }
    restrictions = []
    for j in range(1, 20):
        H = fmpq_mat(
            [[D[i, k] for k in range(20)] for i in range(5)]
            + [
                [
                    project(monomial(k + j + e)) - w * project(monomial(k + j))
                    for k in range(20)
                ]
                for e, w in zip(E, weights)
            ]
        )
        B = null_rows(H)
        Z = fmpq_mat(
            [[project(monomial(k)), project(monomial(k + j))] for k in range(20)]
        )
        dim = B.nrows()
        outdim = (B * Z).rank()
        restrictions.append(
            dict(
                multiplier=j,
                dimension=dim,
                output_A_rank=outdim,
                zero_projected_A_dimension=dim - outdim,
            )
        )
    out['two_multiplier_restrictions'] = restrictions
    print(json.dumps(out), flush=True)
    return out
