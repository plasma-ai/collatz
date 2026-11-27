"""Exact converted-window or projected-cofactor identities."""

from __future__ import annotations

import json

from util.scalar_profiles import Q, fmpq


def run():
    for a in (3, 5):
        q = Q.monomial(26, a)
        z = Q.monomial(295, a**11)
        beta = fmpq(a, 2) * Q.ONE
        for k in range(-9, 11):
            ck = Q.mul(Q.power(q, -k * (k + 1) // 2), Q.power(z, k))
            w = Q.mul(Q.power(beta, 10), ck)
            x = Q.mul(beta, Q.power(q, k))
            if not Q.mul(w, w) == Q.mul(Q.monomial(24 * k), Q.power(x, 20 - k)):
                raise ValueError(
                    'exact scalar obligation: Q.mul(w, w) == Q.mul(Q.monomial(24 * k), Q.power(x, 20 - k))'
                )
            quotient = Q.mul(Q.mul(w, w) - Q.monomial(24 * k), Q.inv(Q.ONE - x))
            for v0 in Q.coords(quotient):
                d = int(v0.q)
                for p in (2, a):
                    while d % p == 0:
                        d //= p
                if not d == 1:
                    raise ValueError('exact scalar obligation: d == 1')
        print(
            json.dumps(
                dict(
                    a=a,
                    mixed_projection_squared_character_identity=True,
                    localized_divisibility=True,
                    exact_cases=20,
                )
            ),
            flush=True,
        )
