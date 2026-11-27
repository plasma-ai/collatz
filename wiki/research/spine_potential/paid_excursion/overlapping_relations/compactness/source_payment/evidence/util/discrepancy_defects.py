"""Complete source contractions at the two native recurrence defects."""

from __future__ import annotations

from fractions import Fraction as F

from discrepancy_core import N, disc, hankel, matrix
from dual_kernel import fast
from source_geometry import data, need


def defect(s, h):
    m = (2**s - 211) // 179
    K = h + 2
    old = fast(m, h, K - 1, True)
    wide = fast(m, h, K, False)
    new = fast(m, h + 1, K, True)
    pp = fast(m, h + 1, K - 1, False)
    X, O, lam, gam, hs, dip = data(m, h + K + 2)
    B = [
        [F(int(x)) * lam[j] for x in row] for j, row in enumerate(wide['kernel_basis'])
    ]
    r = len(B[0])
    S = [sum(B[j][k] * gam[j] for j in range(K + 1)) for k in range(r)]
    t = [sum(B[j][k] * hs[h + j] for j in range(K + 1)) for k in range(r)]
    ell = [sum(B[j][k] for j in range(K + 1)) for k in range(r)]
    C = matrix(
        [
            [
                sum((j + 1) ** 2 * B[j][k] * B[j][l] for j in range(K + 1))
                for l in range(r)
            ]
            for k in range(r)
        ]
    )
    inv = C.inv()

    def ip(a, b):
        return sum(a[k] * F(str(inv[k, l])) * b[l] for k in range(r) for l in range(r))

    d = ip(S, S)
    need(d == F(wide['reserve']), "d == F(wide['reserve'])")
    tauinv = ip(ell, ell) - ip(ell, S) ** 2 / d
    gtotal = ip(t, t) - ip(t, S) ** 2 / d
    cross = ip(t, ell) - ip(t, S) * ip(ell, S) / d
    gDC = cross**2 / tauinv if tauinv else F(0)
    gD = gtotal - gDC
    delta = ip(t, S) / d
    loss = F(new['energy']) - F(wide['energy'])
    gain = F(old['energy']) - F(wide['energy'])
    need(
        delta**2 == loss * gtotal and gD >= 0 and (gDC >= 0),
        'delta ** 2 == loss * gtotal and gD >= 0 and (gDC >= 0)',
    )
    u = [
        F(int(c)) * lam[j] / F(wide['actual_source'])
        for j, c in enumerate(wide['integer_vector'])
    ]
    p = [
        F(int(c)) * lam[j] / F(pp['actual_source'])
        for j, c in enumerate(pp['integer_vector'])
    ]
    dp = disc(hs, p, h + 1)
    b = [-p[0]] + [p[j - 1] - p[j] for j in range(1, len(p))] + [p[-1]]
    need(
        sum(b) == 0 and sum((bj * gj for bj, gj in zip(b, gam))) == 0,
        'sum(b) == 0 and sum((bj * gj for bj, gj in zip(b, gam))) == 0',
    )
    need(
        all(disc(hs, b, i) == 0 for i in range(h)) and disc(hs, b, h) == dp,
        'all((disc(hs, b, i) == 0 for i in range(h))) and disc(hs, b, h) == dp',
    )
    price = delta**2 * N(b) / dp**2 if dp else None
    need(price is None or price >= loss, 'price is None or price >= loss')
    need(
        price == delta**2 / gD > gain > loss > 0,
        'price == delta ** 2 / gD > gain > loss > 0',
    )
    need(delta**2 / gDC < gain, 'delta ** 2 / gDC < gain')
    H, f2 = hankel(hs, X, h + 1)
    Hn, f2n = hankel(hs, X, h + 2)
    if H and p[-1]:
        need(dp / p[-1] == Hn / H, 'dp / p[-1] == Hn / H')
    early = [hankel(hs, X, j) for j in range(1, 9)]
    out = dict(
        s=s,
        h=h,
        old=old,
        wide=wide,
        new=new,
        narrow=pp,
        delta=str(delta),
        gD=str(gD),
        gDC=str(gDC),
        G=str(gain),
        loss=str(loss),
        D3=str(price),
        D3_pays_width=bool(price is not None and price <= gain),
        H=str(H),
        Hnext=str(Hn),
        F2=f2,
        F2next=f2n,
        early_H=[str(q) for q, f in early],
        early_F2=[f for q, f in early],
    )
    return out
