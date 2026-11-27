"""Exact finite discrepancy, source-plane and Hankel calculations.

Uses Fraction and python-flint. Failures raise even under python -O.
All inputs are native arithmetic or explicitly labeled rational controls.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, lcm

from flint import fmpq_mat
from source_geometry import data, dot, need


def opt(gamma, hs, h, K):
    """S=1 minimal-N vector in V_{h,K} with the complete source retained."""
    w = [F(1, (j + 1) ** 2) for j in range(K + 1)]
    rows = [hs[i : i + K + 1] for i in range(h)]
    basis = []

    def proj(v):
        v = v[:]
        for q, d in basis:
            t = dot(v, q, w) / d
            v = [x - t * y for x, y in zip(v, q)]
        return v

    for r in rows:
        v = proj(r)
        d = dot(v, v, w)
        if d:
            basis.append((v, d))
    g = proj(gamma[: K + 1])
    dd = dot(g, g, w)
    if not dd:
        return (None, None)
    beta = [w[j] * g[j] / dd for j in range(K + 1)]
    return (beta, 1 / dd)


def N(a):
    return sum(((j + 1) ** 2 * x * x for j, x in enumerate(a)), F(0))


def disc(hs, a, i):
    return sum((x * hs[i + j] for j, x in enumerate(a)), F(0))


def lg(x):
    from math import log2

    x = abs(x)
    return float('-inf') if x == 0 else log2(x.numerator) - log2(x.denominator)


def det2(rows):
    a = [sum(((int(x) & 1) << j for j, x in enumerate(row))) for row in rows]
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i] >> j & 1), None)
        if pivot is None:
            return 0
        a[j], a[pivot] = (a[pivot], a[j])
        for i in range(j + 1, len(a)):
            if a[i] >> j & 1:
                a[i] ^= a[j]
    return 1


def matrix(rows):
    return fmpq_mat([[str(q) for q in row] for row in rows])


def hankel(hs, X, n):
    H = matrix([hs[i : i + n] for i in range(n)])
    d = F(str(H.det()))
    parity = det2([[F(X[i + j]).numerator for j in range(n)] for i in range(n)])
    if parity:
        need(d and d.denominator % 2, 'd and d.denominator % 2')
        need(
            (abs(d.numerator) & -abs(d.numerator)).bit_length() - 1 == 4 * n * (n - 1),
            '(abs(d.numerator) & -abs(d.numerator)).bit_length() - 1 == 4 * n * (n - 1)',
        )
    return (d, parity)


def primitive(u, lam, X):
    c = [b / l for b, l in zip(u, lam)]
    den = lcm(*(v.denominator for v in c))
    raw = [int(v * den) for v in c]
    content = gcd(*raw)
    c = [v // content for v in raw]
    S = sum((v * x for v, x in zip(c, X)))
    need(
        S and all((b == v * l / S for b, v, l in zip(u, c, lam))),
        'S and all((b == v * l / S for b, v, l in zip(u, c, lam)))',
    )
    return dict(c=list(map(str, c)), content=str(content), S=str(S))


def residual(v, rows, w):
    base = []
    for row in rows:
        q = list(row)
        for r, dd in base:
            t = dot(q, r, w) / dd
            q = [a - t * b for a, b in zip(q, r)]
        dd = dot(q, q, w)
        if dd:
            base.append((q, dd))
    v = list(v)
    for r, dd in base:
        t = dot(v, r, w) / dd
        v = [a - t * b for a, b in zip(v, r)]
    return v


def small(m, h, a=3, sign=1):
    K = 2 * h + 2
    X, O, lam, gam, hs, dip = data(m, h + K + 2, a, sign)
    u, Ew = opt(gam, hs, h, K)
    un, En = opt(gam, hs, h + 1, K)
    _, Eo = opt(gam, hs, h, K - 2)
    if None in (Ew, En, Eo):
        return dict(m=str(m), h=h, a=a, sign=sign, infeasible=True)
    rows = [hs[i : i + K + 1] for i in range(h)] + [gam[: K + 1]]
    w = [F(1, (j + 1) ** 2) for j in range(K + 1)]
    one = [F(1)] * (K + 1)
    q0 = residual(one, rows, w)
    qn = dot(q0, q0, w)
    q = [v * wi / qn for v, wi in zip(q0, w)] if qn else None
    rd = residual(hs[h : h + K + 1], rows + [one], w)
    gD = dot(rd, rd, w)
    gamma = disc(hs, q, h) if q else F(0)
    gDC = gamma**2 * qn
    du = disc(hs, u, h)
    loss = En - Ew
    need((gD + gDC) * loss == du**2, '(gD + gDC) * loss == du ** 2')
    need(En - Eo == loss - (Eo - Ew), 'En - Eo == loss - (Eo - Ew)')
    if q:
        need(sum(q) == 1 and N(q) == 1 / qn, 'sum(q) == 1 and N(q) == 1 / qn')
        need(
            sum((v * g for v, g in zip(q, gam))) == 0,
            'sum((v * g for v, g in zip(q, gam))) == 0',
        )
        need(
            all(disc(hs, q, i) == 0 for i in range(h)),
            'all((disc(hs, q, i) == 0 for i in range(h)))',
        )
    out = dict(
        m=str(m),
        h=h,
        K=K,
        a=a,
        sign=sign,
        wide_terminal=4 * (h + K),
        terminal=4 * (h + K + 1),
        first_dip=dip,
        live=dip is None or dip > 4 * (h + K + 1),
        Eold=str(Eo),
        Ewide=str(Ew),
        Enew=str(En),
        G=str(Eo - Ew),
        loss=str(loss),
        delta=str(du),
        gD=str(gD),
        gDC=str(gDC),
        sum_old=str(sum(u)),
        sum_new=str(sum(un)),
        source=primitive(u, lam, X),
    )
    r = h + 1
    H, f2 = hankel(hs, X, r)
    Hnext, f2next = hankel(hs, X, r + 1)
    out.update(H=str(H), Hnext=str(Hnext), F2=f2, F2next=f2next)
    if H:
        mat = matrix([hs[i : i + r] for i in range(r)])
        v = mat.solve(matrix([[-hs[i + r]] for i in range(r)]))
        p = [F(str(v[j, 0])) for j in range(r)] + [F(1)]
        dp = disc(hs, p, r)
        need(dp == Hnext / H, 'dp == Hnext / H')
        b = [-p[0]] + [p[j - 1] - p[j] for j in range(1, len(p))] + [p[-1]]
        need(
            all(disc(hs, b, i) == 0 for i in range(h)),
            'all((disc(hs, b, i) == 0 for i in range(h)))',
        )
        need(disc(hs, b, h) == dp, 'disc(hs, b, h) == dp')
        need(
            sum((v * g for v, g in zip(b, gam))) == 0 and sum(b) == 0,
            'sum((v * g for v, g in zip(b, gam))) == 0 and sum(b) == 0',
        )
        if dp:
            price = du**2 * N(b) / dp**2
            need(price >= loss, 'price >= loss')
            floor = (
                F(2) ** (4 * r * (r + 1)) / Hnext.denominator / abs(H)
                if f2next
                else None
            )
            if floor:
                need(abs(dp) >= floor, 'abs(dp) >= floor')
            out.update(
                p=list(map(str, p)),
                discrepancy=str(dp),
                D3=str(price),
                D5price=str(du**2 * N(b) / floor**2) if floor else None,
            )
    return out


def rational_data(m, N, a=3, sign=1):
    x = F(m)
    p = 1
    o = 0
    X = [x]
    O = [0]
    gam = [x]
    parities = []
    for n in range(1, 4 * N + 1):
        need(x.denominator % 2, 'x.denominator % 2')
        e = x.numerator % 2
        parities.append(e)
        x = (a * x + sign) / 2 if e else x / 2
        p *= a if e else 1
        o += e
        if n % 4 == 0:
            X.append(x)
            O.append(o)
            gam.append(x * F(1 << n, p))
    hs = [b - a0 for a0, b in zip(gam, gam[1:])]
    carries = [h * a ** O[j + 1] / 16**j for j, h in enumerate(hs)]
    need(
        all(k.denominator == 1 for k in carries),
        'all((k.denominator == 1 for k in carries))',
    )
    return (X, O, gam, hs, carries, parities)


def rational_controls():
    center = F(2531, 1053)
    eps = F(1 << 252, (1 << 504) + 1)
    mint = (2531 + 979 * (1 << 252)) // 1053
    rows = [rational_data(m, 63) for m in (center, center + eps, mint)]
    need(
        rows[0][3:] == rows[1][3:] == rows[2][3:],
        'rows[0][3:] == rows[1][3:] == rows[2][3:]',
    )
    out = []
    for name, m, a, s in [
        ('center', center, 3, 1),
        ('rational-near', center + eps, 3, 1),
        ('integer-lift', F(mint), 3, 1),
        ('negative-shadow', F(-211, 179), 3, 1),
        ('signed-three', F(17), 3, -1),
        ('native-five', F(7), 5, 1),
    ]:
        X, O, gam, hs, ks, parities = rational_data(m, 20, a, s)
        ds = [hankel(hs, X, n) for n in range(1, 9)]
        _, E = opt(gam, hs, 3, 6)
        out.append(
            dict(
                name=name,
                m=str(m),
                a=a,
                sign=s,
                E=str(E),
                H=[str(q) for q, f in ds],
                F2=[f for q, f in ds],
                carries=list(map(str, ks)),
                parities=parities,
            )
        )
    need(
        out[0]['H'] == out[1]['H'] == out[2]['H'],
        "out[0]['H'] == out[1]['H'] == out[2]['H']",
    )
    need(
        F(out[1]['E']) > 1 and F(out[2]['E']) < 1,
        "F(out[1]['E']) > 1 and F(out[2]['E']) < 1",
    )
    return out
