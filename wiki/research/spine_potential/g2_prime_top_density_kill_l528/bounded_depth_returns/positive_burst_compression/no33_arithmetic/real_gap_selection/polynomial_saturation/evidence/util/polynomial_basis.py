"""Exact finite-field polynomial kernel reduction, with optional Q check.

Experiments are modular unless lifted and checked over Z[q].  Row operations
are unimodular.  A weak-Popov reduction of the zero-row transforms gives
minimal kernel indices over the specified field, not automatically over Q.
"""
import sys
import json
import time
from flint import nmod_poly, fmpq_poly, fmpz_poly, ctx
from algebra import phi_table

ctx.threads = 1


def row_reduce(rows, transform=None):
    ops = 0
    while True:
        piv = {}
        pair = None
        for i, r in enumerate(rows):
            ds = [v.degree() for v in r]
            d = max(ds)
            if d < 0:
                continue
            p = max(j for j, a in enumerate(ds) if a == d)
            if p in piv:
                j, e = piv[p]
                pair = (i, j, p) if d >= e else (j, i, p)
                break
            piv[p] = (i, d)
        if pair is None:
            return ops
        i, j, p = pair
        f, rem = divmod(rows[i][p], rows[j][p])
        if not f:
            raise RuntimeError('Nondecreasing polynomial division')
        rows[i] = [a - f*b for a, b in zip(rows[i], rows[j])]
        if transform is not None:
            transform[i] = [a-f*b for a, b in zip(transform[i], transform[j])]
        ops += 1
        if ops > 200000:
            raise RuntimeError('Operation brake')


def kernel(w, n, prime=2**61-1, rational=False, certify=False):
    if rational:
        poly = fmpq_poly
    else:
        poly = lambda a: nmod_poly(a, prime)
    N = 2*n+1
    phi = phi_table(w, n)
    A = [[poly([0]*phi[i-k]+[1]) for i in range(1,n+1)] for k in range(N)]
    rows = [[x for x in r] for r in A]
    U = [[poly([int(i==j)]) for j in range(N)] for i in range(N)]
    ops = row_reduce(rows, U)
    K = [u for a, u in zip(rows, U) if not any(a)]
    if len(K) != n+1:
        raise RuntimeError(('Kernel rank', len(K)))
    ops2 = row_reduce(K)
    degs = sorted(max(x.degree() for x in r) for r in K)
    for r in K:
        for i in range(n):
            if sum((r[k]*A[k][i] for k in range(N)),poly([])):
                raise RuntimeError('Polynomial kernel residual')
    lifted = False
    if certify and not rational:
        lift = lambda f: fmpz_poly([int(c) if int(c)<=prime//2 else int(c)-prime for c in f])
        Z = [[lift(x) for x in r] for r in K]
        ZA = [[fmpz_poly([0]*phi[i-k]+[1]) for i in range(1,n+1)] for k in range(N)]
        lifted = all(not sum((r[k]*ZA[k][i] for k in range(N)), fmpz_poly([])) for r in Z for i in range(n))
    return degs, K, dict(ops=ops, reduce_ops=ops2, lifted=lifted)


def word(name,n):
    L=3*n-1
    if name=='ramp': return [0]*L
    if name=='edge': return [1]+[0]*(L-1)
    if name=='center': return [0]*(2*n-1)+[1]+[0]*(n-1)
    if name=='tm': return [(6*n+1+j).bit_count()%2 for j in range(L)]
    if name.startswith('bits:'): return list(map(int,name[5:]))
    import random
    rng=random.Random(1024+n)
    return [rng.randrange(2) for j in range(L)]
