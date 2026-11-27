"""Margin V_n - H_n of the primitive stride determinant P_n(X) at q=3/2,
Z_n(X)=det(w_{a+i+h j}(X)), w_j=q^{p_j}X - sum_{l<=j} 2^l q^{p_j-p_l},
rho=sum_l 2^l q^{-p_l} in Z_2 (so w_j(rho) is the tail).  V_n=v2(P_n(rho)),
H_n=bit_length(||P_n||_1)."""

from __future__ import annotations

from flint import fmpz_poly

from .checks import require


def tau(k):
    return bin(k).count('1') & 1


def phi3(j):
    b, s = divmod(j, 3)
    return 3 * b * (b + 1) // 2 + s * (b + 1)


def tape_p(kind, d0, J):
    if kind == 'phi3':
        return [d0 * j + phi3(j) for j in range(J + 1)]
    p = [0]
    for i in range(J):
        if kind == 'thue':
            D = d0 + i + tau(i)
        elif kind.startswith('per'):
            D = d0 + i + tau(i % int(kind[3:]))
        elif kind.startswith('rand'):
            D = d0 + i + (1103515245 * (i + int(kind[4:]) * 7919) + 12345 >> 16 & 1)
        elif kind in ('signthue', 'oddsign'):
            D = d0 + i
        elif kind == 'plain':
            D = d0 + i
        elif kind == 'half':
            D = d0 + i + (i & 1)
        elif kind == 'thuec':
            D = d0 + i + (1 - tau(i))
        p.append(p[-1] + D)
    return p


def sg(kind, l):
    if kind == 'signthue':
        return -1 if tau(l) else 1
    if kind == 'oddsign':
        return (-1 if tau(l // 2) else 1) if l & 1 else 1
    return 1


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
                require('determinant: r == 0', r == 0)
                M[i][j] = q
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def run(kind, d0, n, h, a, sm=1, so=0):
    J = sm * (a + n - 1 + h * (n - 1)) + so
    p = tape_p(kind, d0, J + 2)
    rows = []
    for i in range(n):
        idx = [sm * (a + i + h * j) + so for j in range(n)]
        pm = max((p[t] for t in idx))
        row = []
        for t in idx:
            c0 = -sum(
                (
                    sg(kind, l) * 2 ** (l + p[l]) * 3 ** (p[t] - p[l])
                    for l in range(t + 1)
                )
            )
            row.append(fmpz_poly([c0, 3 ** p[t]]) * 2 ** (pm - p[t]))
        rows.append(row)
    D = det_bareiss(rows)
    if D == 0:
        return dict(kind=kind, n=n, h=h, zero=True)
    c = D.content()
    P = fmpz_poly([x // c for x in D.coeffs()])
    H = int(sum((abs(int(x)) for x in P.coeffs()))).bit_length()
    K = 4 * H + 64
    while True:
        mod = 1 << K
        inv3 = pow(3, -1, mod)
        rho = 0
        l = 0
        while l + p[l] < K if l < len(p) else False:
            rho = (
                rho + sg(kind, l) * pow(2, l + p[l], mod) * pow(inv3, p[l], mod)
            ) % mod
            l += 1
            if l >= len(p):
                p = tape_p(kind, d0, 2 * len(p))
        val = 0
        for x in reversed(P.coeffs()):
            val = (val * rho + int(x)) % mod
        if val != 0:
            V = (val & -val).bit_length() - 1
            break
        K *= 2
        if K > 10**7:
            return dict(kind=kind, n=n, h=h, unresolved=True)
    return dict(
        kind=kind,
        d0=d0,
        n=n,
        h=h,
        a=a,
        V=V,
        H=H,
        deg=P.degree(),
        margin=V - H,
        sm=sm,
        so=so,
        per_n3=(V - H) / n**3,
        logcontent=int(abs(int(c))).bit_length(),
    )
