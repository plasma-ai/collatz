"""Exact local arithmetic first tests; no asymptotic inference."""

from __future__ import annotations

import json
import math

from util.scalar_cyclic import Q, fmpq


def run():
    for a in (3, 5):
        q = Q.monomial(26, a)
        z = Q.monomial(295, a**11)
        beta = fmpq(a, 2)
        out = []
        for j in (-3, -2, -1, 1, 2, 3):
            k = 10 * j
            ck = Q.mul(Q.power(q, -k * (k + 1) // 2), Q.power(z, k))
            w = beta**10 * ck
            F = Q.ONE - beta * Q.power(q, k)
            diff = Q.mul(w - fmpq(2) ** (6 * j) * Q.ONE, Q.inv(F))
            for c in Q.coords(diff):
                d = int(c.q)
                for p in (2, a):
                    while d % p == 0:
                        d //= p
                if not d == 1:
                    raise ValueError('exact scalar obligation: d == 1')
            if not all((c == 0 for c in Q.coords(F)[1:])):
                raise ValueError(
                    'exact scalar obligation: all((c == 0 for c in Q.coords(F)[1:]))'
                )
            ff = abs(int(Q.coords(F)[0].p))
            out.append([j, str(math.gcd(ff, 2 ** (6 * abs(j)) - 1))])
        print(
            json.dumps(dict(a=a, projected_cofactor_identities=6, bad_gcds=out)),
            flush=True,
        )
