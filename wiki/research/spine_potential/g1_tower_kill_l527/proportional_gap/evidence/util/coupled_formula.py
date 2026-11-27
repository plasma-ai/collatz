"""Determinantal two-grid interpolant as a finite Vandermonde sum."""

from __future__ import annotations

import itertools
import json
import math
import time

from flint import fmpq

from .core import vp
from .exact import require
from .field_descent import ONE, ZERO, inv, monomial, mul, power


def evaluate(P, x):
    v = ZERO
    for p in reversed(P):
        v = mul(v, x) + p
    return v


def run(N, m, a=3):
    start = time.monotonic()
    r = monomial(26, a)
    z = monomial(295, a**11)
    c = fmpq(a, 2)
    xs = [mul(power(r, -k), inv(z)) for k in range(m + 1, m + N + 1)]
    P = [ZERO] * (N + 1)
    for eps in itertools.product((0, 1), repeat=N):
        v = [xs[j] / c ** eps[j] for j in range(N)]
        weight = ONE * (
            (-1) ** sum(eps) * c ** sum((m + j + 11) * eps[j] for j in range(N))
        )
        for j in range(N):
            for i in range(j):
                weight = mul(weight, v[j] - v[i])
        poly = [ONE]
        for x in v:
            nxt = [ZERO] * (len(poly) + 1)
            for i, p in enumerate(poly):
                nxt[i] -= mul(x, p)
                nxt[i + 1] += p
            poly = nxt
        P = [q + mul(weight, p) for p, q in zip(poly, P)]
    require(P[-1], 'Exact obligation: P[-1]')
    for j, x in enumerate(xs):
        k = m + j + 1
        require(
            evaluate(P, x) == evaluate(P, x / c) * c ** (k + 10),
            'Exact obligation: evaluate(P, x) == evaluate(P, x / c) * c ** (k + 10)',
        )
    den = math.lcm(*(int(v.q) for p in P for v in p))
    ints = [int(v * den) for p in P for v in p]
    content = math.gcd(*ints)
    odd = content >> vp(content, 2)
    rest = odd // a ** vp(odd, a)
    H = sum(abs(x // content) for x in ints).bit_length()
    expected = sum((N - j - 1) * (m + j + 12) for j in range(N))
    require(vp(content, a) == expected, 'Exact obligation: vp(content, a) == expected')
    out = dict(
        N=N,
        m=m,
        a=a,
        terms=2**N,
        den_bits=den.bit_length(),
        content_va=vp(content, a),
        content_v2=vp(content, 2),
        other_odd_content_bits=rest.bit_length(),
        primitive_coefficient_bits=H,
        seconds=round(time.monotonic() - start, 2),
    )
    print(json.dumps(out), flush=True)
    return out
