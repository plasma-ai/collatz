"""Saturate each rank-one field relation before bounding integral lifts."""

from __future__ import annotations

import math
import time

from flint import fmpq_mat

from util.asymmetric_transfer import connection, scale
from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    fmpz_mat,
    forms,
    inv,
    log2int,
    monomial,
    mul,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(h, a=3, return_cover=False):
    started = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    ds = list(range(-D, D + 2))
    ss = [scale(h, m, d, a) for d in ds]
    fs = [forms(h, m, d, a) for d in ds]
    AC = [[ss[j] * f[0], ss[j] * f[1]] for j, f in enumerate(fs)]
    X = [max((abs(int(c)) for x in ac for c in coords(x))).bit_length() for ac in AC]
    wt = [1 << x - min(X) for x in X]
    total = 0
    records = []
    for ind, d in enumerate(range(-D, D - 1)):
        gam, _ = connection(h, m, d, a)
        qs = [
            mul(x, inv(gam[3])) * ss[ind + 3] / ss[ind + j] for j, x in enumerate(gam)
        ]
        require(qs[3] == ONE, 'Exact obligation: qs[3] == ONE')
        mats = [
            [[c for c in coords(mul(monomial(j), q))] for j in range(20)] for q in qs
        ]
        den = math.lcm(*(int(c.q) for B in mats for row in B for c in row))
        J = fmpz_mat(
            [[int(B[j][i] * den) for j in range(20)] for B in mats for i in range(20)]
        )
        H = J.hnf()
        B = fmpz_mat([[H[i, j] for j in range(20)] for i in range(20)])
        I = fmpq_mat(B.transpose()).inv() * den
        require(
            all((I[i, j].q == 1 for i in range(20) for j in range(20))),
            'Exact obligation: all((I[i, j].q == 1 for i in range(20) for j in range(20)))',
        )
        rows = []
        for i in range(20):
            u = sum((I[i, j] * monomial(j) for j in range(20)), ZERO)
            rr = [c for q in qs for c in coords(mul(u, q))]
            require(
                all((c.q == 1 for c in rr)),
                'Exact obligation: all((c.q == 1 for c in rr))',
            )
            rows.append([int(c) for c in rr])
        w0 = min(wt[ind : ind + 4])
        ww = [wt[ind + j // 20] // w0 for j in range(80)]
        L = fmpz_mat([[x * w for x, w in zip(row, ww)] for row in rows])
        LL, U = L.lll(transform=True)
        require(
            U * L == LL and abs(int(U.det())) == 1,
            'Exact obligation: U * L == LL and abs(int(U.det())) == 1',
        )
        reduced = []
        for i in range(20):
            require(
                all((int(LL[i, j]) % ww[j] == 0 for j in range(80))),
                'Exact obligation: all((int(LL[i, j]) % ww[j] == 0 for j in range(80)))',
            )
            row = [int(LL[i, j]) // ww[j] for j in range(80)]
            yy = [
                sum((row[20 * j + e] * monomial(e) for e in range(20)), ZERO)
                for j in range(4)
            ]
            require(
                all((yy[j] == mul(yy[3], qs[j]) for j in range(4))),
                'Exact obligation: all((yy[j] == mul(yy[3], qs[j]) for j in range(4)))',
            )
            for f in [0, 1]:
                require(
                    sum((mul(yy[j], AC[ind + j][f]) for j in range(4)), ZERO) == ZERO,
                    'Exact obligation: sum((mul(yy[j], AC[ind + j][f]) for j in range(4)), ZERO) == ZERO',
                )
                require(
                    sum(
                        (mul(yy[j], ss[ind + j] * fs[ind + j][2][f]) for j in range(4)),
                        ZERO,
                    )
                    == ZERO,
                    'local integer relation vanishes in both separate theta sources',
                )
            reduced.append(row)
        norms = [max((abs(int(LL[i, j])) for j in range(80))) * w0 for i in range(20)]
        total += sum(norms)
        records.append(
            dict(
                d=d,
                loglength=[
                    round(log2int(min(norms)), 5),
                    round(log2int(max(norms)), 5),
                ],
            )
        )
    answer = dict(
        h=h,
        m=m,
        D=D,
        a=a,
        independent_relations=20 * (len(ds) - 3),
        local_blocks=records,
        kernel_cover_logupper=round(log2int(total) - 1, 5),
        seconds=round(time.monotonic() - started, 3),
    )
    return (answer, total) if return_cover else answer
