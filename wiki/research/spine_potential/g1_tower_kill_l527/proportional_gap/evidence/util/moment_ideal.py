"""Exact first tests of the q-moment ideal prime-power estimate."""

from __future__ import annotations

import json
import math

from flint import fmpq, fmpq_mat, fmpz_mat

from util.asymmetric_windows import coords, log2int, monomial, mul, require
from util.covolume_determinants import source_basis


def vp(x, p, cap=100000):
    if not x:
        return cap
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def emit(**kw):
    print(json.dumps(kw), flush=True)


def rootlift(r, ell, c, p, prec):
    modulus = p
    for _ in range(1, prec):
        delta = ((pow(r, ell) - c) // modulus) % p
        r -= modulus * delta * pow(ell * pow(r, ell - 1, p), -1, p)
        modulus *= p
        r %= modulus
    return r


def moments(q, z0, z1, m0, m1, n0, n1, mod):
    H = [1]
    for z, m, n in [(z0, m0, n0), (z1, m1, n1)]:
        for K in range(m + 1, m + n + 1):
            u = pow(pow(q, K, mod) * z, -1, mod)
            out = [0] * (len(H) + 1)
            for i, x in enumerate(H):
                out[i] = (out[i] - u * x) % mod
                out[i + 1] = (out[i + 1] + x) % mod
            H = out
    N = n0 + n1
    return [
        sum(x * pow(q, -((i + j) * (i + j + 1) // 2), mod) for i, x in enumerate(H))
        % mod
        for j in range(N + 1)
    ]


def local_tests():
    prec = 28
    tested = exactlarge = positive = 0
    examples = []
    for p in [3, 5, 7, 11, 13, 17, 19]:
        mod = p**prec
        for q0 in range(1, p):
            ell = next(e for e in range(1, p) if pow(q0, e, p) == 1)
            if ell > 12:
                continue
            kappa = (-1) ** (ell + 1)
            roots = [z for z in range(1, p) if pow(z, ell, p) == kappa % p]
            if not roots:
                continue
            zeta = rootlift(q0, ell, 1, p, prec)
            roots = [rootlift(z, ell, kappa, p, prec) for z in roots[:2]]
            for t, s0, s1 in [
                (1, 1, 1),
                (2, 1, 2),
                (3, 1, 1),
                (4, 1, 1),
                (5, 1, 1),
                (9, 2, 1),
                (2, 4, 1),
            ]:
                q = zeta * (1 + p**t) % mod
                z0 = roots[0] * (1 + p**s0) % mod
                z1 = roots[-1] * (1 + 2 * p**s1) % mod
                s = max(
                    vp((pow(z0, ell, mod) - kappa) % mod, p, prec),
                    vp((pow(z1, ell, mod) - kappa) % mod, p, prec),
                )
                for n0, n1 in [
                    (ell, ell + 1),
                    (2 * ell + 1, ell - 1),
                    (max(1, ell - 1), 1),
                ]:
                    N = n0 + n1
                    ms = moments(q, z0, z1, 3, 7, n0, n1, mod)
                    value = min(vp(v, p, prec) for v in ms)
                    first = min(vp(v, p, prec) for v in ms[:3])
                    require(
                        first == value,
                        'first three q-moments generate the full ideal locally',
                    )
                    bound = 4 * (N // ell) * min(t, s) + vp(math.factorial(N // ell), p)
                    require(
                        value <= min(bound, prec), 'prime-power common-moment bound'
                    )
                    tested += 1
                    positive += int(value > 0)
                    if t > 4 * s:
                        mm = moments(zeta, z0, z1, 3, 7, n0, n1, mod)
                        formal = min(vp(v, p, prec) for v in mm)
                        require(
                            value == formal,
                            'large-t deformation preserves common moment valuation',
                        )
                        exactlarge += 1
                    if value and len(examples) < 8:
                        examples.append([p, ell, N, t, s, value, bound])
    require(
        (tested, positive, exactlarge) == (714, 581, 204),
        'retained finite local domain',
    )
    emit(
        stage='local_tests',
        checked=tested,
        positive=positive,
        large_t_checks=exactlarge,
        examples=examples,
    )


def global_test(h, a):
    m = 18 * h // 5
    D = h // 6
    N = 2 * h - 2 * D - 1
    rows = source_basis(m + D, m + D + 1, m + h, m + h, a)
    As = [x[0] for x in rows]
    den = math.lcm(*(int(c.q) for A in As for c in coords(A)))
    M = fmpz_mat(
        [
            [int(c * den) for c in coords(mul(monomial(j), A))]
            for A in As
            for j in range(20)
        ]
    )
    H = M.hnf()
    B = fmpz_mat([[H[i, j] for j in range(20)] for i in range(20)])
    I = abs(int(B.det()))
    away = I
    for p in set([2, a, 5]):
        while away % p == 0:
            away //= p
    G0 = G1 = 1
    for ell in range(1, N + 1):
        G0 *= math.gcd(a ** (9 * ell) - 1, 2 ** (117 * ell) - 1) ** (N // ell)
        G1 *= math.gcd(a ** (15 * ell) - 1, 2 ** (39 * ell) - 1) ** (N // ell)
    bound = math.factorial(N) ** 20 * (G0 * G1) ** 80
    require(
        bound % away == 0,
        'actual common-A ideal divides the full rational gcd envelope away 2a5',
    )
    emit(
        stage='global_test',
        h=h,
        a=a,
        N=N,
        common_A_away=str(away),
        away_log=log2int(away),
        bound_log=log2int(bound),
    )


def controls():
    from util.asymmetric_windows import forms

    plus = forms(6, 21, 0, 3, 1)
    minus = forms(6, 21, 0, 3, -1)
    require(
        plus[0] == minus[0] and plus[2] == minus[2] and plus[1] == -minus[1],
        'offset reflection preserves A and both B components and reverses C',
    )
    for a, eta, d, g, M in [(3, -1, 2, 1, 1), (5, 1, 2, 3, 1)]:
        require((2**d * M - eta) % (a - 2) == 0, 'integer cyclic chart')
        values = [fmpq(2**d * M)]
        for _ in range(60):
            values.append((fmpq(a, 2) ** d * values[-1] + eta * (2**g - 1)) / 2**g)
        require(values == [fmpq(4)] * 61, 'cyclic reset bank remains exact')
        for n in range(2, 6):
            require(
                fmpq_mat(
                    [[values[i + 10 * j] for j in range(n)] for i in range(n)]
                ).det()
                == 0,
                'cyclic root retained by the minor construction',
            )
    emit(
        stage='controls',
        sign_reflection=True,
        cyclic_charts=[[3, -1, 2, 1, 1], [5, 1, 2, 3, 1]],
    )
