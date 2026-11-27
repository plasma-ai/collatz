"""Exact local arithmetic first tests; no asymptotic inference."""

from __future__ import annotations

import json
import math

from util.scalar_content import Q, fmpq


def run():
    combinatorial = 0
    for L in range(1, 101):
        exps = [1 + L * n for n in range(10)]
        if not any((10 * L // math.gcd(e, 10 * L) == 10 * L for e in exps)):
            raise ValueError(
                'exact scalar obligation: any((10 * L // math.gcd(e, 10 * L) == 10 * L for e in exps))'
            )
        good = [e for e in exps if 10 * L // math.gcd(e, 10 * L) >= 5 * L]
        for k in range(-100, 101):
            if k % 10:
                if not len({e * k % (10 * L) for e in good}) >= 2:
                    raise ValueError(
                        'exact scalar obligation: len({e * k % (10 * L) for e in good}) >= 2'
                    )
                combinatorial += 1
    print(json.dumps(dict(root_choice_cases=combinatorial, passed=True)), flush=True)
    cases = 0
    deep = 0
    for a in (3, 5):
        for r in (5, 14, 25, 70):
            q = Q.monomial(26, a)
            beta = fmpq(a, 2)
            cc = fmpq(2**13, a**10)
            J = Q.ONE
            for n in (r, r - 1):
                for j in range(1, n + 1):
                    J = Q.mul(J, a**j * Q.ONE - Q.monomial(26 * j))
            for k in range(1 - r, r + 1):
                J = Q.mul(J, Q.ONE - beta * Q.power(q, k))
            den = math.lcm(*(int(x.q) for x in Q.coords(J)))
            content = math.gcd(*(int(x * den) for x in Q.coords(J)))
            for p in (3, 7, 11, 13, 19, 31, 41, 61, 101):
                if p == a:
                    continue
                cm = 2**13 * pow(a**10, -1, p) % p
                L = 1
                while pow(cm, L, p) != 1:
                    L += 1
                e = Q.vp_int(a ** (10 * L) - 2 ** (13 * L), p)
                vs = [
                    Q.vp_int((1 - beta**10 * cc**k).p, p)
                    for k in range(1 - r, r + 1)
                    if k % 10
                ]
                ss = max(vs)
                b = 2 * r // L
                pure = sum(
                    (
                        Q.vp_int(a ** (10 * j) - 2 ** (13 * j), p)
                        for n in (r // 10, (r - 1) // 10)
                        for j in range(1, n + 1)
                    )
                )
                mixed = sum(
                    (
                        Q.vp_int((1 - beta * cc ** (k // 10)).p, p)
                        for k in range(1 - r, r + 1)
                        if k % 10 == 0
                    )
                )
                loss = (
                    4 * b * min(e, ss) + 4 * Q.vp_int(math.factorial(2 * r), p)
                    if b
                    else 0
                )
                actual = Q.vp_int(content, p)
                if not actual <= pure + mixed + loss:
                    raise ValueError(
                        'exact scalar obligation: actual <= pure + mixed + loss'
                    )
                if b and ss:
                    gg = math.gcd(a ** (30 * L) - 1, 2 ** (3 * L) - 1)
                    if not min(e, ss) <= Q.vp_int(gg, p):
                        raise ValueError(
                            'exact scalar obligation: min(e, ss) <= Q.vp_int(gg, p)'
                        )
                cases += 1
                deep += int(actual > 1)
    print(
        json.dumps(
            dict(prime_power_cases=cases, nontrivial_power_cases=deep, passed=True)
        ),
        flush=True,
    )
