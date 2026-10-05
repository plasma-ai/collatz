#!/usr/bin/env python3
"""Exact large-order corner anchor at the door's known divisor 17218217.

This checks primality by trial division, verifies p | Delta using modular
exponentiation, and computes the exact order of the Bézout generator g.
The succinct identity then places p in G_d at that exact d without needing
to materialize H_d.
"""

from __future__ import annotations

import json
import math

P = 17_218_217
K = 205632218873398596256
A = 325919355854421968365


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def factor_trial(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


# Exact primality at this 25-bit scale.
is_prime = all(P % q for q in range(2, math.isqrt(P) + 1))
assert is_prime

fac = factor_trial(P - 1)
assert math.prod(q**e for q, e in fac.items()) == P - 1
_, x, y = egcd(K, A)
g = pow(2, x, P) * pow(3, y, P) % P
assert (pow(2, A, P) - pow(3, K, P)) % P == 0

order = P - 1
for q, e in fac.items():
    for _ in range(e):
        if order % q == 0 and pow(g, order // q, P) == 1:
            order //= q
        else:
            break
assert order == P - 1

d = order
result = {
    "arithmetic": "exact Python integers",
    "p": P,
    "p_is_prime_trial_division": is_prime,
    "factorization_p_minus_1": {str(q): e for q, e in fac.items()},
    "p_divides_corner_Delta": True,
    "g_mod_p": g,
    "ord_p(g)": order,
    "target_d": d,
    "known_p_divides_G_d_by_succinct_identity": True,
    "scope_limit": (
        "One inhabited large-order stratum is identified. A direct targeted "
        "H_d computation at d=p-1 is not attempted by this program and "
        "supplies no artifact; no interval beyond the exhaustive prefix "
        "d<=20000 is scanned."
    ),
}
print(json.dumps(result, indent=2, sort_keys=True))
