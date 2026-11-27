"""Exact asymmetric value, denominator and norm checks."""

from __future__ import annotations

from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    expected,
    fmpq,
    forms,
    monomial,
    mul,
    power,
    require,
    v20,
    vp_field,
)


def one(h, m, d, a, eta):
    A, C, Bs, H = forms(h, m, d, a, eta)
    aa, b0, b1, bb, D, E = expected(h, m, d)
    P = 2 * h * m + h * h + 22 * h + d - d * d
    require(H[0] == monomial(-D) * a**P, 'exact asymmetric constant term')
    require(
        [vp_field(x, a) for x in [A, *Bs, C]] == [aa, b0, b1, bb],
        'Exact obligation: [vp_field(x, a) for x in [A, *Bs, C]] == [aa, b0, b1, bb]',
    )
    require(
        [v20(A), v20(C)] == [-D, -D], 'Exact obligation: [v20(A), v20(C)] == [-D, -D]'
    )
    require(
        [v20(x) for x in Bs] == [-D, -D],
        'the separate source truncations have the same least dyadic term',
    )
    r = monomial(26, a)
    z0 = monomial(295, a**11)
    z1 = monomial(275, a**10)
    b = fmpq(a, 2) ** 10
    k = m + h + 1
    theta0 = sum(
        (mul(power(r, j * (j - 1) // 2), power(z0, j)) for j in range(k + 5)), ZERO
    )
    theta1 = sum(
        (mul(power(r, j * (j - 1) // 2), power(z1, j)) for j in range(k + 5)), ZERO
    )
    X = (theta0 - b * theta1 + b * ONE) * fmpq(eta, a**10)
    require(
        v20(mul(A, X) - C)
        == 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200,
        'Exact obligation: v20(mul(A, X) - C) == 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200',
    )
    S = fmpq(2) ** ((D + 19) // 20) * fmpq(a) ** (-bb)
    AC = [S * A, S * C]
    require(
        all((c.q == 1 for x in AC for c in coords(x))),
        'Exact obligation: all((c.q == 1 for x in AC for c in coords(x)))',
    )
    require(
        all(c.q == 1 for x in Bs for c in coords(S * x)),
        'the safe complete three-source presentation is integral',
    )
    norm = sum((abs(int(c)) for x in AC for c in coords(x)))
    require(
        norm <= 2 ** (h + 2) * a**E, 'Exact obligation: norm <= 2 ** (h + 2) * a ** E'
    )
