"""Coupled actual-source Schur block: exact coprimality, lift and metric checks."""
from __future__ import annotations

import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

from flint import fmpq_poly

from .checks import require
from .separated_replay import fq, pc, pol

sys.set_int_max_str_digits(0)
AA = 7 * 2**28
BB = 51 * 3**15
M = lambda k: (AA * 32**k - BB * 27**k) // 5
v = F(2, 3**7)
X = fmpq_poly([0, 1])


def norm(p):
    return max([abs(F(str(p[i]))) for i in range(p.degree() + 1)] or [F(0)])


def mono(p):
    return sum((bool(p[i]) for i in range(p.degree() + 1))) == 1


def replay():
    require(
        AA % 59 == 26 and BB % 59 == 29,
        'Exact obligation: AA % 59 == 26 and BB % 59 == 29',
    )
    require(
        M(2) ** 2 >= 2**76 and (AA * 32**2) ** 2 < 25 * 2**77,
        'Exact obligation: M(2) ** 2 >= 2 ** 76 and (AA * 32 ** 2) ** 2 < 25 * 2 ** 77',
    )
    require(
        F(2048, 2187) < F(63, 64) ** 2,
        'Exact obligation: F(2048, 2187) < F(63, 64) ** 2',
    )
    C0 = F(192 * AA * 32**4, 25 * BB * 59**2)
    C2 = F(192 * AA * 32**2, 25 * BB * 59**2) / v
    require(max(C0, C2) < 8192, 'Exact obligation: max(C0, C2) < 8192')
    print('norm constants', str(C0), str(C2), 'both <8192', flush=True)
    poles = []
    for k in range(1, 130, 2):
        a = M(k) * M(k + 4)
        b = M(k + 2) ** 2
        G = fmpq_poly([-b, 0, 0, 0, a])
        require(
            math.gcd(a, b) == 1 and a < b,
            'Exact obligation: math.gcd(a, b) == 1 and a < b',
        )
        require(
            max(a, b).bit_length() == 10 * k + 77,
            'Exact obligation: max(a, b).bit_length() == 10 * k + 77',
        )
        require(
            b - a == AA * BB * (32 * 27) ** k * 59**2,
            'Exact obligation: b - a == AA * BB * (32 * 27) ** k * 59 ** 2',
        )
        W = pc.r ** pc.tape(k, 'thue') / 3 ** (3 * k + 15)
        g0 = pc.h(k + 1, 'actual') / pc.z ** (k + 1) / W * M(k + 2)
        g2 = pc.h(k + 3, 'actual') / pc.z ** (k + 3) / (W * v) * M(k)
        obstruction = fmpq_poly([fq(g0), 0, fq(-g2)])
        require(
            G.gcd(obstruction).degree() == 0,
            'Exact obligation: G.gcd(obstruction).degree() == 0',
        )
        poles.append(
            dict(
                k=k,
                primitive_bits=10 * k + 77,
                denominator_gap_bits=(b - a).bit_length(),
            )
        )
    print('65 exact primitive poles and coprime elimination multipliers', flush=True)
    k = 9
    d = 6
    D = 14
    W = pc.r ** pc.tape(k, 'thue') / 3 ** (3 * k + 15)
    w = lambda j: pc.h(k + j, 'actual') / pc.z ** (k + j)
    a = M(k) * M(k + 4)
    b = M(k + 2) ** 2
    G = fmpq_poly([-b, 0, 0, 0, a])
    free = [1, 3, 4, 5, 6]
    remaining = [1, 3]
    A0 = [pol(w(j) / W) for j in free]
    A2 = [pol(w(2 + j) / (W * v)) * X ** (2 * j) for j in free]
    N0 = [-(M(k + 4) * X**4) * a0 + M(k + 2) * a2 for a0, a2 in zip(A0, A2)]
    N2 = [M(k + 2) * a0 - M(k) * a2 for a0, a2 in zip(A0, A2)]
    S = []
    for t in remaining:
        c0 = pol(w(t))
        c2 = pol(w(t + 2) / v) * X ** (2 * t)
        S.append(
            [
                c0 * n0 + c2 * n2 + G * pol(w(t + j)) * X ** (t * j)
                for j, n0, n2 in zip(free, N0, N2)
            ]
        )
    num = S[0][0] * S[1][1]
    den = S[0][1] * S[1][0]
    gg = num.gcd(den)
    num = num // gg
    den = den // gg
    require(
        not mono(num) and (not mono(den)),
        'Exact obligation: not mono(num) and (not mono(den))',
    )
    print(
        'nonmonomial reduced cross-ratio',
        num.degree(),
        den.degree(),
        'terms',
        sum((bool(x) for x in num.coeffs())),
        sum((bool(x) for x in den.coeffs())),
        flush=True,
    )
    data = json.loads(
        (
            Path(__file__).resolve().parents[1]
            / 'assets/recurrent_feature_actual_4_6_9_14.json'
        ).read_text()
    )
    require(len(data['rows']) == 17, "Exact obligation: len(data['rows']) == 17")
    checks = []
    for rec in data['rows']:
        row = list(map(int, rec['coefficients']))
        P = [fmpq_poly(row[j * (D + 1) : (j + 1) * (D + 1)]) for j in range(d + 1)]
        Y = [P[j] for j in free]
        ns0 = sum((a * y for a, y in zip(N0, Y)), pol(0))
        ns2 = sum((a * y for a, y in zip(N2, Y)), pol(0))
        require(
            ns0 == G * P[0] and ns2 == G * P[2] * fq(v),
            'Exact obligation: ns0 == G * P[0] and ns2 == G * P[2] * fq(v)',
        )
        require(
            all((not sum((a * y for a, y in zip(sr, Y)), pol(0)) for sr in S)),
            'Exact obligation: all((not sum((a * y for a, y in zip(sr, Y)), pol(0)) for sr in S))',
        )
        H = max((norm(y) for y in Y))
        require(
            max(norm(P[0]), norm(P[2])) <= 8192 * pc.rho**k * H,
            'Exact obligation: max(norm(P[0]), norm(P[2])) <= 8192 * pc.rho ** k * H',
        )
        require(
            norm(P[0]) <= norm(ns0) / (b - a),
            'Exact obligation: norm(P[0]) <= norm(ns0) / (b - a)',
        )
        require(
            norm(P[2]) * v <= norm(ns2) / (b - a),
            'Exact obligation: norm(P[2]) * v <= norm(ns2) / (b - a)',
        )
        checks.append(
            dict(
                free_bits=H.numerator.bit_length(),
                whole_bits=max((norm(p) for p in P)).numerator.bit_length(),
                numerator0_bits=norm(ns0).numerator.bit_length(),
                K=rec['K'],
                H=rec['H'],
                margin=rec['margin'],
            )
        )
    report = dict(
        poles=poles,
        constants=[str(C0), str(C2)],
        cross_ratio_numerator=[str(x) for x in num.coeffs()],
        cross_ratio_denominator=[str(x) for x in den.coeffs()],
        checks=checks,
        reduced_rows=[[[str(x) for x in p.coeffs()] for p in row] for row in S],
        free_columns=free,
    )
    saved = json.loads(
        (
            Path(__file__).resolve().parents[1] / 'assets/recurrent_schur.json'
        ).read_text()
    )
    require(report == saved, 'complete coupled Schur block and cross-ratio')
    print(
        '17 complete original relations lift exactly; unchanged full primitive pairs; free/pivot norm bound passes',
        flush=True,
    )
    return {'primitive_poles': 65, 'full_lifts': 17}
