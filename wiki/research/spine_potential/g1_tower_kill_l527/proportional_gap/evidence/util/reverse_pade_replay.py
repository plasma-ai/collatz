"""Reconstruct positive and control certificates; no Pade linear solve."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import fmpq

from util.core import bank
from util.field_descent import monomial, mul, power, project
from util.reverse_pade import polyval, vp, vpq

HOME_DIR = Path(__file__).resolve().parents[1] / 'assets'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def replay_reverse(checker):
    for L, a, eta in [(4, 3, 1), (6, 3, 1), (4, 3, -1), (4, 5, 1)]:
        d = json.loads(
            (
                HOME_DIR / f'reverse_pade_m20_L{L}_p{L}_shared0_a{a}_eta{eta}.json'
            ).read_text()
        )
        m = 20
        n, s = divmod(m, 10)
        sigma = (13 * m * m + 282 * m) % 20
        den = list(map(fmpq, d['den']))
        num = list(map(fmpq, d['num']))
        r = monomial(26, a)
        zs = [monomial(295, a**11), monomial(275, a**10)]
        b = fmpq(a, 2) ** 10
        W = fmpq(a**10, 2**13) ** n
        T = fmpq(8) ** n
        ys = fmpq(a, 2) ** s
        co = []
        for k in range(2 * L + 2):
            value = project(
                mul(
                    monomial(sigma),
                    mul(power(r, k * (k + 1) // 2 - s * k), power(zs[0], -k)),
                )
            )
            if k:
                j = k - 1
                value -= (
                    b
                    * ys
                    * T
                    * project(
                        mul(
                            monomial(sigma),
                            mul(power(r, j * (j + 1) // 2 - s * j), power(zs[1], -j)),
                        )
                    )
                )
            co.append(value * fmpq(eta, a**10))
        for k in range(2 * L + 1):
            val = sum((den[j] * co[k - j] for j in range(min(k, L) + 1)), fmpq(0))
            require(
                val == (num[k] if k <= L else 0), 'val == (num[k] if k <= L else 0)'
            )
        fm = fmpq(0)
        for k in range(m + 1):
            fm += project(
                mul(power(r, k * (k - 1) // 2), power(zs[0], k) - b * power(zs[1], k))
            ) * fmpq(eta, a**10)
        fm += fmpq(eta, 2**10)
        gam = fmpq(2) ** ((13 * m * m + 282 * m) // 20) / fmpq(a) ** (m * (m + 21) // 2)
        A = polyval(den, W)
        B = polyval(num, W)
        c0 = A * fm - gam * B
        pair = list(map(int, d['primitive']))
        require(
            A * pair[1] == c0 * pair[0] and math.gcd(*pair) == 1,
            'A * pair[1] == c0 * pair[0] and math.gcd(*pair) == 1',
        )
        k = m + 1
        tau = (26 * k * (k - 1) // 2 + 275 * k - 200 - 3 + 19) // 20
        scale = fmpq(pair[0]) / A
        K = vpq(scale, 2) + min(vpq(A, 2) + tau, vpq(gam * B, 2))
        H = sum(map(abs, pair)).bit_length()
        prec = 2 * H + 1000
        V = vp((pair[0] * bank(a, eta, 10, prec) - pair[1]) % (1 << prec), 2)
        require(
            d['K'] == K and d['H'] == H and (d['V'] == V) and (K <= V),
            "K == d['K'] and H == d['H'] and (V == d['V']) and (K <= V)",
        )
        require(
            vp(pair[0], a) > 0 and vp(pair[1], a) == 0,
            'vp(pair[0], a) > 0 and vp(pair[1], a) == 0',
        )
        checker.check(
            f'm={m},q={L},a={a},eta={eta}: contact and primitive bank replay', True
        )
