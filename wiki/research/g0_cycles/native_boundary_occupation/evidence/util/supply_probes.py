"""Exact first tests: bounded-window boundary forcing and affine-mean recovery.
The CRT fixtures are finite ordinary prefixes, never hypothetical unit cycles.
"""

from paths import output_path
from fractions import Fraction as F
import json
from nb import P, core

S = {1, 5, 7, 11, 13, 19, 23, 31, 35, 43, 83, 137}


def prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def avoid(H):
    x = 0
    mod = 2**H
    p = 137
    witnesses = []
    for j in range(H + 1):
        for a in P:
            p += 1
            while not prime(p):
                p += 1
            residue = -(2**j) * a % p
            k = (residue - x) * pow(mod, -1, p) % p
            x += mod * k
            mod *= p
            witnesses.append((j, a, p))
    x += mod
    X = [x // 2**j for j in range(H + 1)]
    if not min(X) > 304641:
        raise ArithmeticError('Failed exact obligation: min(X) > 304641')
    if not all((X[j] % 2 == 0 and X[j] // 2 == X[j + 1] for j in range(H))):
        raise ArithmeticError(
            'Failed exact obligation: all((X[j] % 2 == 0 and X[j] // 2 == X[j + 1] for j in range(H)))'
        )
    for j, a, p in witnesses:
        if not ((X[j] + a) % p == 0 and p > 137):
            raise ArithmeticError(
                'Failed exact obligation: (X[j] + a) % p == 0 and p > 137'
            )
        if not core(X[j] + a) not in S:
            raise ArithmeticError('Failed exact obligation: core(X[j] + a) not in S')
    return dict(length=H, start=x, bits=x.bit_length(), primes=witnesses)


def large_mean(r):
    u = 2**r - 1
    x = 2 * u
    C = 2 ** (2 * r + 1)
    A = 2**r
    B = 2 ** (r + 1) + 1
    G = C - A - B
    if not (min(A, B, G) > 0 and x % 2 == 0 and (x // 2 == u)):
        raise ArithmeticError(
            'Failed exact obligation: min(A, B, G) > 0 and x % 2 == 0 and (x // 2 == u)'
        )
    if not F(A * x + B * u - G, C) == 1:
        raise ArithmeticError('Failed exact obligation: F(A * x + B * u - G, C) == 1')
    rho = F(2 * A + B, 2 * C)
    intercept = F(-G, C)
    if not rho * x + intercept == 1:
        raise ArithmeticError('Failed exact obligation: rho * x + intercept == 1')
    fixed = intercept / (1 - rho)
    if not -1 < fixed < 0:
        raise ArithmeticError('Failed exact obligation: -1 < fixed < 0')
    reps = [(a, b) for a in P for b in P if rho * a - b == intercept]
    if not not reps:
        raise ArithmeticError('Failed exact obligation: not reps')
    return dict(
        r=r,
        x=x,
        next_input=u,
        weights=[A, B, G],
        total=C,
        rho=str(rho),
        fixed_point=str(fixed),
    )


if __name__ == '__main__':
    rs = dict(
        avoidance=[avoid(H) for H in (8, 32)],
        means=[large_mean(r) for r in (20, 60, 200)],
    )
    for r in rs['avoidance']:
        print('boundary-free finite unit prefix', r['length'], 'start bits', r['bits'])
    for r in rs['means']:
        print(
            'unit mean r',
            r['r'],
            'two source rows exceed floor',
            r['next_input'] > 304641,
            'terminal output 1',
        )
    with open(output_path(__file__), 'w') as f:
        json.dump(rs, f, indent=2)
