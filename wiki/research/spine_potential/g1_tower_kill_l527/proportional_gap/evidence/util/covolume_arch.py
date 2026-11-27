"""First test of the full three-source archimedean mode normalization.

Uses finite polynomial A and the convergent real/complex remainder series.
It never identifies an archimedean theta sum with the compatible dyadic bank.
Numerical diagnostics only; no claimed rigorous enclosure or Q55 bound.
"""

from __future__ import annotations

import json

import mpmath as mp

from util.asymmetric_windows import require


def poch(c, q, start, count):
    answer = mp.mpc(1)
    value = c * q**start
    for _ in range(count):
        answer *= 1 - value
        value *= q
    return answer


def infinity_product(c, q):
    answer = mp.mpc(1)
    value = c * q
    while abs(value) > mp.eps / 100:
        answer *= 1 - value
        value *= q
    return answer


def normalized_A(h, m, delta, q, z0, z1):
    coefficients = [mp.mpc(1)]
    for z, cutoff in [(z0, m - delta), (z1, m + delta)]:
        for k in range(cutoff + 1, m + h + 1):
            reciprocal = z * q**k
            nxt = [mp.mpc(0)] * (len(coefficients) + 1)
            for i, value in enumerate(coefficients):
                nxt[i] += value
                nxt[i + 1] -= reciprocal * value
            coefficients = nxt
    return sum(
        (value * q ** (-i * (i + 1) // 2) for i, value in enumerate(coefficients))
    )


def normalized_tail(h, m, delta, q, zs, s, pinf):
    n = m + h + 1
    total = mp.mpc(0)
    for r in range(1000):
        term = q ** (r * (n - 2 * h) + r * (r - 1) // 2) * zs[s] ** r
        term *= poch(zs[s] / zs[0], q, r + 1, h + delta)
        term *= poch(zs[s] / zs[1], q, r + 1, h - delta)
        total += term
        if r > 2 and abs(term) < mp.eps * abs(total) / 100:
            break
    else:
        raise AssertionError('tail did not converge')
    return total / pinf


def matrix_norm(matrix):
    return max(
        sum(abs(matrix[i, j]) for j in range(matrix.cols)) for i in range(matrix.rows)
    )


def run():
    mp.mp.dps = 90
    beta = mp.mpf(3) / 2
    embeddings = []
    for j in range(20):
        t = mp.root(2, 20) * mp.exp(2j * mp.pi * j / 20)
        q = t**26 / 3
        z0 = t**295 / 3**11
        z1 = t**275 / 3**10
        require(
            abs(z1 / z0 - beta) < mp.mpf('1e-80'),
            "Exact obligation: abs(z1 / z0 - beta) < mp.mpf('1e-80')",
        )
        pinf = [
            infinity_product(q**0, q) * infinity_product(1 / beta, q),
            infinity_product(beta, q) * infinity_product(q**0, q),
        ]
        limit = []
        for delta in range(3):
            L = beta ** (-delta) * q ** (-(delta**2))
            f = q**delta + q ** (-delta) / beta
            limit.append([1, L, L * f])
        limit = mp.matrix(limit)
        require(
            abs(mp.det(limit)) > mp.mpf('1e-30'),
            "Exact obligation: abs(mp.det(limit)) > mp.mpf('1e-30')",
        )
        embeddings.append((q, [z0, z1], pinf, limit))
    for h in [12, 24, 48]:
        m = 18 * h // 5
        errors = []
        conditions = []
        for q, zs, pinf, limit in embeddings:
            actual = []
            for delta in range(3):
                L = beta ** (-delta) * q ** (-(delta**2))
                tails = [
                    normalized_tail(h, m, delta, q, zs, s, pinf[s]) for s in range(2)
                ]
                actual.append(
                    [
                        normalized_A(h, m, delta, q, *zs),
                        L * tails[0],
                        L
                        * (tails[1] - tails[0])
                        * (1 - q)
                        / ((beta - 1) * q ** (h + 1)),
                    ]
                )
            actual = mp.matrix(actual)
            errors.append(matrix_norm(actual - limit) / matrix_norm(limit))
            conditions.append(matrix_norm(actual) * matrix_norm(actual ** (-1)))
        print(
            json.dumps(
                dict(
                    h=h,
                    embeddings=20,
                    max_relative_error=float(max(errors)),
                    max_condition=float(max(conditions)),
                    log2_error=float(mp.log(max(errors), 2)),
                )
            ),
            flush=True,
        )


if __name__ == '__main__':
    run()
