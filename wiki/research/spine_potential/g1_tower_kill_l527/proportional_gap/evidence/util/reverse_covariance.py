"""Exact decade-shift covariance of reverse Padé contacts and outputs."""

from __future__ import annotations

from flint import fmpq

from util.field_descent import monomial, mul, power, project
from util.reverse_pade import run


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cf(k, s, a):
    r = monomial(26, a)
    z0 = monomial(295, a**11)
    sigma = (13 * s * s + 282 * s) % 20
    return (
        project(
            mul(monomial(sigma), mul(power(r, k * (k + 1) // 2 - s * k), power(z0, -k)))
        )
        / a**10
    )


def phi(k, s, n, a):
    return cf(k, s, a) - (
        fmpq(a, 2) ** (10 + s) * 8**n * fmpq(2, a) ** (k - 1) * cf(k - 1, s, a)
        if k
        else 0
    )


def replay():
    for a in (3, 5):
        R = fmpq(2**13, a**10)
        for s in range(10):
            C = fmpq(a**55, 2**76) * R ** (-s)
            for k in range(25):
                require(
                    cf(k + 10, s, a) == C * R**k * cf(k, s, a),
                    'cf(k + 10, s, a) == C * R ** k * cf(k, s, a)',
                )
                if k:
                    require(
                        phi(k + 10, s, 3, a) == C * R**k * phi(k, s, 2, a),
                        'phi(k + 10, s, 3, a) == C * R ** k * phi(k, s, 2, a)',
                    )
    records = []
    for a, eta, m, p, q in [
        (3, 1, 20, 4, 4),
        (3, -1, 23, 6, 4),
        (5, 1, 20, 4, 4),
        (3, 1, 32, 8, 6),
        (3, 1, 40, 8, 8),
        (3, 1, 80, 16, 8),
    ]:
        x = run(m, q, a, eta, p=p)
        y = run(m + 10, q, a, eta, p=p + 10)
        R = fmpq(2**13, a**10)
        if not x['used_nullspace'] and (not y['used_nullspace']):
            require(
                [fmpq(v) for v in y['den']]
                == [fmpq(v) * R**j for j, v in enumerate(x['den'])],
                "[fmpq(v) for v in y['den']] == [fmpq(v) * R ** j for j, v in enumerate(x['den'])]",
            )
        require(x['primitive'] == y['primitive'], (m, p, q, a, eta))
        require(
            x['V'] == y['V'] and x['H'] == y['H'],
            "x['V'] == y['V'] and x['H'] == y['H']",
        )
        records.append(
            {k: x[k] for k in ('m', 'p', 'L', 'a', 'eta', 'K', 'H', 'V', 'margin')}
        )
    for m, p, q in [(30, 5, 6), (40, 7, 8), (40, 9, 10)]:
        x = run(m, q, p=p, shared=True)
        y = run(m + 10, q, p=p + 10, shared=True)
        if not x['used_nullspace'] and (not y['used_nullspace']):
            require(x['primitive'] == y['primitive'], (m, p, q))
        records.append(
            dict(
                shared=True,
                m=m,
                p=p,
                q=q,
                equal=x['primitive'] == y['primitive'],
                singular=x['used_nullspace'] or y['used_nullspace'],
            )
        )
    return records
