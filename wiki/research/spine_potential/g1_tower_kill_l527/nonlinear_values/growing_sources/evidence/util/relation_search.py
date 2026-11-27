"""Exact search for polynomial relations among actual branch states.

Series live in Z[X][[Y]]: a dict {(xdeg, ydeg): int}.  A relation is a
nonzero polynomial P(u_1..u_r) of total degree <= D whose coefficients are
polynomials in X, Y of degree <= (dx, dy), with P(s_1..s_r) = 0 through
Y-degree NY.  Coefficients of Y^m for m <= NY are exact, since every series
is truncated at Y-degree NY and Y-degrees only add.  X is never truncated.

The rank is computed modulo a large prime with FLINT.  A trivial kernel mod p
implies a trivial kernel over Q (a primitive integer kernel vector reduces to a
nonzero vector mod p).  A nontrivial modular kernel alone does not imply a rational relation.
"""

import itertools

import flint

P1 = 2147483629  # prime < 2^31
P2 = 2147483587  # prime < 2^31


def tau(n):
    return bin(n).count('1') & 1


def series_theta(NY, a=0, signed=False, xscale=1, yscale=1, xshift_per_n=0):
    """sum_n eps(n) X^(xscale*n^2 + a*n) Y^(yscale*n), truncated at Y-degree NY."""
    s = {}
    n = 0
    while yscale * n <= NY:
        c = (-1) ** tau(n) if signed else 1
        key = (xscale * n * n + a * n, yscale * n)
        s[key] = s.get(key, 0) + c
        n += 1
    return s


def mul(A, B, NY):
    C = {}
    for (xa, ya), ca in A.items():
        for (xb, yb), cb in B.items():
            y = ya + yb
            if y > NY:
                continue
            k = (xa + xb, y)
            C[k] = C.get(k, 0) + ca * cb
    return {k: v for k, v in C.items() if v}


def monomials(r, D):
    out = []
    for d in range(D + 1):
        for e in itertools.product(range(d + 1), repeat=r):
            if sum(e) == d:
                out.append(e)
    return out


def powers_table(series, D, NY):
    one = {(0, 0): 1}
    table = []
    for s in series:
        pw = [one]
        for _ in range(D):
            pw.append(mul(pw[-1], s, NY))
        table.append(pw)
    return table


def search(series, D, dx, dy, NY, prime=P1, want_kernel=False):
    r = len(series)
    mons = monomials(r, D)
    pw = powers_table(series, D, NY)
    prods = []
    for e in mons:
        cur = {(0, 0): 1}
        for i, ei in enumerate(e):
            if ei:
                cur = mul(cur, pw[i][ei], NY)
        prods.append(cur)
    cols = []
    for mi in range(len(mons)):
        for i in range(dx + 1):
            for j in range(dy + 1):
                cols.append((mi, i, j))
    rowidx = {}
    entries = {}
    for c, (mi, i, j) in enumerate(cols):
        for (xd, yd), v in prods[mi].items():
            y = yd + j
            if y > NY:
                continue
            key = (xd + i, y)
            ri = rowidx.setdefault(key, len(rowidx))
            entries[(ri, c)] = entries.get((ri, c), 0) + v
    nr, nc = len(rowidx), len(cols)
    # Row subsampling: kernel(M) is contained in kernel(M_sub), so a full
    # column rank of a row subset already proves a trivial kernel.  If the
    # subset is rank deficient, all rows are used.
    import random

    rows_by = {}
    for (ri, c), v in entries.items():
        rows_by.setdefault(ri, {})[c] = v
    allrows = sorted(rows_by)
    rng = random.Random(12345)

    def build(sel):
        flat = [0] * (len(sel) * nc)
        for t, ri in enumerate(sel):
            for c, v in rows_by[ri].items():
                flat[t * nc + c] = v % prime
        return flint.nmod_mat(len(sel), nc, flat, prime)

    sel = allrows if len(allrows) <= 3 * nc else sorted(rng.sample(allrows, 3 * nc))
    M = build(sel)
    rk = M.rank()
    if rk < nc and len(sel) < len(allrows):
        sel = allrows
        M = build(sel)
        rk = M.rank()
    nr = len(allrows)
    out = {'unknowns': nc, 'equations': nr, 'rank': rk, 'kernel': nc - rk}
    if want_kernel and nc - rk > 0:
        K = M.nullspace()[0]
        # K is nc x nc with first (nc-rk) columns spanning the kernel
        vecs = []
        for t in range(nc - rk):
            v = [int(K[i, t]) for i in range(nc)]
            vecs.append(
                {
                    f'm{mons[cols[i][0]]}X{cols[i][1]}Y{cols[i][2]}': v[i]
                    for i in range(nc)
                    if v[i]
                }
            )
        out['kernel_vectors'] = vecs[:3]
    return out
