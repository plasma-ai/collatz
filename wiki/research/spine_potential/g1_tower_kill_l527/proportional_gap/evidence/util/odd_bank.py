"""Finite Newton sums reconstruct regularized odd-place source values."""

from __future__ import annotations

import json
import math

from flint import fmpq

from .core import vp
from .exact import require
from .field_descent import inv, v20
from .weighted_source import field_data


def newton_geometric(k, s, l, C, mod):
    values = [
        math.comb(5 * l * b * (b - 1) + s * b, k)
        if 5 * l * b * (b - 1) + s * b >= k
        else 0
        for b in range(2 * k + 1)
    ]
    coeff = []
    while values:
        coeff.append(values[0])
        values = [y - x for x, y in zip(values, values[1:])]
    return (
        sum(
            (
                c * pow(C, j, mod) * pow(pow((1 - C) % mod, j + 1, mod), -1, mod)
                for j, c in enumerate(coeff)
            )
        )
        % mod
    )


def odd_bank(p, prec, l=1, a=3, eta=1):
    mod = p**prec
    N = 10 * l
    Q = pow(2, 13 * l, mod) * pow(pow(a, 10 * l, mod), -1, mod) % mod
    delta = (Q - 1) % mod
    require(delta % p == 0, 'delta % p == 0')
    C = (
        pow(2, 65 * l * l + 141 * l, mod)
        * pow(pow(a, 50 * l * l + 105 * l, mod), -1, mod)
        % mod
    )
    C1 = C * pow(8, l, mod) % mod
    require((1 - C) % p and (1 - C1) % p, '(1 - C) % p and (1 - C1) % p')
    total = 0
    odd = clock = 0
    for s in range(N):
        d = 10 + s
        g = (3 * (11 + s) + 9) // 10
        odd += d
        F = pow(2, clock, mod) * pow(pow(a, odd, mod), -1, mod) % mod
        regular = []
        for cc in (C, C1):
            regular.append(
                sum(
                    pow(delta, k, mod) * newton_geometric(k, s, l, cc, mod)
                    for k in range(prec)
                )
                % mod
            )
        total = (total - eta * F * (pow(2, g, mod) * regular[1] - regular[0])) % mod
        clock += g + d + 1
    return total


def two_content():
    for h in range(1, 21):
        d = (234 * h * h + 804 * h + 78 + 19) // 20
        expected = 20 * d - (234 * h * h + 804 * h + 78)
        A = field_data(h, 2, 4 * h + 4, 3, 1)[2][0]
        bar = A * fmpq(2**d, 3 ** (h * (2 * h + 1)))
        require(
            v20(bar) == expected and 0 < expected < 20,
            'v20(bar) == expected and 0 < expected < 20',
        )
        if h in (1, 2, 4, 6):
            u = inv(bar) * 2
            den = math.lcm(*(int(x.q) for x in u))
            require(den % 2 == 1, 'den % 2 == 1')
            u *= den
            require(all(x.q == 1 for x in u), 'all((x.q == 1 for x in u))')
            from .field_descent import mul

            result = mul(u, A) * fmpq(2**d * 3 ** (28 * h + 60))
            require(
                result.degree() == 0 and vp(result[0].p, 2) == 1,
                'result.degree() == 0 and vp(result[0].p, 2) == 1',
            )
        print(
            json.dumps(
                dict(
                    test='canonical_linear_content',
                    h=h,
                    uniformizer_order=expected,
                    minimum_v2=1,
                )
            ),
            flush=True,
        )
