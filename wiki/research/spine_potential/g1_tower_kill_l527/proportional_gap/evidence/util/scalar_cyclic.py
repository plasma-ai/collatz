"""Exact rational cyclic theta jets and actual-source congruence first tests."""

from __future__ import annotations

import json
import math
import time

from util.scalar_profiles import Q, fmpq, scale


def power_sum(kappa, l, r, e):
    vs = [
        math.comb(l * n * (n - 1) // 2 + r * n, e)
        if l * n * (n - 1) // 2 + r * n >= e
        else 0
        for n in range(2 * e + 1)
    ]
    out = fmpq(0)
    for k in range(2 * e + 1):
        out += vs[0] * kappa**k / (1 - kappa) ** (k + 1)
        vs = [vs[i + 1] - vs[i] for i in range(len(vs) - 1)]
    return out


def cycle(a, j, E, eta=1):
    l = 10 * j
    q = Q.monomial(26, a)
    zz = [Q.monomial(295, a**11), Q.monomial(275, a**10)]
    u = fmpq(2 ** (13 * j), a ** (10 * j)) - 1
    th = []
    kap = []
    for z in zz:
        k = Q.mul(Q.power(q, l * (l - 1) // 2), Q.power(z, l))
        if not all((x == 0 for x in Q.coords(k)[1:])):
            raise ValueError(
                'exact scalar obligation: all((x == 0 for x in Q.coords(k)[1:]))'
            )
        k = Q.coords(k)[0]
        kap.append(k)
        value = Q.ZERO
        for r in range(l):
            c = Q.mul(Q.power(q, r * (r - 1) // 2), Q.power(z, r))
            value += c * sum((u**e * power_sum(k, l, r, e) for e in range(E)), fmpq(0))
        th.append(value)
    beta = fmpq(a, 2) ** 10
    X = (th[0] - beta * th[1] + beta) * fmpq(eta, a**10)
    if not all(
        (Q.coords(X)[k] == 0 for k in range(20) if k not in (0, 3, 8, 11, 15, 16))
    ):
        raise ValueError(
            'exact scalar obligation: all((Q.coords(X)[k] == 0 for k in range(20) if k not in (0, 3, 8, 11, 15, 16)))'
        )
    f = a ** (10 * j) - 2 ** (13 * j)
    d = abs(int((1 - kap[0]).p) * int((1 - kap[1]).p))
    small = (a ** (5 * j) - 2 ** (11 * j)) * (a ** (5 * j) - 2 ** (14 * j))
    if not math.gcd(f, d) == math.gcd(f, small):
        raise ValueError(
            'exact scalar obligation: math.gcd(f, d) == math.gcd(f, small)'
        )
    return (X, d ** (2 * E - 1), f)


def test(h, a, j, E, expect=True):
    st = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    X, den, f = cycle(a, j, E)
    answers = []
    for delta in (0, D + 1):
        A, C, _, _ = Q.forms(h, m, delta, a)
        sc = scale(h, m, delta, a)
        A *= sc
        C *= sc
        vv = (C - Q.mul(A, X)) * den
        ok = True
        for c in Q.coords(vv):
            dd = int(c.q)
            for p in (2, a):
                while dd % p == 0:
                    dd //= p
            if not dd == 1:
                raise ValueError('exact scalar obligation: dd == 1')
            ok &= int(c.p) % f**E == 0
        answers.append(ok)
    if expect:
        if not all(answers):
            raise ValueError('exact scalar obligation: all(answers)')
    elif not not all(answers):
        raise ValueError('exact scalar obligation: not all(answers)')
    print(
        json.dumps(
            dict(
                h=h,
                a=a,
                j=j,
                jet_order=E,
                root_min=h - D - 1,
                congruences=answers,
                claimed=expect,
                modulus_bits=(f**E).bit_length(),
                bad_gcd=str(math.gcd(f, den)),
                seconds=time.monotonic() - st,
            )
        ),
        flush=True,
    )
