"""Uniform adjacent mixed-factor Bezout identities, with full denominators."""

from __future__ import annotations

from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    fmpq,
    monomial,
    mul,
    power,
    require,
)


def geom(q, n):
    if n >= 0:
        return sum((power(q, j) for j in range(n)), ZERO)
    return -sum((power(q, j) for j in range(n, 0)), ZERO)


def replay():
    total = 0
    for a in [3, 5]:
        q = monomial(26, a)
        beta = fmpq(a, 2)
        count = 0
        for n in list(range(-20, 21)) + [50, 100]:
            F = lambda k: ONE - power(q, k) * beta
            An = geom(q, n)
            Bn = geom(power(q, 2), n)
            c0 = ONE + mul(q, An - ONE) * beta
            c1 = -(An - ONE) * beta
            d0 = ONE + power(q, n) * beta + mul(power(q, 2), Bn - ONE) * beta**2
            d2 = -(Bn - ONE) * beta**2
            require(
                mul(c0, F(n)) + mul(c1, F(n + 1)) == ONE - monomial(6),
                'Exact obligation: mul(c0, F(n)) + mul(c1, F(n + 1)) == ONE - monomial(6)',
            )
            require(
                mul(d0, F(n)) + mul(d2, F(n + 2)) == ONE - monomial(12),
                'Exact obligation: mul(d0, F(n)) + mul(d2, F(n + 2)) == ONE - monomial(12)',
            )
            for c in [c0, c1, d0, d2]:
                for x in coords(c):
                    den = int(x.q)
                    for p in [2, a]:
                        while den % p == 0:
                            den //= p
                    require(den == 1, 'Exact obligation: den == 1')
            count += 1
        for e, length in [(6, 10), (12, 5)]:
            ii = -sum((monomial(e * j) for j in range(length)), ZERO) * fmpq(1, 7)
            require(
                mul(ii, ONE - monomial(e)) == ONE,
                'Exact obligation: mul(ii, ONE - monomial(e)) == ONE',
            )
        total += 2 * count
    return total
