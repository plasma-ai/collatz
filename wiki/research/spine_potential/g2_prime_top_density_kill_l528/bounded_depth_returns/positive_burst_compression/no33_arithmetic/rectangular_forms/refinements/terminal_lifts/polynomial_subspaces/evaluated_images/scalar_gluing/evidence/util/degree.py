"""Exact assignment dual and truncated series elimination with explicit precision."""

import flint
from .common import require

Q = flint.fmpq_poly


def weights(U):
    """Hungarian dual for maximum rectangular assignment; replay its certificate."""
    n, m = (len(U), len(U[0]))
    u = [0] * (n + 1)
    v = [0] * (m + 1)
    p = [0] * (m + 1)
    way = [0] * (m + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        mins = [10**100] * (m + 1)
        used = [False] * (m + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = 10**100
            j1 = 0
            for j in range(1, m + 1):
                if used[j]:
                    continue
                cur = -U[i0 - 1][j - 1] - u[i0] - v[j]
                if cur < mins[j]:
                    mins[j] = cur
                    way[j] = j0
                if mins[j] < delta:
                    delta = mins[j]
                    j1 = j
            for j in range(m + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    mins[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
    aa = [-x for x in u[1:]]
    bb = [-x for x in v[1:]]
    match = [(p[j] - 1, j - 1) for j in range(1, m + 1) if p[j]]
    W = sum((U[i][j] for i, j in match))
    require(
        len(match) == n and len({i for i, j in match}) == n,
        'Exact obligation: len(match) == n and len({i for i, j in match}) == n',
    )
    require(
        min(bb) >= 0 and sum(aa) + sum(bb) == W,
        'Exact obligation: min(bb) >= 0 and sum(aa) + sum(bb) == W',
    )
    require(
        all((aa[i] + bb[j] >= U[i][j] for i in range(n) for j in range(m))),
        'Exact obligation: all((aa[i] + bb[j] >= U[i][j] for i in range(n) for j in range(m)))',
    )
    return (aa, bb, W, match)


def val(p):
    return next((i for i, x in enumerate(p.coeffs()) if x), 10**100)


def inverse(p, N):
    out = [1 / p[0]]
    for j in range(1, N):
        out.append(
            -sum((p[k] * out[j - k] for k in range(1, j + 1)), flint.fmpq(0)) / p[0]
        )
    ans = Q(out)
    require((p * ans).truncate(N) == 1, 'Exact obligation: (p * ans).truncate(N) == 1')
    return ans


def degree_drop(U, precision=8):
    aa, bb, W, match = weights(U)
    n, m = (len(U), len(U[0]))
    Y = Q([0, 1])
    A = [
        [(Y ** (aa[i] + bb[j] - U[i][j])).truncate(precision) for j in range(m)]
        for i in range(n)
    ]
    initial_precision = precision
    drop = 0
    trace = []
    while A:
        nv, ii, jj = min(
            ((val(p), i, j) for i, row in enumerate(A) for j, p in enumerate(row))
        )
        rank = len(A)
        if nv >= precision:
            drop += rank * precision
            trace.append(dict(rank=rank, all_zero_to=precision))
            return dict(
                alpha=aa,
                beta=bb,
                W=W,
                match=match,
                drop=drop,
                exact=False,
                trace=trace,
                precision=initial_precision,
            )
        drop += rank * nv
        if nv:
            A = [[p.right_shift(nv) for p in row] for row in A]
            precision -= nv
        A[0], A[ii] = (A[ii], A[0])
        for row in A:
            row[0], row[jj] = (row[jj], row[0])
        pinv = inverse(A[0][0], precision)
        trace.append(
            dict(rank=rank, valuation=nv, row=ii, column=jj, constant=str(A[0][0][0]))
        )
        A = [
            [
                (A[i][j] - (A[i][0] * pinv * A[0][j]).truncate(precision)).truncate(
                    precision
                )
                for j in range(1, len(A[0]))
            ]
            for i in range(1, len(A))
        ]
    return dict(
        alpha=aa,
        beta=bb,
        W=W,
        match=match,
        drop=drop,
        exact=True,
        trace=trace,
        precision=initial_precision,
    )
