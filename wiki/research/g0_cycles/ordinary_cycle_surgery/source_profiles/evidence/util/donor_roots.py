"""Exact modular polynomial interpolation along donor-cardinality lines."""

from __future__ import annotations

from math import gcd
from . import donor_symmetry as p



def line(name, e, v, scan=False):
    D, G, xs = p.source(e)
    tw, a = p.setup(e)
    p.need(sum(a) == sum(v), "line has constant donor cardinality")
    coefficients = [0]
    prod = [1]
    B = 0
    j = 0
    for i, c in enumerate(e):
        W = 3 ** (len(e) - 1 - i) * (1 << B)
        if len(coefficients) < len(prod):
            coefficients += [0] * (len(prod) - len(coefficients))
        for k, h in enumerate(prod):
            coefficients[k] = (coefficients[k] + W * h) % G
        if c == 2:
            slope = (-(v[j] - a[j]) * pow(2 - a[j], -1, G)) % G
            nxt = [0] * (len(prod) + 1)
            for k, h in enumerate(prod):
                nxt[k] = (nxt[k] + h) % G
                nxt[k + 1] = (nxt[k + 1] + h * slope) % G
            prod = nxt
            j += 1
        B += c
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()

    def ev(x):
        y = 0
        for z in reversed(coefficients):
            y = (y * x + z) % G
        return y

    f = p.target(e, v)
    p.need(ev(0) == 0, "canonical polynomial root")
    p.need(ev(1) == p.rho(f) % G, "target endpoint polynomial")
    derivative = coefficients[1] if len(coefficients) > 1 else 0
    return dict(
        name=name,
        source=list(e),
        G=G,
        donor_source=list(a),
        donor_target=list(v),
        target=list(f),
        coefficients=coefficients,
        degree=len(coefficients) - 1,
        derivative_at_zero=derivative,
        derivative_gcd=gcd(derivative, G),
        target_residue=ev(1),
        roots_mod_G=[x for x in range(G) if ev(x) == 0] if scan else None,
    )


def run(guard, fixtures):
    e = tuple(guard["source"])
    a = p.setup(e)[1]
    rows = [line("guarded_complement", e, tuple(1 - x for x in a), True)]
    e = tuple(fixtures["S2"])
    a = p.setup(e)[1]
    rows.append(line("S2_one_slot_shift", e, a[1:] + a[:1]))
    return dict(rows=rows)
