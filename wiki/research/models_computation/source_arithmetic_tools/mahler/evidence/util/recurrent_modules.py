"""Replay complete coefficient modules, useful flags and coupled Schur lifts.

All inputs are exact retained witnesses. No lattice search or cached inverse is
used; saturation, equations, flags, complete pairs and every refund are checked.
"""
from __future__ import annotations

import json
import math
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat

from . import recurrent_sources as pc
from .checks import require

BASE = Path(__file__).resolve().parents[1] / 'assets'
CASES = [
    ('pure', 4, 6, 9, 14),
    ('thue', 4, 6, 9, 14),
    ('double', 4, 6, 9, 14),
    ('actual', 4, 6, 9, 14),
    ('periodic', 4, 6, 9, 14),
    ('thue', 5, 8, 13, 21),
    ('thue', 6, 9, 14, 31),
]


def equations(n, d, J, D, mode):
    rows = []
    for t in range(n):
        w = [pc.h(J + t + j, mode) / pc.z ** (J + t + j) for j in range(d + 1)]
        den = math.lcm(*(x.denominator for x in w))
        w = [int(x * den) for x in w]
        g = math.gcd(*w)
        w = [x // g for x in w]
        for e in range(D + t * d + 1):
            row = [0] * ((d + 1) * (D + 1))
            for j in range(d + 1):
                ell = e - t * j
                if 0 <= ell <= D:
                    row[j * (D + 1) + ell] = w[j]
            if any(row):
                rows.append(row)
    return fmpz_mat(rows)


def values(row, d, D):
    return [
        sum(F(row[j * (D + 1) + e]) * pc.q**e for e in range(D + 1))
        for j in range(d + 1)
    ]


def pair(row, n, d, J, D, mode, rec):
    P = values(row, d, D)
    lam = [P[j] * pc.z ** (-j) for j in range(d + 1)]
    require(any(P), 'nonzero specialization')
    require(
        all(
            sum(pc.q ** (t * j) * pc.h(J + t + j, mode) * lam[j] for j in range(d + 1))
            == 0
            for t in range(n)
        ),
        'full original cancellation rows',
    )
    heads = [F(0)]
    for k in range(J + d):
        heads.append(heads[-1] + pc.q ** pc.C(k) * pc.h(k, mode))
    mu = [lam[j] * pc.q ** (-pc.C(j) - J * j) for j in range(d + 1)]
    U = sum(mu)
    V = sum(mu[j] * heads[J + j] for j in range(d + 1))
    raw = [27 * U, 35 * U + pc.c * V]
    den = math.lcm(*(x.denominator for x in raw))
    ints = [int(x * den) for x in raw]
    g = math.gcd(*ints)
    require(g != 0, 'nonzero full source pair')
    a, b = [x // g for x in ints]
    require([a, b] == list(map(int, rec['pair'])), 'whole primitive source pair')
    require(
        den == int(rec['denominator']) and g == int(rec['content']),
        'entire individual denominator and content',
    )
    H = max(abs(a), abs(b)).bit_length()
    require(H == rec['H'], 'primitive height bits')
    precision = H + 6000
    res = (a * pc.residue(precision, mode) + b) % (1 << precision)
    K = pc.v2(res) if res else None
    require(
        K == rec['K'] and (K - H if K is not None else None) == rec['margin'],
        'exact source valuation and complete margin',
    )
    keys = {m: pc.v2(P[m]) + pc.tape(J + m, mode) for m in range(n, d + 1) if P[m]}
    lo = min(keys.values())
    arg = [m for m in keys if keys[m] == lo]
    if 'argmin' in rec:
        require(arg == rec['argmin'], 'actual Newton minimum set')
    if 'certificate' in rec:
        require(bool(len(arg) % 2) == rec['certificate'], 'odd minimum certificate')
    if 'odd_pivot' in rec:
        require(
            bool(len(arg) % 2) == rec['odd_pivot'], 'lifted odd minimum certificate'
        )
    if len(arg) % 2:
        require(K is not None, 'certified value is nonzero')


def replay():
    for mode, n, d, J, D in CASES:
        name = f'recurrent_feature_{mode}_{n}_{d}_{J}_{D}'
        data = json.loads((BASE / (name + '.json')).read_text())
        s = data['summary']
        rows = [list(map(int, r['coefficients'])) for r in data['rows']]
        B = fmpz_mat(rows)
        A = equations(n, d, J, D, mode)
        require(
            B.nrows() == s['rank'] and A.rank() + B.nrows() == A.ncols(),
            'complete coefficient kernel dimension',
        )
        require(
            A * B.transpose() == fmpz_mat(A.nrows(), B.nrows()),
            'every coefficient equation',
        )
        SN = B.snf()
        require(
            all(SN[i, i] == 1 for i in range(B.nrows())),
            'saturated integral coefficient module',
        )
        for row, r in zip(rows, data['rows']):
            require(
                max(abs(x).bit_length() for x in row) == r['bits'],
                'retained coefficient norm',
            )
            pair(row, n, d, J, D, mode, r)
        evals = []
        for row, rec in zip(rows, data['rows']):
            vals = [x * pc.z ** (-j) for j, x in enumerate(values(row, d, D))]
            den = math.lcm(*(x.denominator for x in vals))
            evals.append((rec['bits'], [int(x * den) for x in vals]))
        span = []
        span_bits = []
        rank = 0
        for bits, vec in sorted(evals):
            rr = fmpz_mat(span + [vec]).rank()
            if rr > rank:
                span.append(vec)
                span_bits.append(bits)
                rank = rr
        require(
            rank == s['evaluated_rank'] and span_bits == s['selected_span_bits'],
            'exact selected evaluated span',
        )
        cert = [rec for rec in data['rows'] if rec['certificate']]
        require(
            min((rec['bits'] for rec in cert), default=None)
            == s['selected_certificate_bits'],
            'selected useful norm table',
        )
        require(
            max((rec['margin'] for rec in cert), default=None)
            == s['best_certified_margin'],
            'selected useful margin table',
        )
        if mode != 'thue':
            continue
        flag = json.loads((BASE / (name + '_flag.json')).read_text())
        Y = []
        for row in rows:
            P = values(row, d, D)
            vals = [
                6561**D * P[m] * 2 ** (pc.tape(J + m, mode) - pc.tape(J + n, mode))
                for m in range(n, d + 1)
            ]
            require(
                all(x.denominator == 1 for x in vals), 'integral complete flag image'
            )
            Y.append(list(map(int, vals)))
        s0 = min(pc.v2(x) for y in Y for x in y if x)
        Y = [[x // 2**s0 for x in y] for y in Y]
        index = 0
        levels = []
        while True:
            odd = sum(bool(sum(y) % 2) for y in Y)
            levels.append(dict(grade=s0, odd=odd, index=index))
            if odd:
                break
            require(s0 < 100, 'bounded retained flag replay')
            for j in range(d + 1 - n):
                p = next((i for i, y in enumerate(Y) if y[j] % 2), None)
                if p is None:
                    continue
                for i in range(len(Y)):
                    if i != p and Y[i][j] % 2:
                        Y[i] = [x - y for x, y in zip(Y[i], Y[p])]
                Y[p] = [2 * x for x in Y[p]]
                index += 1
            require(
                all(x % 2 == 0 for y in Y for x in y), 'exact next flag intersection'
            )
            Y = [[x // 2 for x in y] for y in Y]
            s0 += 1
        require(
            levels == flag['summary']['levels'],
            'first useful grade and complete intersection index',
        )
        for r in flag['candidates']:
            row = list(map(int, r['coefficients']))
            require(
                A * fmpz_mat([row]).transpose() == fmpz_mat(A.nrows(), 1),
                'flag witness in whole coefficient kernel',
            )
            require(
                max(abs(x).bit_length() for x in row) == r['bits'],
                'useful coefficient norm',
            )
            pair(row, n, d, J, D, mode, r)
        require(
            min(rec['bits'] for rec in flag['candidates'])
            == flag['summary']['min_selected_bits'],
            'useful flag norm table',
        )
        require(
            max(rec['margin'] for rec in flag['candidates'])
            == flag['summary']['best_margin'],
            'useful flag margin table',
        )
    return {'complete_modules': 7, 'useful_flags': 3}


def schur_lifts():
    source = json.loads((BASE / 'recurrent_schur.json').read_text())
    S = [[[F(x) for x in p] for p in row] for row in source['reduced_rows']]
    free = source['free_columns']
    count = len(free)
    for cap in (8, 10, 14):
        data = json.loads((BASE / f'recurrent_schur_lifts_{cap}.json').read_text())
        rows = []
        eqs = []
        for sr in S:
            degree = max(len(p) - 1 for p in sr)
            for e in range(cap + degree + 1):
                row = [F(0)] * (count * (cap + 1))
                for j, p in enumerate(sr):
                    for ell in range(cap + 1):
                        if 0 <= e - ell < len(p):
                            row[j * (cap + 1) + ell] = p[e - ell]
                if any(row):
                    den = math.lcm(*(x.denominator for x in row))
                    ints = [int(x * den) for x in row]
                    g = math.gcd(*ints)
                    eqs.append([x // g for x in ints])
        for rec in data['records']:
            P = [list(map(int, p)) for p in rec['polynomials']]
            D = max(len(p) - 1 for p in P)
            L = int(rec['lift_denominator'])
            require((2 * 3**21) % L == 0, 'proved whole lift denominator')
            Y = []
            for j in free:
                require(
                    all(x % L == 0 for x in P[j]),
                    'integral free witness recovered from retained lift',
                )
                yy = [x // L for x in P[j]]
                require(len(yy) <= cap + 1, 'free degree cap')
                Y.extend(yy + [0] * (cap + 1 - len(yy)))
            require(
                max(abs(x).bit_length() for x in Y) == rec['free_bits'],
                'free coefficient norm',
            )
            rows.append(Y)
            row = [x for p in P for x in p + [0] * (D + 1 - len(p))]
            require(
                D == rec['degree']
                and max(abs(x).bit_length() for x in row) == rec['coefficient_bits'],
                'whole integral lift degree and norm',
            )
            pair(row, 4, 6, 9, D, 'actual', rec)
        A = fmpz_mat(eqs)
        B = fmpz_mat(rows)
        require(
            A * B.transpose() == fmpz_mat(A.nrows(), B.nrows()),
            'complete reduced Schur relations',
        )
        require(
            A.rank() + B.nrows() == A.ncols() and B.nrows() == data['summary']['rank'],
            'full reduced coefficient kernel',
        )
        SN = B.snf()
        require(
            all(SN[i, i] == 1 for i in range(B.nrows())),
            'saturated free-coordinate lattice',
        )
        summary = data['summary']
        records = data['records']
        require(
            min(r['free_bits'] for r in records) == summary['min_free_bits'],
            'selected free norm table',
        )
        require(
            min(r['coefficient_bits'] for r in records) == summary['min_lifted_bits'],
            'selected whole lift norm table',
        )
        require(
            max(r['degree'] for r in records) == summary['max_lifted_degree'],
            'maximum whole degree table',
        )
        require(
            max(r['margin'] for r in records if r['margin'] is not None)
            == summary['best_margin'],
            'selected complete Schur margin table',
        )
        require(
            sum(r['odd_pivot'] for r in records) == summary['useful_rows'],
            'selected useful-row count',
        )
    return {'complete_schur_modules': 3}
