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
    qs = (2, 2, 8)
    ps = (12, 5, 19)
    s = ()
    t = ()
    S = Q + P + A
    for u, v in zip(qs, ps):
        s += Q * u + P * v
        t += S * (u // 2) + P * v
    require(
        (len(s), sum(s)) == (840, 1332) == (len(t), sum(t)),
        '(len(s), sum(s)) == (840, 1332) == (len(t), sum(t))',
    )
    D = 2**1332 - 3**840
    N = affine(s)[1] * 2**1332
    x = N / D
    p, q = (3**19, 2**30)
    J = p + q
    ap, bp = affine(P)
    c = bp / (1 - ap)
    C = (32 * c - 4) / 3
    lam = 1 + (1 - ap) / ap * F(q, J)
    mu = ap * lam
    H = (lam, (1 - lam) * c)
    y = at(H, x)
    require(
        co(H, affine(t)) == co(affine(s), H), 'co(H, affine(t)) == co(affine(s), H)'
    )
    require(
        at(affine(s), x) == x and at(affine(t), y) == y,
        'at(affine(s), x) == x and at(affine(t), y) == y',
    )
    require(
        gcd(D, 13 * 17 * 73) == 13 * 17 * 73 and gcd(D, J) == 1,
        'gcd(D, 13 * 17 * 73) == 13 * 17 * 73 and gcd(D, J) == 1',
    )
    require(
        gcd(x.denominator, 13 * 17 * 73) == 1, 'gcd(x.denominator, 13 * 17 * 73) == 1'
    )
    require(
        gcd(((37 * x + 3) / 26).denominator, 13) == 13,
        'gcd(((37 * x + 3) / 26).denominator, 13) == 13',
    )
    require(
        gcd(((9213 * x + 4201) / 9928).denominator, 1241) == 1241,
        'gcd(((9213 * x + 4201) / 9928).denominator, 1241) == 1241',
    )
    require(x.denominator % y.denominator == 0, 'x.denominator % y.denominator == 0')
    M = max((at(z, x) for z in prods(s, (F(1), F(0)))))
    Mt = max((at(z, y) for z in prods(t, (F(1), F(0)))))
    require(
        Mt == C + mu * (M - C) and 0 < Mt < M, 'Mt == C + mu * (M - C) and 0 < Mt < M'
    )
    for word, z in ((s, x), (t, y)):
        for a in word:
            require(
                z > 0 and z.numerator % 2 and z.denominator % 2,
                'z > 0 and z.numerator % 2 and z.denominator % 2',
            )
            prod = 3 * z + 1
            require(
                (prod.numerator & -prod.numerator).bit_length() - 1 == a,
                '(prod.numerator & -prod.numerator).bit_length() - 1 == a',
            )
            z = prod / 2**a
        require(z == (x if word == s else y), 'z == (x if word == s else y)')

    def f5(word):
        a, b = (F(1), F(0))
        for e in word:
            a, b = (5 * a / 2**e, (5 * b + 1) / 2**e)
        return (a, b)

    require(co(H, f5(S)) != co(f5(Q * 2), H), 'co(H, f5(S)) != co(f5(Q * 2), H)')
