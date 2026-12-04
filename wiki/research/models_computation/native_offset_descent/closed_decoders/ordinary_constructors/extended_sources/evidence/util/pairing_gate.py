"""Exact rational identities and explicitly scoped fixtures."""

from fractions import Fraction as F
from math import gcd

from .checks import require
from .core import affine, at, co, iv, prods


def run():
    A = (1, 2)
    B = (1, 2, 3)
    P = A * 7 + B
    Q = A * 8 + B
    R = P * 3 + Q
    V = P * 2 + Q
    a, alpha = affine(R)
    b, beta = affine(V)
    cv = beta / (1 - b)
    cr = alpha / (1 - a)
    e = alpha + (a - 1) * cv
    K = 3**70 + 2**111
    lam = (a * b + 1) / (b * (a + 1))
    rho = a * b * lam
    H = (lam, (1 - lam) * cv)
    require(gcd(K, (b - 1).numerator) == 1, 'gcd(K, (b - 1).numerator) == 1')
    require(
        gcd(K, ((b - 1) * e).numerator) == 1, 'gcd(K, ((b - 1) * e).numerator) == 1'
    )

    def conjugate_target(w):
        f = co(co(iv(H), affine(w)), H)
        return f[1] * 2 ** sum(w)

    for j in range(1, 9):
        w = R + V * j + R
        Nt = conjugate_target(w)
        core = Nt.denominator
        require(gcd(core, 6) == 1, 'gcd(core, 6) == 1')
        bj = pow(b.numerator, j, K) * pow(pow(b.denominator, j, K), -1, K) % K
        require(core == K // gcd(K, 1 - bj), 'core == K // gcd(K, 1 - bj)')
        require(core > 1, 'core > 1')
    s = t = 4
    n, E = 70 * s + 53 * t, 111 * s + 84 * t
    aa, bb = a**s, b**t
    x = cv + bb * (1 - aa) * (cr - cv) / (1 - aa * bb)
    D = 2**E - 3**n
    require((n, E) == (492, 780) and D > 0, 'R4V4 fixture type')
    require(gcd(D, 13) == 13 and gcd(D, K) == 1, 'old resonance and new nonresonance')
    require(gcd(x.denominator, 13) == 1, 'source locally integral at thirteen')
    require(gcd(((37 * x + 3) / 26).denominator, 13) == 13, 'old thirteen gate fails')
    require(
        gcd(((9213 * x + 4201) / 9928).denominator, 1241) == 1241, 'old 1241 cut fails'
    )
    W = R * s + V * t
    Z = R[: -len(V)]
    S = R + V + Z
    target = S * (s // 2) + V * t
    y = at(H, x)
    require(
        at(affine(W), x) == x and at(affine(target), y) == y,
        'at(affine(W), x) == x and at(affine(target), y) == y',
    )
    require(
        (len(target), sum(target)) == (n, E), '(len(target), sum(target)) == (n, E)'
    )
    require(x.denominator % y.denominator == 0, 'x.denominator % y.denominator == 0')
    M = max((at(z, x) for z in prods(W, (F(1), F(0)))))
    Mt = max((at(z, y) for z in prods(target, (F(1), F(0)))))
    bell = cv + b * (1 - a * a) * (cr - cv) / (1 - b * a * a)

    def Tf(z):
        return (32 * z - 4) / 3

    require(M == Tf(x), 'M == Tf(x)')
    require(
        Mt == max(Tf(at(H, x)), Tf(rho * x + (1 - rho) * bell)) < M,
        'Mt == max(Tf(at(H, x)), Tf(rho * x + (1 - rho) * bell)) < M',
    )

    def trace(w, z):
        start = z
        for k in w:
            require(
                z.numerator % 2 == 1 and z.denominator % 2 == 1,
                'z.numerator % 2 == 1 and z.denominator % 2 == 1',
            )
            prod = 3 * z + 1
            require(
                (prod.numerator & -prod.numerator).bit_length() - 1 == k,
                '(prod.numerator & -prod.numerator).bit_length() - 1 == k',
            )
            z = prod / 2**k
        require(z == start, 'z == start')

    trace(W, x)
    trace(target, y)
