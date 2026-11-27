"""Compress maximal minors to degree one using the exact homogeneous kernel."""

import json
import time
from math import gcd, lcm
from flint import fmpq, fmpq_mat, fmpq_poly, fmpz
from .core import sequence
from .core import bank as fastbank


def measure(n, a=3, eta=1):
    start = time.monotonic()
    A, B = sequence(a, eta, 10, 21 * n)
    nu = fmpq(a**10, 2**13)
    am = [[nu ** (i * j) for j in range(2 * n)] for i in range(n)]
    bm = [
        [am[i][j] * B[i + 10 * j] / A[i + 10 * j] for j in range(2 * n)]
        for i in range(n)
    ]
    F = fmpq_poly([1])
    for i in range(n):
        F *= fmpq_poly([-(nu**i), 1])
    D = [
        [sum((F[t] * bm[i][j + t] for t in range(n + 1))) for j in range(n - 1)]
        for i in range(n)
    ]
    for i in range(n):
        if not sum((F[t] * am[i][t] for t in range(n + 1))) == 0:
            raise ValueError(
                'Exact evidence obligation failed: sum((F[t] * am[i][t] for t in range(n + 1))) == 0'
            )
    candidates = []
    for j in (0, n - 1, n, 2 * n - 1):
        linear = fmpq_mat([D[i] + [am[i][j]] for i in range(n)]).det()
        constant = fmpq_mat([D[i] + [bm[i][j]] for i in range(n)]).det()
        if linear == 0:
            candidates.append(
                dict(column=j, linear_zero=True, constant_zero=constant == 0)
            )
            continue
        den = lcm(int(linear.denominator), int(constant.denominator))
        p = [int(constant * den), int(linear * den)]
        content = gcd(*p)
        p = [x // content for x in p]
        H = sum((abs(x) for x in p)).bit_length()
        precision = max(128, H + 128)
        while True:
            modulus = fmpz(1) << precision
            rho = fmpz(fastbank(a, eta, 10, precision))
            value = (fmpz(p[1]) * rho + p[0]) % modulus
            if value:
                vv = int(value)
                V = (vv & -vv).bit_length() - 1
                break
            precision *= 2
            if not precision < 1 << 22:
                raise ValueError(
                    'Exact evidence obligation failed: precision < 1 << 22'
                )
        candidates.append(dict(column=j, V=V, H=H, margin=V - H))
    result = dict(
        n=n,
        a=a,
        eta=eta,
        candidates=candidates,
        seconds=round(time.monotonic() - start, 3),
    )
    print(json.dumps(result), flush=True)
    return result
