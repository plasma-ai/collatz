"""Exact first-tail and integral field scaling checks for the reduced HP cofactor."""

from __future__ import annotations

import math

from flint import fmpq

from util.core import vp
from util.field_descent import ONE, ZERO, monomial, mul, power, project, v20
from util.weighted_source import E, field_data


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(h, m, a=3, eta=1):
    A, C = field_data(h, 0, m, a, eta)[0]
    d = (52 * h * m + 26 * h * h + 596 * h + 19) // 20
    beta = 2 * h * (m + 11) - m * (m + 21) // 2 - 10
    scale = fmpq(2) ** d * fmpq(a) ** (-beta)
    AA = A * scale
    CC = C * scale
    require(
        all((v.q == 1 for F in [AA, CC] for v in F)),
        'all((v.q == 1 for F in [AA, CC] for v in F))',
    )
    k = m + h + 1
    expected = 20 * d + 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200
    r = monomial(26, a)
    z0 = monomial(295, a**11)
    z1 = z0 * fmpq(a, 2)
    b = fmpq(a, 2) ** 10
    f0 = sum(
        (mul(power(r, j * (j - 1) // 2), power(z0, j)) for j in range(k + 4)), ZERO
    )
    f1 = sum(
        (mul(power(r, j * (j - 1) // 2), power(z1, j)) for j in range(k + 4)), ZERO
    )
    X = (f0 - b * f1 + b * ONE) * fmpq(eta, a**10)
    R = mul(AA, X) - CC
    require(v20(R) == expected, (h, m, a, v20(R), expected))
    norm = sum((abs(int(v)) for F in [AA, CC] for v in F))
    exponent = h * h + m * (m + 21) // 2 + 10
    require(norm <= (1 << h + 2) * a**exponent, 'norm <= (1 << h + 2) * a ** exponent')
    ct = math.gcd(*(int(v) for F in [AA, CC] for v in F))
    V20 = expected - 20 * vp(ct, 2)
    H = (norm // ct).bit_length()
    if h == 12 and m == 60:
        require(
            (V20, H) == (84391, 4096 if a == 3 else 6000),
            'retained field-coordinate witness',
        )
    return V20, H


def replay():
    for a, eta in [(3, 1), (3, -1), (5, 1)]:
        for h in [1, 2, 4, 8, 12]:
            run(h, 5 * h, a, eta)
    require(
        all((project(mul(monomial(2), monomial(e))) == 0 for e in E)),
        'all((project(mul(monomial(2), monomial(e))) == 0 for e in E))',
    )
    require(
        v20(monomial(2)) == 2 and project(monomial(2)) == 0,
        'v20(monomial(2)) == 2 and project(monomial(2)) == 0',
    )
    for a, eta, d, g, M in [(3, -1, 2, 1, 1), (5, 1, 2, 3, 1)]:
        require(
            2 ** (d + g) * M == a**d * M + eta * (2**g - 1),
            '2 ** (d + g) * M == a ** d * M + eta * (2 ** g - 1)',
        )
        x = (2**d * M - eta) // (a - 2)
        xx = x
        for _ in range(d):
            require(xx % 2, 'xx % 2')
            xx = (a * xx + eta) // 2
        for _ in range(g):
            require(not xx % 2, 'not xx % 2')
            xx //= 2
        require(xx == x, 'xx == x')
