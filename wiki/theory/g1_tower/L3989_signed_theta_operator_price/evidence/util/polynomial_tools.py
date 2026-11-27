"""Finite polynomial-relation tests among the TM-twisted theta
F(z)=sum eps_n R^binom(n+1,2) z^n, its q-shifts F(R^i z), and the clean
theta T(z)=sum R^binom(n+1,2) z^n, with coefficients in F_p[z] of degree<=K.
Exact linear algebra modulo p; R is either the fixed residue retained in
the parameters or the reduction of an actual rational nome. Full column
rank excludes relations in that finite box at that residue; it is not a
generic-nome or all-degree conclusion."""
from proof_checks import require, checker
import itertools, json, random, sys
P = (1 << 61) - 1

def tm(n):
    return bin(n).count('1') & 1

def series(R, L, twist, shift):
    out = []
    for n in range(L):
        c = pow(R, n * (n + 1) // 2 + shift * n, P)
        if twist:
            c = c * tm(n) % P
        out.append(c)
    return out

def mul(a, b, L):
    out = [0] * L
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j in range(L - i):
            bj = b[j]
            if bj:
                out[i + j] = (out[i + j] + ai * bj) % P
    return out

def nullity(rows, ncols):
    m = [r[:] for r in rows]
    rank = 0
    col = 0
    nr = len(m)
    for col in range(ncols):
        piv = None
        for r in range(rank, nr):
            if m[r][col]:
                piv = r
                break
        if piv is None:
            continue
        m[rank], m[piv] = (m[piv], m[rank])
        inv = pow(m[rank][col], P - 2, P)
        pr = [x * inv % P for x in m[rank]]
        m[rank] = pr
        for r in range(nr):
            if r != rank and m[r][col]:
                f = m[r][col]
                rr = m[r]
                m[r] = [(x - f * y) % P for x, y in zip(rr, pr)]
        rank += 1
        if rank == nr:
            break
    return ncols - rank

def test(R, S, D, K, extra=40, include_T=True):
    nvars = S + (1 if include_T else 0)
    monos = [m for d in range(D + 1) for m in itertools.combinations_with_replacement(range(nvars), d)]
    U = len(monos) * (K + 1)
    L = U + extra
    base = [series(R, L, True, i) for i in range(S)]
    if include_T:
        base.append(series(R, L, False, 0))
    cache = {(): [1] + [0] * (L - 1)}
    vals = []
    for m in monos:
        if m not in cache:
            prev = cache[m[:-1]]
            cache[m] = mul(prev, base[m[-1]], L)
        vals.append(cache[m])
    cols = []
    for v in vals:
        for k in range(K + 1):
            cols.append([0] * k + v[:L - k])
    rows = [[cols[c][n] for c in range(U)] for n in range(L)]
    return dict(S=S, D=D, K=K, unknowns=U, length=L, nullity=nullity(rows, U))

def control(R, K=2):
    L = 60
    T0 = series(R, L, False, 0)
    T1 = series(R, L, False, 1)
    one = [1] + [0] * (L - 1)
    vals = [one, T0, T1]
    cols = []
    for v in vals:
        for k in range(K + 1):
            cols.append([0] * k + v[:L - k])
    U = len(cols)
    rows = [[cols[c][n] for c in range(U)] for n in range(L)]
    return nullity(rows, U)
