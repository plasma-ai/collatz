"""Cyclotomic content of stride determinants Z_{n,a}=det(w_{a+i+h j}) for
Thue-twisted vs periodic depth tapes. w_j=q^{p_j}X - sum_{l<=j} 2^l q^{p_j-p_l}.
Content: gcd in Z[q] of the values at X=0..n (integer constants ignored)."""

from __future__ import annotations

from flint import fmpz_poly

from .checks import require


def tau(k):
    return bin(k).count('1') & 1


def tape_p(kind, d0, J):
    p = [0]
    for i in range(J):
        if kind == 'thue':
            D = d0 + i + tau(i)
        elif kind.startswith('per'):
            D = d0 + i + tau(i % int(kind[3:]))
        elif kind.startswith('rand'):
            D = d0 + i + (1103515245 * (i + int(kind[4:]) * 7919) + 12345 >> 16 & 1)
        elif kind == 'plain':
            D = d0 + i
        elif kind == 'half':
            D = d0 + i + (i & 1)
        elif kind == 'defect':
            D = d0 + i + (1 if i == 5 else 0)
        p.append(p[-1] + D)
    return p


def det_bareiss(M):
    n = len(M)
    M = [row[:] for row in M]
    prev = fmpz_poly([1])
    sign = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    M[k], M[r] = (M[r], M[k])
                    sign = -sign
                    break
            else:
                return fmpz_poly([0])
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = M[i][j] * M[k][k] - M[i][k] * M[k][j]
                q, r = divmod(num, prev)
                require('polynomial_content: r == 0', r == 0)
                M[i][j] = q
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def qpow(e):
    return fmpz_poly([0] * e + [1])


def cyclo(m):
    return fmpz_poly.cyclotomic(m)


def run(kind, d0, n, h, a):
    J = a + n - 1 + h * (n - 1) + 2
    p = tape_p(kind, d0, J)

    def w(j, X):
        s = qpow(p[j]) * X
        for l in range(j + 1):
            s -= 2**l * qpow(p[j] - p[l])
        return s

    g = None
    for X in range(n + 1):
        M = [[w(a + i + h * j, X) for j in range(n)] for i in range(n)]
        D = det_bareiss(M)
        g = D if g is None else g.gcd(D)
    if g == 0:
        return dict(kind=kind, n=n, h=h, a=a, zero=True)
    c = g.content()
    g = fmpz_poly([x // c for x in g.coeffs()])
    degtot = g.degree()
    v0 = 0
    while g.coeffs() and g.coeffs()[0] == 0:
        g = fmpz_poly(g.coeffs()[1:])
        v0 += 1
    mult = {}
    cdeg = 0
    for m in range(1, 4 * (J + 5)):
        P = cyclo(m)
        e = 0
        while True:
            qq, r = divmod(g, P)
            if r != 0:
                break
            g = qq
            e += 1
        if e:
            mult[m] = e
            cdeg += e * P.degree()
    return dict(
        kind=kind,
        d0=d0,
        n=n,
        h=h,
        a=a,
        deg=degtot,
        qval=v0,
        cyclodeg=cdeg,
        rest=g.degree(),
        mult=mult,
    )
