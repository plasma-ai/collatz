"""Direct check of a common-cut mesh pair on one ordinary source."""

from __future__ import annotations
from fractions import Fraction as F
from math import gcd
from renewal_support import ca as cc


def run():
    n = 59718906902231428199135911
    hs = cc.orbit(n, 3, 102)
    t, X, s, C = hs[102]
    data = []
    for a, b in [(94489280512, -171148332235), (1, -43)]:
        Z = a * X + b
        K = cc.nonS(Z, 3)
        r = dict(a=a, b=b, P=max(a, abs(b)), K=K, S=Z // K, m=max(a, abs(b)) * K)
        data.append(cc.original(n, 3, t, s, C, r))
    cc.need(
        (data[0]['A'], data[0]['B']) != (data[1]['A'], data[1]['B']),
        'different unchanged-source original rays',
    )
    R = data[0]['N'] * data[1]['N']
    M = data[0]['m'] * data[1]['m']
    cc.need(
        R.numerator // R.denominator == 10324665319078, 'reported exact integer part'
    )
    cc.need(R * R < X and M <= n * n * R, 'paid mesh and fixed source factor')
    _, Xt, st, Ct = hs[71]
    h, o = 31, s - st
    wordC = (C - 3**o * Ct) // 2**71
    a, b = data[0]['a'], data[0]['b']
    aa, bb = 3**o * a, wordC * a + 2**h * b
    g = gcd(aa, bb)
    original_cut = (aa // g, bb // g)
    cc.need(max(abs(k) for k in original_cut) <= 80, 'old useful radius80 row at71')
    return dict(
        n=n,
        t=71,
        u=102,
        X=X,
        word=(h, o, wordC),
        old_at71=original_cut,
        rows=data,
        R=R,
        M=M,
        R_squared_below_X=True,
    )
