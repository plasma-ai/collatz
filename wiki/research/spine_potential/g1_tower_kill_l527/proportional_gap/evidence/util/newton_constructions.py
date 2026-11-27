"""Denominator-aware Newton products and two divided-difference repairs.

All forms are in the original bank. Primitive division uses every coefficient.
Dyadic valuations are computed independently from the reset bank series.
Finite negative results do not assert a cofinal upper bound.
"""

from __future__ import annotations

import math

from flint import fmpq, fmpq_poly

from .core import bank, evalmod, sequence, vp
from .exact import require
from .rectangular import primitive_minor


def primitive(p):
    cs = list(p)
    den = math.lcm(*(int(c.q) for c in cs))
    ints = [int(c * den) for c in cs]
    content = math.gcd(*ints)
    if not content:
        return []
    return [c // content for c in ints]


def value(p, rho, precision):
    z = evalmod(p, rho, 1 << precision)
    require(z, 'increase original-bank precision')
    V = vp(z, 2)
    require(precision - 16 > V, 'Exact obligation: V < precision - 16')
    return V


def measure(p, rho, precision):
    co = primitive(p)
    if not co:
        return dict(zero=True)
    H = sum(map(abs, co)).bit_length()
    V = value(co, rho, precision)
    return dict(
        degree=len(co) - 1,
        V=V,
        H=H,
        margin=V - H,
        coefficients_hex=[hex(c) for c in co],
    )


def divided(ps, zs):
    require(len(set(zs)) == len(zs), 'Exact obligation: len(set(zs)) == len(zs)')
    out = fmpq_poly([])
    for j, (p, z) in enumerate(zip(ps, zs)):
        denominator = fmpq(1)
        for k, w in enumerate(zs):
            if j != k:
                denominator *= z - w
        out += p / denominator
    return out


def run(n, a=3, eta=1, wide=False):
    A, B = sequence(a, eta, 10, 40 * n + 50)
    nodes = [-B[10 * j] / A[10 * j] for j in range(n + 2)]
    precision = 800 * n**3 + 30000
    rho = bank(a, eta, 10, precision)
    output = []
    for confluent in (False, True):
        zs = [fmpq(0)] + nodes[:-1] if confluent else nodes
        product = fmpq_poly([1])
        expectedV = 0
        for D in range(1, n + 1):
            z = zs[D - 1]
            factor = fmpq_poly([-z, 1])
            pf = primitive(factor)
            expectedV += value(pf, rho, precision)
            product *= factor
        rec = measure(product, rho, precision)
        require(rec['V'] == expectedV, "Exact obligation: rec['V'] == expectedV")
        rec.update(
            kind='confluent_product' if confluent else 'product', n=n, a=a, eta=eta
        )
        output.append(rec)
    maxR = max(4, n) if wide else 4
    for s in (0, n):
        ps = []
        for j in range(maxR + 1):
            p = primitive_minor(A, B, n, tuple(range(s + j, s + j + n)))
            ps.append(fmpq_poly([fmpq(c, p[-1]) for c in p]))
        xsets = dict(
            sigma=[-B[10 * (s + j)] / A[10 * (s + j)] for j in range(maxR + 1)],
            geometric=[fmpq(a**10, 2**13) ** j for j in range(maxR + 1)],
            root_sum=[p[n - 1] for p in ps],
        )
        for R in sorted(set((1, 2, 3, 4, n))) if wide else range(1, 5):
            for label, zs in xsets.items():
                if len(set(zs[: R + 1])) < R + 1:
                    output.append(
                        dict(kind=label, n=n, a=a, eta=eta, s=s, R=R, degenerate=True)
                    )
                    continue
                rec = measure(divided(ps[: R + 1], zs[: R + 1]), rho, precision)
                rec.update(kind=label, n=n, a=a, eta=eta, s=s, R=R)
                require(
                    rec['degree'] <= n - 1, "Exact obligation: rec['degree'] <= n - 1"
                )
                if label == 'root_sum' and R >= 2:
                    require(
                        rec['degree'] <= n - 2,
                        "Exact obligation: rec['degree'] <= n - 2",
                    )
                output.append(rec)
    return output
