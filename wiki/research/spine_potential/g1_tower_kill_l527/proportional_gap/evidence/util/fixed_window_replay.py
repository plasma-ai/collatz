"""Independent reconstruction of saved quotient-lift witnesses, without LLL."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import fmpq, fmpq_poly

from util.core import bank
from util.field_descent import ZERO, monomial, mul, project
from util.weighted_source import PI, E, field_data

P = Path(__file__).resolve().parents[1] / 'assets'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def vp(x, p):
    x = abs(int(x))
    k = 0
    if not x:
        return 10**9
    while x % p == 0:
        x //= p
        k += 1
    return k


def replay_lifts(checker):
    for m in (12, 32, 48, 80):
        d = json.loads((P / f'fixed_lift_h2_m{m}.json').read_text())
        h = 2
        a = 3
        u = list(map(int, d['u']))
        fd = field_data(h, 2, m, a, 1)
        A = sum(
            (mul(fmpq_poly(u[20 * j : 20 * j + 20]), fd[j][0]) for j in range(3)), ZERO
        )
        C = sum(
            (mul(fmpq_poly(u[20 * j : 20 * j + 20]), fd[j][1]) for j in range(3)), ZERO
        )
        require(
            all(project(mul(A, monomial(e))) == PI[e] * project(A) for e in E),
            'all((project(mul(A, monomial(e))) == PI[e] * project(A) for e in E))',
        )
        cols = [
            (project(mul(monomial(e), aa)), project(mul(monomial(e), cc)))
            for aa, cc in fd
            for e in range(20)
        ]
        D = math.lcm(*(int(x.q) for col in cols for x in col))
        c1 = int(D * project(A))
        c0 = int(D * project(C))
        g = math.gcd(c1, c0)
        Codd = g >> vp(g, 2)
        pp = [c1 // Codd, c0 // Codd]
        require(
            pp == list(map(int, d['odd_reduced'])),
            "pp == list(map(int, d['odd_reduced']))",
        )
        k0 = m + h + 1
        L = 2 * h + 2
        expo = k0 * (k0 - 1) // 2 - k0 * L
        tail20 = 26 * expo + 275 * (k0 - L) - 200
        K = vp(D, 2) + (tail20 - 3 + 19) // 20
        require(d['K'] == K, "K == d['K']")
        rp = fmpq(821, 1000)
        zp = fmpq(234, 1000)
        kap = (
            D
            * fmpq(4, a**10)
            * (1 + fmpq(a, 2) ** 10)
            * fmpq(9, 4) ** (2 * h)
            * rp**expo
            * zp ** (k0 - L)
            / (1 - zp)
        )
        require(
            abs(c1) * int(kap.q) > int(kap.p) * sum(map(abs, u)),
            'abs(c1) * int(kap.q) > int(kap.p) * sum(map(abs, u))',
        )
        rho = bank(a, 1, 10, K + 256)
        val = vp((pp[0] * rho - pp[1]) % (1 << K + 256), 2)
        require(
            K <= val < K + 256 and val == d['value'],
            "K <= val < K + 256 and val == d['value']",
        )
        require(
            K - sum(map(abs, pp)).bit_length() == d['margin'],
            "K - sum(map(abs, pp)).bit_length() == d['margin']",
        )
        require(
            not (pp[0] and pp[1] % pp[0] == 0 and (pp[1] // pp[0] >= 1)),
            'not (pp[0] and pp[1] % pp[0] == 0 and (pp[1] // pp[0] >= 1))',
        )
        checker.check(f'h={h},m={m}: full-content input and original-bank replay', True)
