"""Exact tests of dual source direction and carry-aware residue kernels.

LLL only discovers a basis. All reported certificates are integer/rational
pairings, ranks, and explicit norm inequalities checked after discovery.
"""
from __future__ import annotations

from fractions import Fraction as F
from math import gcd, log2

from flint import ctx, fmpz_mat

ctx.threads = 1


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def lb(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)


def path(p, q, c, y0, count, full=False):
    y, e = [y0], []
    for _ in range(count):
        digits = range(q) if full else (0, 1)
        for ee in digits:
            if (p * y[-1] + c * ee) % q == 0:
                e.append(ee)
                y.append((p * y[-1] + c * ee) // q)
                break
        else:
            break
    return y, e


def matrix_kernel(T):
    H, U = T.transpose().hnf(transform=True)
    need(
        U * T.transpose() == H and abs(int(U.det())) == 1, 'unimodular saturated kernel'
    )
    k = T.ncols() - T.rank()
    rows = [
        [int(U[j, i]) for i in range(T.ncols())]
        for j in range(H.nrows())
        if all(H[j, t] == 0 for t in range(H.ncols()))
    ]
    need(len(rows) == k, 'saturated integer kernel rank')
    need(all(not any(T * fmpz_mat(len(a), 1, a)) for a in rows), 'kernel equations')
    return rows


def reduced(K, p, q):
    b = len(K[0])
    weights = [p ** (b - 1 - i) * q**i for i in range(b)]
    B = fmpz_mat([[x * w for x, w in zip(a, weights)] for a in K])
    R, U = B.lll(transform=True)
    need(abs(U.det()) == 1 and U * B == R, 'unimodular basis reduction')
    need(
        all(int(R[j, i]) % weights[i] == 0 for j in range(R.nrows()) for i in range(b)),
        'exact unscaling',
    )
    return [[int(R[j, i]) // weights[i] for i in range(b)] for j in range(R.nrows())]


def dual_test(p, q, c, y0, N, name):
    b, L = N + 1, 3 * N // 4
    y, e = path(p, q, c, y0, b + L + 4)
    need(len(e) >= b + L, 'complete source prefix')
    T = fmpz_mat([[e[b + t - i] for i in range(b)] for t in range(L)])
    K = reduced(matrix_kernel(T), p, q)
    height = lambda a: sum(abs(x) * F(q, p) ** i for i, x in enumerate(a))
    z = [sum(a[i] * y[b - i] for i in range(b)) for a in K]
    need(all(s % q**L == 0 for s in z), 'full conductor')
    f = [s // q**L for s in z]
    d = gcd(*f)
    H = list(map(height, K))
    nonres = [i for i, s in enumerate(f) if s]
    norm_upper = max(F(y[b - i], q**L) / F(q, p) ** i for i in range(b))
    norm_lower = max(F(abs(s)) / h for s, h in zip(f, H))
    zero = [a for a, s in zip(K, f) if not s]
    out = dict(
        name=name,
        p=p,
        q=q,
        c=c,
        y0=str(y0),
        N=N,
        L=L,
        rank=T.rank(),
        dimK=len(K),
        f_values=list(map(str, f)),
        image_gcd=str(d),
        nonzero_basis_rows=len(nonres),
        source_norm_lower=str(norm_lower),
        source_norm_upper=str(norm_upper),
        source_norm_lower_log2=lb(norm_lower) if norm_lower else None,
        source_norm_upper_log2=lb(norm_upper),
        last_basis_log2=lb(max(H)),
        source_row=list(map(str, y)),
        word=e,
        basis=[list(map(str, a)) for a in K],
        heights=list(map(str, H)),
    )
    if d and len(zero) == len(K) - 1:
        h0 = max(map(height, zero), default=F(0))
        cert = norm_upper * h0 < d
        out.update(
            primitive_direction_shortest_certified=cert,
            corank_height=str(h0),
            primitive_norm_upper=str(norm_upper / d),
        )
        # Any dual vector of norm <1/h0 annihilates these k-1 rows.
        # Since f/d is primitive, every integral dual vector on that ray
        # is an integer multiple of f/d. This certifies shortest direction.
    else:
        out['primitive_direction_shortest_certified'] = False
    # A coordinate functional is always integral on the kernel. Certify
    # explicitly when it is shorter than the actual source functional.
    witnesses = []
    if d:
        for i in range(b):
            vals = [a[i] for a in K]
            upper = F(p, q) ** i
            if any(vals) and upper < norm_lower / d:
                witnesses.append(
                    dict(
                        coordinate=i,
                        norm_upper=str(upper),
                        values=vals,
                        independent=fmpz_mat([vals, f]).rank() == 2,
                    )
                )
    out['shorter_than_primitive_source'] = witnesses[:2]
    return out


def residues_test(p, q, c, y0, N, name, full=False):
    b, L = N + 1, 3 * N // 4
    y, e = path(p, q, c, y0, b + L + 5, full)
    need(len(e) >= b + L + 4, 'residue test length')
    rows = [[e[b + t - i] for i in range(b)] for t in range(L)]
    T = fmpz_mat(rows)
    out = dict(name=name, p=p, q=q, c=c, N=N, rank=T.rank(), levels=[])
    for h in (1, 2, 3, 4):
        mod = q**h
        coeff = [(-c * q**t * pow(p, -t - 1, mod)) % mod for t in range(h)]
        # Residues use only the already charged digit windows.
        residues = [[y[b + t - i] % mod for i in range(b)] for t in range(L - h + 1)]
        for t, row in enumerate(residues):
            need(
                all(
                    row[i] == sum(coeff[j] * rows[t + j][i] for j in range(h)) % mod
                    for i in range(b)
                ),
                'residue exactly determined by future h digits',
            )
        joined = fmpz_mat(rows + residues)
        out['levels'].append(
            dict(h=h, rank=joined.rank(), added_rank=joined.rank() - T.rank())
        )
    if c == p - q:
        need(
            all(y[j] % q == (q - 1) * e[j] for j in range(len(e))),
            'first residues redundant',
        )
    return out
