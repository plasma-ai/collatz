"""Exact unit Bezout repairs and a projective-conic first test."""

from __future__ import annotations

import json

from flint import fmpq

from util.asymmetric_windows import ONE, ZERO, inv, monomial, mul, power, require


def bezout():
    checked = 0
    for a in [3, 5]:
        q = monomial(26, a)
        beta = fmpq(a, 2)
        S6 = sum((monomial(6 * j) for j in range(10)), ZERO)
        S12 = sum((monomial(12 * j) for j in range(5)), ZERO)
        for n in list(range(-20, 21)) + [50, 100]:
            qn = power(q, n)
            An = mul(qn - ONE, inv(q - ONE))
            Bn = mul(mul(qn, qn) - ONE, inv(mul(q, q) - ONE))
            Fn = ONE - qn * beta
            F1 = ONE - mul(qn, q) * beta
            F2 = ONE - mul(qn, mul(q, q)) * beta
            J1 = mul(ONE + mul(q, An) * beta, Fn) - mul(An * beta, F1)
            J2 = mul(ONE + qn * beta + mul(mul(q, q), Bn) * beta**2, Fn) - mul(
                Bn * beta**2, F2
            )
            E1 = mul(ONE + mul(q, An - ONE) * beta, Fn) - mul((An - ONE) * beta, F1)
            E2 = mul(ONE + qn * beta + mul(mul(q, q), Bn - ONE) * beta**2, Fn) - mul(
                (Bn - ONE) * beta**2, F2
            )
            require(ONE * (1 - beta) == J1, 'Exact obligation: J1 == ONE * (1 - beta)')
            require(
                ONE * (1 - beta**2) == J2,
                'Exact obligation: J2 == ONE * (1 - beta ** 2)',
            )
            require(
                ONE - monomial(6) == E1, 'Exact obligation: E1 == ONE - monomial(6)'
            )
            require(
                ONE - monomial(12) == E2, 'Exact obligation: E2 == ONE - monomial(12)'
            )
            if a == 3:
                require(-2 * J1 == ONE, 'Exact obligation: -2 * J1 == ONE')
                require(
                    -12 * J2 + 2 * mul(S12, E2) == ONE,
                    'Exact obligation: -12 * J2 + 2 * mul(S12, E2) == ONE',
                )
            else:
                require(
                    -10 * J1 + 2 * mul(S6, E1) == ONE,
                    'Exact obligation: -10 * J1 + 2 * mul(S6, E1) == ONE',
                )
            checked += 1
    print(
        json.dumps(
            dict(
                stage='unit_identities',
                parameters=checked,
                a3_adjacent_unit=True,
                a3_next_nearest_unit=True,
                a5_adjacent_unit=True,
            )
        ),
        flush=True,
    )
    p = 7
    t = 3
    a = 5
    beta = a * pow(2, -1, p) % p
    q = pow(t, 26, p) * pow(a, -1, p) % p
    require(
        pow(t, 20, p) == 2
        and (1 - beta * q) % p == 0
        and ((1 - beta * pow(q, 3, p)) % p == 0),
        'Exact obligation: pow(t, 20, p) == 2 and (1 - beta * q) % p == 0 and ((1 - beta * pow(q, 3, p)) % p == 0)',
    )
    print(
        json.dumps(dict(stage='a5_step2_nonunit', prime=p, t=t, q=q, beta=beta, n=1)),
        flush=True,
    )


def detmod(rows, p):
    rows = [r[:] for r in rows]
    d = 1
    for j in range(len(rows)):
        pivot = next((i for i in range(j, len(rows)) if rows[i][j] % p), None)
        if pivot is None:
            return 0
        if pivot != j:
            rows[j], rows[pivot] = (rows[pivot], rows[j])
            d = -d
        z = rows[j][j] % p
        d = d * z % p
        for i in range(j + 1, len(rows)):
            fac = rows[i][j] * pow(z, -1, p) % p
            for k in range(j, len(rows)):
                rows[i][k] = (rows[i][k] - fac * rows[j][k]) % p
    return d % p


def conic():
    p = 65537
    t = 20326
    from util.covolume_index import relative_source_matrix

    C, _ = relative_source_matrix(12, 3)
    rows = [
        [
            sum(int(C[20 * j, 20 * k + e]) * pow(t, e, p) for e in range(20)) % p
            for k in range(3)
        ]
        for j in range(6)
    ]
    require(pow(t, 20, p) == 2, 'Exact obligation: pow(t, 20, p) == 2')
    powers = [(2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    quadratic = [
        [pow(r[0], u, p) * pow(r[1], v, p) * pow(r[2], w, p) % p for u, v, w in powers]
        for r in rows
    ]
    determinant = detmod(quadratic, p)
    require(determinant == 6186, 'Exact obligation: determinant == 6186')
    print(
        json.dumps(
            dict(
                stage='no_projective_conic',
                h=12,
                a=3,
                p=p,
                t=t,
                determinant=determinant,
                rows=rows,
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    bezout()
    conic()
