"""Finite type-II field descent in Q(t), t^20=2, with complete rational projection.

No asymptotic value-height assertion is made. No external data or writes.
"""

from __future__ import annotations

import math
import time

from flint import fmpq, fmpq_poly

from .affine_norm import require
from .core import bank as bank_series, tape

MOD = fmpq_poly([-2] + [0] * 19 + [1])
ZERO = fmpq_poly([])
ONE = fmpq_poly([1])


def mul(x, y):
    return x * y % MOD


def inv(x):
    g, s, _ = x.xgcd(MOD)
    require(g == ONE, 'Exact finite obligation: g == ONE')
    return s % MOD


def power(x, k):
    if k < 0:
        return power(inv(x), -k)
    out = ONE
    while k:
        if k & 1:
            out = mul(out, x)
        x = mul(x, x)
        k //= 2
    return out


def monomial(e, den=1):
    q, r = divmod(e, 20)
    c = fmpq(2) ** q / den
    return fmpq_poly([0] * r + [c])


def project(x):
    x %= MOD
    return x[0] + x[3] + 2 * (x[8] + x[11] + x[15] + x[16])


def v2int(x):
    x = abs(int(x))
    return (x & -x).bit_length() - 1 if x else 10**9


def v20(x):
    if not x:
        return 10**12
    return min((20 * (v2int(c.p) - v2int(c.q)) + r for r, c in enumerate(x) if c))


def approximation(ns, m, a=3, eta=1):
    start = time.monotonic()
    N = 2 * ns
    require(m >= N, 'Exact finite obligation: m >= N')
    r = monomial(26, a)
    c = monomial(295, a**11)
    z = [c, c * fmpq(a, 2)]
    H = [ONE]
    for s in range(2):
        for k in range(m + 1, m + ns + 1):
            node = mul(power(r, -k), inv(z[s]))
            nxt = [ZERO] * (len(H) + 1)
            for i, h in enumerate(H):
                nxt[i] -= mul(node, h)
                nxt[i + 1] += h
            H = nxt
    av = [mul(h, power(r, -i * (i + 1) // 2)) for i, h in enumerate(H)]
    Aval = sum(av, ZERO)
    for s in range(2):
        for k in range(m + 1, m + ns + 1):
            val = sum(
                (
                    mul(
                        av[i],
                        mul(power(r, (k - i) * (k - i - 1) // 2), power(z[s], k - i)),
                    )
                    for i in range(N + 1)
                ),
                ZERO,
            )
            require(not val, 'Exact finite obligation: not val')
    Bs = []
    for s in range(2):
        partial = [ZERO]
        for k in range(m + 1):
            term = mul(power(r, k * (k - 1) // 2), power(z[s], k))
            partial.append(partial[-1] + term)
        Bs.append(sum((mul(av[i], partial[m - i + 1]) for i in range(N + 1)), ZERO))
    h = fmpq(a, 2) ** 10
    rat = mul(Bs[0] - h * Bs[1], inv(Aval)) + h * ONE
    rat *= fmpq(eta, a**10)
    projected = project(rat)
    P, Q = (int(projected.p), int(projected.q))
    require(math.gcd(P, Q) == 1, 'Exact finite obligation: math.gcd(P, Q) == 1')
    height = (abs(P) + abs(Q)).bit_length()
    precision = max(4096, 2 * height + 100)
    rho = bank_series(a, eta, 10, precision)
    ev = (Q * rho - P) % (1 << precision)
    V = v2int(ev)
    require(V < precision - 20, 'Exact finite obligation: V < precision - 20')
    d, g = tape(10, 30)
    E = 0
    D = 0
    for k in range(20):
        D += d[k]
        free = mul(power(r, k * (k - 1) // 2), power(c, k)) * fmpq(1, a**10)
        require(
            project(free) == fmpq(2) ** E / a**D,
            'Exact finite obligation: project(free) == fmpq(2) ** E / a ** D',
        )
        E += g[k] + d[k + 1]
    denom = math.lcm(*(int(v.q) for v in Aval))
    integral = Aval * denom
    _, denInv, _ = integral.xgcd(MOD)
    norm_den_lcm = math.lcm(*(int(v.q) for v in denInv))
    k = m + ns + 1
    tail = sum(
        (
            mul(av[i], mul(power(r, (k - i) * (k - i - 1) // 2), power(c, k - i)))
            * (1 - h * fmpq(a, 2) ** (k - i))
            for i in range(N + 1)
        ),
        ZERO,
    ) * fmpq(eta, a**10)
    return dict(
        ns=ns,
        m=m,
        a=a,
        eta=eta,
        V=V,
        H=height,
        margin=V - height,
        tail_v20=v20(tail) - v20(Aval),
        A_v20=v20(Aval),
        inverse_denominator_bits=norm_den_lcm.bit_length(),
        Q_bits=abs(Q).bit_length(),
        P_bits=abs(P).bit_length(),
        seconds=round(time.monotonic() - start, 3),
        P_hex=hex(P),
        Q_hex=hex(Q),
    )
