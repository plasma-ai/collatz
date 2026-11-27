"""Exact converted-window or projected-cofactor identities."""

from __future__ import annotations

import json

from util.scalar_profiles import Q


def run():
    for a in (3, 5):
        h = 6
        m = 21
        for delta in (-1, 0, 2):
            for j in (-2, -1, 1, 2):
                AA, CC = Q.shifted(h, m, delta, j, a, 1)
                A, C, _, _ = Q.forms(h, m + j, delta, a, 1)
                q = Q.monomial(26, a)
                z0 = Q.monomial(295, a**11)
                scalar = Q.mul(
                    Q.power(q, 2 * h * j - j * (j - 1) // 2), Q.power(z0, -j)
                )
                if not (AA == Q.mul(scalar, A) and CC == Q.mul(scalar, C)):
                    raise ValueError(
                        'exact scalar obligation: AA == Q.mul(scalar, A) and CC == Q.mul(scalar, C)'
                    )
        print(
            json.dumps(dict(a=a, shifted_window_identity=True, exact_cases=12)),
            flush=True,
        )
