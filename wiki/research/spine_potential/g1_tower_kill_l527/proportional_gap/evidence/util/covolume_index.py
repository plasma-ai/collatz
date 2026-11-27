"""Factorized source determinants isolate the residual common-window ideal."""

from __future__ import annotations

import json
import math
from functools import lru_cache

from flint import fmpq

from util.asymmetric_windows import log2int, require


def logq(x):
    return log2int(x.p) - log2int(x.q)


from util.asymmetric_transfer import connection, scale
from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    expected,
    fmpz_mat,
    inv,
    monomial,
    mul,
    vp_int,
)
from util.covolume_determinants import adjacent_formula, norm


def mulmono(x, k):
    return (x[0] * k, x[1] * k)


def addmono(x, y):
    return (x[0] + y[0], x[1] + y[1])


def normmono(x, a):
    return fmpq(2) ** x[0] * fmpq(a) ** (-20 * x[1])


@lru_cache(None)
def normdiff(x, y, a):
    e = x[0] - y[0]
    b = x[1] - y[1]
    g = math.gcd(e, 20)
    return (
        normmono(y, a) * abs(1 - fmpq(2) ** (e // g) * fmpq(a) ** (-b * (20 // g))) ** g
    )


def source_norm(m0, m1, M0, M1, a):
    q = (26, 1)
    zs = [(295, 11), (275, 10)]
    ms = [m0, m1]
    Ms = [M0, M1]
    N = sum((M - m for M, m in zip(Ms, ms)))
    e = (m0 - 1) * (m0 - 2) // 2 + (m1 - 1) * (m1 - 2) // 2 - 4 - N * (N + 5) // 2
    out = normmono(
        addmono(mulmono(q, e), addmono(mulmono(zs[0], m0 - 1), mulmono(zs[1], m1 - 1))),
        a,
    )
    out *= normdiff(
        addmono(mulmono(q, m0 - 1), zs[0]), addmono(mulmono(q, m1 - 1), zs[1]), a
    )
    us = [addmono(mulmono(q, -m), mulmono(z, -1)) for m, z in zip(ms, zs)]
    for m, M, z in zip(ms, Ms, zs):
        for K in range(m + 1, M + 1):
            w = addmono(mulmono(q, -K), mulmono(z, -1))
            out *= normdiff(w, us[0], a) * normdiff(w, us[1], a)
    return out


def adjacent_norm(h, m, d, a, safe=True):
    q = (26, 1)
    z0 = (295, 11)
    z1 = (275, 10)
    out = source_norm(m - d, m + d + 2, m + h, m + h, a)
    u = addmono(mulmono(q, -(m - d)), mulmono(z0, -1))
    v1 = addmono(mulmono(q, -(m + d + 1)), mulmono(z1, -1))
    v2 = addmono(mulmono(q, -(m + d + 2)), mulmono(z1, -1))
    out *= normdiff(v1, u, a) * normdiff(v2, u, a) * normdiff(v2, addmono(u, q), a)
    if safe:
        for j in range(3):
            _, _, _, be, D, _ = expected(h, m, d + j)
            out *= fmpq(2) ** (20 * ((D + 19) // 20)) * fmpq(a) ** (-20 * be)
    return out


def without(x, primes):
    for p in primes:
        x /= fmpq(p) ** (vp_int(x.p, p) - vp_int(x.q, p))
    return x


def relative_source_matrix(h, a):
    m = 18 * h // 5
    D = h // 6
    cs = [[ONE, ZERO, ZERO], [ZERO, ONE, ZERO], [ZERO, ZERO, ONE]]
    for d in range(-D, D - 1):
        gam, _ = connection(h, m, d, a)
        cs.append(
            [
                -mul(
                    sum((mul(gam[j], cs[-3 + j][i]) for j in range(3)), ZERO),
                    inv(gam[3]),
                )
                for i in range(3)
            ]
        )
    ss = [scale(h, m, d, a) for d in range(-D, D + 2)]
    cs = [[x * ss[j] / ss[i] for i, x in enumerate(col)] for j, col in enumerate(cs)]
    den = math.lcm(*(int(c.q) for col in cs for x in col for c in coords(x)))
    M = fmpz_mat(
        [
            [int(c * den) for x in col for c in coords(mul(monomial(j), x))]
            for col in cs
            for j in range(20)
        ]
    )
    return M, den


def relative_source_image(h, a):
    M, den = relative_source_matrix(h, a)
    H = M.hnf()
    return fmpq(math.prod(abs(int(H[i, i])) for i in range(60)), den**60)


def run():
    for h, m, d, a in [(3, 12, -1, 3), (6, 22, 2, 3), (6, 22, -2, 5)]:
        require(
            adjacent_norm(h, m, d, a, False) == norm(adjacent_formula(h, m, d, a)),
            'Exact obligation: adjacent_norm(h, m, d, a, False) == norm(adjacent_formula(h, m, d, a))',
        )
    for h in [6, 12, 24, 36, 48]:
        m = 18 * h // 5
        D = h // 6
        a = 3
        first = adjacent_norm(h, m, -D, a)
        require(first.q == 1, 'Exact obligation: first.q == 1')
        if h in [12, 24, 36, 48]:
            relative = relative_source_image(h, a)
            image = relative * first
            require(image.q == 1, 'Exact obligation: image.q == 1')
            tail = m - 2 * h
            K0 = tail * (tail + 21) // 2 + 10
            require(
                vp_int(image.p, a) == 20 * (K0 + 10),
                'Exact obligation: vp_int(image.p, a) == 20 * (K0 + 10)',
            )
            common = source_norm(m + D, m + D + 1, m + h, m + h, a)
            residual = without(image / common, [2, a])
            require(residual.q == 1, 'Exact obligation: residual.q == 1')
            if h == 12:
                require(residual == 49, 'Exact obligation: residual == 49')
            if h == 24:
                require(
                    residual == 1527618936371880625,
                    'Exact obligation: residual == 1527618936371880625',
                )
            hybrid = (
                fmpq(2) ** vp_int(first.p, 2)
                * fmpq(a) ** (20 * (K0 + 10))
                * without(common, [2, a])
                * residual
            )
            require(
                (hybrid / image).q == 1, 'Exact obligation: (hybrid / image).q == 1'
            )
            print(
                json.dumps(
                    dict(
                        stage='common_residual',
                        h=h,
                        numerator_bits=int(residual.p).bit_length(),
                        denominator_bits=int(residual.q).bit_length(),
                        residual=str(residual)
                        if max(
                            int(residual.p).bit_length(), int(residual.q).bit_length()
                        )
                        < 100
                        else None,
                        log2=logq(residual),
                        va_source_image=vp_int(image.p, a),
                        va_expected=20 * (K0 + 10),
                        hybrid_extra_dyadic_bits=logq(hybrid / image),
                    )
                ),
                flush=True,
            )
        print(
            json.dumps(
                dict(
                    stage='seven_bound',
                    h=h,
                    adjacent_v7=vp_int(first.p, 7),
                    ratio=vp_int(first.p, 7) / h,
                )
            ),
            flush=True,
        )


if __name__ == '__main__':
    run()
