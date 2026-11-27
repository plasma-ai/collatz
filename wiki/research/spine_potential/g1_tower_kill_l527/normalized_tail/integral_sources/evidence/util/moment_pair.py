"""Explicit two-generator moment normal form for the h=1 rank-two kernel."""

from checks import require
import argparse
import json
import sys
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path
from flint import fmpq, fmpq_poly


def ck(ok, msg):
    require(ok, msg)


def v2(x):
    if isinstance(x, F):
        return v2(x.numerator) - v2(x.denominator)
    x = abs(int(x))
    return (x & -x).bit_length() - 1 if x else 10**8


def term(j):
    return 2**j * F(3, 2) ** (-(j * j + 5 * j) // 2)


def run(n):
    q = F(3, 2)
    R = fmpq_poly([1])
    for k in range(n, 2 * n - 1):
        root = q**k
        R *= fmpq_poly([fmpq(-root.numerator, root.denominator), 1])
    qs = []
    for S in (R, R * fmpq_poly([0, 1])):
        Q = [
            F(int(x.numerator), int(x.denominator)) * 2**j * q ** (j * (j - 5) // 2)
            for j, x in enumerate(S)
        ]
        P = [
            sum((Q[j] * term(k - j) for j in range(min(len(Q), k + 1))))
            for k in range(n)
        ]
        for k in range(n, 2 * n - 1):
            ck(
                not sum((Q[j] * term(k - j) for j in range(len(Q)))),
                'all rank-two moment equations',
            )
        den = lcm(*(x.denominator for x in P + Q))
        z = [int(x * den) for x in P + Q]
        g = gcd(*z)
        P = [int(x * den) // g for x in P]
        Q = [int(x * den) // g for x in Q]
        a, b = (sum(P), 9 * sum(Q))
        content = gcd(a, b)
        k0 = 2 * n - 1
        e = v2(term(k0)) - S.degree() * k0 + v2(F(den, g))
        V = e - v2(content)
        cost = sum(map(abs, P)) + 9 * sum(map(abs, Q))
        qs.append(
            dict(
                A=P,
                B=Q,
                image=[a // content, b // content],
                V=V,
                cost_bits=(cost // content).bit_length(),
                margin=round(V - log2(cost) + log2(content), 6),
                image_margin=round(V - log2(abs(a) + abs(b)) + log2(content), 6),
                content=str(content),
            )
        )
    a, b = qs[0]['image']
    c, d = qs[1]['image']
    ck(a * d - b * c != 0, 'independent evaluated explicit generators')
    return dict(n=n, rows=qs, pair_margin=min((x['margin'] for x in qs)))
