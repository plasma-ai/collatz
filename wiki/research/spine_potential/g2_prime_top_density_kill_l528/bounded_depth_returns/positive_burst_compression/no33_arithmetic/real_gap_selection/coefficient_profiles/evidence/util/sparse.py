"""Exact sparse reduction, with every original coefficient equation checked."""

import math
from flint import fmpz_mat, fmpz_poly as P, nmod_mat
from core import require


def coefficient_rows(n, ph, D, row_ids=None, ncols=None):
    nc = ncols if ncols is not None else 2 * n + 1
    out = []
    for i in row_ids if row_ids is not None else range(1, n + 1):
        by_exp = {}
        for k in range(nc):
            for j in range(D + 1):
                by_exp.setdefault(ph[i - k] + j, {})[k * (D + 1) + j] = 1
        out.extend(by_exp.values())
    return (out, nc * (D + 1))


def reduce_sparse(rows, N):
    parent = list(range(N))
    sign = [1] * N
    dead = [False] * N

    def find(a):
        if parent[a] != a:
            root, sg = find(parent[a])
            sign[a] *= sg
            parent[a] = root
        return (parent[a], sign[a])

    def red(row):
        out = {}
        for j, c in row.items():
            root, sg = find(j)
            if not dead[root]:
                out[root] = out.get(root, 0) + c * sg
        out = {j: c for j, c in out.items() if c}
        g = math.gcd(*out.values()) if out else 1
        return {j: c // g for j, c in out.items()}

    while True:
        changed = False
        for row in rows:
            r = red(row)
            if len(r) == 1:
                root = next(iter(r))
                if not dead[root]:
                    dead[root] = True
                    changed = True
            elif len(r) == 2 and all((abs(c) == 1 for c in r.values())):
                (a, ca), (b, cb) = r.items()
                parent[a] = b
                sign[a] = -ca * cb
                dead[b] = dead[b] or dead[a]
                changed = True
        if not changed:
            break
        rows = [red(r) for r in rows]
    mapping = [find(j) for j in range(N)]
    roots = sorted({root for root, sg in mapping if not dead[root]})
    pos = {j: k for k, j in enumerate(roots)}
    distinct = set()
    for row in rows:
        r = red(row)
        if r:
            sg = 1 if r[min(r)] > 0 else -1
            distinct.add(tuple(sorted(((pos[j], c * sg) for j, c in r.items()))))
    dense = [
        [dict(row).get(j, 0) for j in range(len(roots))] for row in sorted(distinct)
    ]
    return (dense, roots, mapping, dead, pos)


def body(n, ph, D, need_basis=True, prime=2**61 - 1):
    equations, N = coefficient_rows(n, ph, D)
    dense, roots, mapping, dead, pos = reduce_sparse(equations, N)
    rank = nmod_mat(dense, prime).rank() if dense else 0
    dim = len(roots) - rank
    info = dict(
        D=D,
        original_rows=len(equations),
        original_cols=N,
        reduced_rows=len(dense),
        reduced_cols=len(roots),
        modular_dimension=dim,
    )
    if not need_basis:
        return info
    if not roots:
        return ([], info)
    if dense:
        B = fmpz_mat(dense)
        L, U = B.transpose().lll(transform=True)
        require(U * B.transpose() == L, "U * B.transpose() == L")
        require(abs(int(U.det())) == 1, "abs(int(U.det())) == 1")
        kernel = [
            [int(U[i, j]) for j in range(U.ncols())]
            for i in range(L.nrows())
            if not any((L[i, j] for j in range(L.ncols())))
        ]
    else:
        kernel = [[int(i == j) for j in range(len(roots))] for i in range(len(roots))]
    info["exact_dimension"] = len(kernel)
    require(len(kernel) == dim, "Bad modular prime or unexpected rank calculation")
    if not kernel:
        return ([], info)
    lifted = [
        [0 if dead[root] else sg * r[pos[root]] for root, sg in mapping] for r in kernel
    ]
    for v in lifted:
        require(
            all((sum((c * v[j] for j, c in eq.items())) == 0 for eq in equations)),
            "all((sum((c * v[j] for j, c in eq.items())) == 0 for eq in equations))",
        )
    K = fmpz_mat(lifted).lll()
    pols = [
        [P([K[i, k * (D + 1) + j] for j in range(D + 1)]) for k in range(2 * n + 1)]
        for i in range(K.nrows())
    ]
    return (pols, info)
