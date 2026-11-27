"""Actual signed-three, native-five and rational-domain endpoint controls."""

from fractions import Fraction as F
import math


def need(v, s):
    if not v:
        raise RuntimeError(s)


def one(m, a, s, B, N):
    x = F(m)
    W0 = (a - 2) * x + s
    p, c = 1, 0
    L, U = F(0), F(B)
    best = F(0)
    rows = []
    pole = -W0 / s
    for n in range(N + 1):
        W = (a - 2) * x + s
        lam = F(p, 1 << n)
        beta = lam * (U - L)
        need(p * W0 + s * c == (1 << n) * W, 'native source identity')
        inside = L < pole < U
        if s == 1 and W0 > 0:
            H = 1 / (W0 + L) - 1 / (W0 + U)
            mass = (1 << n) * H
            need(mass == p * beta / (W * (W + beta)), 'native a endpoint formula')
            best = max(best, mass)
        else:
            mass = None
        rows.append(
            dict(
                n=n,
                x=str(x),
                L=str(L),
                U=str(U),
                p=str(p),
                c=str(c),
                beta=str(beta),
                pole_inside=inside,
                mass=str(mass),
            )
        )
        if n == N:
            break
        need(x.denominator % 2 == 1, 'ordinary or fixed odd-denominator domain')
        e = x.numerator % 2
        pp = p * a if e else p
        cc = c * a if e else c + (1 << n)
        LL = max(L, F(cc, pp))
        UU = min(U, F(cc, pp) + F(B) * F(1 << (n + 1), pp))
        if LL >= UU:
            break
        x = (a * x + s) / 2 if e else x / 2
        p, c, L, U = pp, cc, LL, UU
    out = dict(
        m=str(m),
        a=a,
        sign=s,
        B=str(B),
        admitted=rows[-1]['n'],
        pole=str(pole),
        pole_always_inside=all(r['pole_inside'] for r in rows),
        max_mass=str(best),
        log2_max_mass=(math.log2(best.numerator) - math.log2(best.denominator))
        if best
        else None,
        records=rows,
    )
    return out
