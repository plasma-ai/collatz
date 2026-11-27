"""Jet-sensitive transport from periodic Thue approximations to the true word."""

from __future__ import annotations

import json
from math import comb

from flint import fmpz_poly as Poly

from .checks import require
from .determinant import det_bareiss, tape_p


def valuation(x):
    return (abs(x) & -abs(x)).bit_length() - 1 if x else None


def value(kind, cap, d=6):
    modulus = 1 << cap
    inverse = pow(3, -1, modulus)
    indices = tape_p(kind, d, 2 * int(cap**0.5) + 100)
    out = 0
    for j, p in enumerate(indices):
        if j + p >= cap:
            return out
        out = (out + (1 << j + p) * pow(inverse, p, modulus)) % modulus
    raise AssertionError('insufficient source')


def evaluate(P, x, cap):
    modulus = 1 << cap
    out = 0
    for c in reversed(P.coeffs()):
        out = (out * x + int(c)) % modulus
    return out


def run(period, n, h):
    kind = f'per{period}'
    J = (h + 1) * (n - 1)
    p = tape_p(kind, 6, J + 2)
    ws = [
        Poly(
            [
                -sum(((1 << l + p[l]) * 3 ** (p[t] - p[l]) for l in range(t + 1))),
                3 ** p[t],
            ]
        )
        for t in range(J + 1)
    ]
    rows = []
    for i in range(n):
        pm = p[i + h * (n - 1)]
        rows.append([ws[i + h * j] * (1 << pm - p[i + h * j]) for j in range(n)])
    D = det_bareiss(rows)
    common = D.content()
    require('transport: common', common)
    P = Poly([c // common for c in D.coeffs()])
    H = int(sum((abs(int(c)) for c in P.coeffs()))).bit_length()
    cap = 4 * H + 100
    true = value('thue', cap)
    periodic = value(kind, cap)
    vt = valuation(evaluate(P, true, cap))
    vp = valuation(evaluate(P, periodic, cap))
    E = valuation((true - periodic) % (1 << cap))
    require(
        'transport: vt is not None and vp is not None and (E is not None)',
        vt is not None and vp is not None and (E is not None),
    )
    derivative = P.derivative()
    jet1 = valuation(evaluate(derivative, periodic, cap))
    jets = []
    for k in range(P.degree() + 1):
        coefficient = sum(
            (
                int(P[j]) * comb(j, k) * pow(periodic, j - k, 1 << cap)
                for j in range(k, P.degree() + 1)
            )
        ) % (1 << cap)
        jets.append(valuation(coefficient))
    terms = [j + k * E if j is not None else cap for k, j in enumerate(jets)]
    winner = min(range(len(terms)), key=terms.__getitem__)
    require(
        'transport: terms.count(terms[winner]) == 1 and terms[winner] == vt',
        terms.count(terms[winner]) == 1 and terms[winner] == vt,
    )
    print(
        json.dumps(
            dict(
                period=period,
                n=n,
                h=h,
                E=E,
                Vperiodic=vp,
                Vtrue=vt,
                H=H,
                margin_periodic=vp - H,
                margin_true=vt - H,
                first_jet=jet1,
                hasse_orders=jets,
                unique_winning_jet=winner,
            )
        ),
        flush=True,
    )
