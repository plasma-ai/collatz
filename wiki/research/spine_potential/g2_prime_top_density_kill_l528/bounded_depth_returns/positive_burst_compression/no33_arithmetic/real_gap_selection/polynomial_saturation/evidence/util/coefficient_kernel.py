"""Integral singleton/pair elimination before coefficient-kernel HNF.

Every eliminated relation identifies two coordinates up to sign or forces a
coordinate to zero. Thus no lattice index is lost. A nonzero common row gcd
can be divided because the target ring Z is torsion-free.
"""
import math
from flint import fmpz_mat
from algebra import saturated_kernel


def reduced_kernel(A, backend='hnf'):
    N = A.ncols()
    rows = [{j: int(A[i, j]) for j in range(N) if A[i, j]} for i in range(A.nrows())]
    parent = list(range(N)); sign = [1]*N; dead = [False]*N

    def find(a):
        if parent[a] != a:
            root, sg = find(parent[a])
            sign[a] *= sg
            parent[a] = root
        return parent[a], sign[a]

    def reduce_row(row):
        out = {}
        for j, c in row.items():
            root, sg = find(j)
            if not dead[root]:
                out[root] = out.get(root, 0)+c*sg
        out = {j: c for j, c in out.items() if c}
        g = math.gcd(*out.values()) if out else 1
        return {j: c//g for j, c in out.items()}

    while True:
        changed = False
        for row in rows:
            r = reduce_row(row)
            if len(r) == 1:
                root = next(iter(r))
                if not dead[root]:
                    dead[root] = True
                    changed = True
            elif len(r) == 2 and all(abs(c) == 1 for c in r.values()):
                (a, ca), (b, cb) = r.items()
                parent[a] = b
                sign[a] = -ca*cb
                dead[b] = dead[b] or dead[a]
                changed = True
        if not changed:
            break
        rows = [reduce_row(r) for r in rows]
    roots = sorted({find(j)[0] for j in range(N) if not dead[find(j)[0]]})
    pos = {j: k for k, j in enumerate(roots)}
    distinct = set()
    for row in rows:
        r = reduce_row(row)
        if r:
            sg = 1 if r[min(r)] > 0 else -1
            distinct.add(tuple(sorted((pos[j], c*sg) for j, c in r.items())))
    if distinct:
        B = fmpz_mat([[dict(r).get(j, 0) for j in range(len(roots))] for r in distinct])
        if backend == 'lll':
            L, U = B.transpose().lll(transform=True)
            if abs(int(U.det())) != 1:
                raise RuntimeError('Unimodular LLL kernel transform')
            if U*B.transpose() != L:
                raise RuntimeError('Kernel-transform identity')
            ker = [[int(U[i, j]) for j in range(U.ncols())]
                   for i in range(L.nrows()) if not any(L[i, j] for j in range(L.ncols()))]
        else:
            ker = saturated_kernel(B).tolist()
    else:
        ker = [[int(i == j) for j in range(len(roots))] for i in range(len(roots))]
    out = []
    mapping = [find(j) for j in range(N)]
    for r in ker:
        out.append([0 if dead[root] else sg*r[pos[root]] for root, sg in mapping])
    return out, dict(reduced_rows=len(distinct), reduced_cols=len(roots))
