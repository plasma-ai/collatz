"""Exact rational identities and explicitly scoped fixtures."""

from fractions import Fraction as F
from math import gcd

from .checks import require
from .core import affine, at, co, prods


def run():
    A = (1, 2)
    B = (1, 2, 3)
    P = A * 7 + B
    Q = A * 8 + B
    ap, bp = affine(P)
    aq, bq = affine(Q)
    p, q = (3**19, 2**30)
    DP = 2**27 - 3**17
    NP = int(bp * 2**27)
    c = F(NP, DP)
    C = (32 * c - 4) / 3
    require(0 < ap < 1 < aq and ap * aq > 1, '0 < ap < 1 < aq and ap * aq > 1')
    require(
        len(P) == 17 and sum(P) == 27 and (len(Q) == 19) and (sum(Q) == 30),
        'len(P) == 17 and sum(P) == 27 and (len(Q) == 19) and (sum(Q) == 30)',
    )
    require(Q == A + P, 'Q == A + P')
    for w in (P, Q):
        f = affine(w)
        bound = (F(32, 3) * f[0], (32 * f[1] - 4) / 3)
        terms = prods(w, (F(1), F(0)))
        require(
            max((a for a, b in terms)) <= bound[0],
            'max((a for a, b in terms)) <= bound[0]',
        )
        require(
            all((at(bound, c) >= at(z, c) for z in terms)),
            'all((at(bound, c) >= at(z, c) for z in terms))',
        )
        require(bound in terms, 'bound in terms')

    def K(h):
        return (p**h - q**h) // (p - q)

    for h in range(2, 9):
        for i in range(1, h):
            tau = F(q**i * K(h - i), K(h))
            lam = 1 + (1 - ap) * tau / ap
            mu = ap * lam
            H = (lam, (1 - lam) * c)
            S = Q * i + P + Q * (h - i - 1) + A
            require(
                (len(S), sum(S)) == (19 * h, 30 * h),
                '(len(S), sum(S)) == (19 * h, 30 * h)',
            )
            require(
                co(H, affine(S)) == co(affine(Q * h), H),
                'co(H, affine(S)) == co(affine(Q * h), H)',
            )
            require(
                co(H, affine(P)) == co(affine(P), H),
                'co(H, affine(P)) == co(affine(P), H)',
            )
            require(
                ap < mu < 1 and 1 < lam < 1 / ap, 'ap < mu < 1 and 1 < lam < 1 / ap'
            )
            J = K(h) // K(gcd(h, i))
            for z in H:
                require(
                    3**17 * J % z.denominator == 0, '3 ** 17 * J % z.denominator == 0'
                )
            f = affine(Q * h)
            bound = (F(32, 3) * mu * f[0], C + F(32, 3) * mu * (f[1] - c))
            for z in prods(S, H):
                require(
                    bound[0] >= z[0] and at(bound, c) >= at(z, c),
                    'bound[0] >= z[0] and at(bound, c) >= at(z, c)',
                )
    for h in (2, 3, 4, 6, 12):
        w = Q * 12 + P * 36
        n = len(w)
        E = sum(w)
        D = 2**E - 3**n
        for i in range(1, h):
            J = K(h) // K(gcd(h, i))
    N = int(affine(w)[1] * 2**E)
    x = F(N, D)
    base_pts = []
    z = x
    for block in [Q] * 12 + [P] * 36:
        base_pts.append(z)
        z = at(affine(block), z)
    require(z == x and min(base_pts) > c, 'z == x and min(base_pts) > c')
    h = i = 1
    h = 2
    S = Q + P + A
    target = S * 6 + P * 36
    K2 = K(2)
    tau = F(q, K2)
    lam = 1 + (1 - ap) * tau / ap
    mu = ap * lam
    H = (lam, (1 - lam) * c)
    y = at(H, x)
    require(at(affine(target), y) == y, 'at(affine(target), y) == y')
    source_ps = prods(w, (F(1), F(0)))
    target_ps = prods(target, H)
    M = max((at(t, x) for t in source_ps))
    Mt = max((at(t, x) for t in target_ps))
    require(Mt == C + mu * (M - C) and Mt < M, 'Mt == C + mu * (M - C) and Mt < M')
