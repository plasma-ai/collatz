"""Exact Rudin value certificates and complete original affine prices.

The retained polynomial rows replace the discovery search. All finite
checks use exact integers/Fractions and remain active under python -O.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod
from pathlib import Path

import flint

from .checks import require

ASSETS = Path(__file__).resolve().parent.parent / 'assets'


def v2(x):
    x = F(x)
    if not x:
        return None
    return ((x.numerator & -x.numerator).bit_length() - 1) - (
        (x.denominator & -x.denominator).bit_length() - 1
    )


def load_certificates():
    return json.loads((ASSETS / 'rudin_value_certificates.json').read_text())


def series(degree, count):
    r = [(-1) ** ((i & (i >> 1)).bit_count()) for i in range(count)]
    s = [(-1) ** i * x for i, x in enumerate(r)]
    functions = [[1] + [0] * (count - 1), r, s]
    if degree == 2:
        for left, right in [(r, r), (r, s), (s, s)]:
            functions.append(
                [
                    sum(left[j] * right[i - j] for j in range(i + 1))
                    for i in range(count)
                ]
            )
    return functions


def certificate_checks():
    certificates = load_certificates()
    specifications = [
        ('linear', 1, 11, 9, 560, 16, [3, 3, 5]),
        ('quadratic', 2, 48, 42, 149614943796412416, -1063157760, [8] * 6),
    ]
    for key, degree, order, eta, constant, scalar, expected_degrees in specifications:
        cert = certificates[key]
        rows = cert['rows']
        size = 3 if degree == 1 else 6
        require(
            len(rows) == size and all(len(row) == size for row in rows),
            'Rudin certificate dimensions',
            key,
        )
        require(
            all(isinstance(x, int) for row in rows for poly in row for x in poly),
            'Rudin integral certificate coefficients',
            key,
        )
        degrees = [max(len(poly) - 1 for poly in row) for row in rows]
        norms = [sum(abs(x) for poly in row for x in poly) for row in rows]
        require(degrees == expected_degrees, 'Rudin certificate degrees', key)
        require(norms == cert['norms'], 'Rudin certificate full norms', key)
        require(
            prod(sorted(norms)[1:]) == constant,
            'Rudin worst complementary row norm product',
            key,
        )
        require(
            eta == degree + sum(degrees) - min(degrees),
            'Rudin complete transfer degree',
            key,
        )
        require(
            (cert['degree'], cert['order'], cert['eta'], cert['constant'])
            == (degree, order, eta, constant),
            'Rudin certificate parameters',
            key,
        )
        funcs = series(degree, order + 3)
        for row in rows:
            for k in range(order):
                coefficient = sum(
                    x * funcs[i][k - j]
                    for i, poly in enumerate(row)
                    for j, x in enumerate(poly)
                    if j <= k
                )
                require(
                    coefficient == 0,
                    'Rudin residual coefficient cancellation',
                    (key, k),
                )
        if degree == 1:
            first_orders = []
            for row in rows:
                coefficients = [
                    sum(
                        x * funcs[i][k - j]
                        for i, poly in enumerate(row)
                        for j, x in enumerate(poly)
                        if j <= k
                    )
                    for k in range(order, order + 3)
                ]
                first_orders.append(
                    next((order + j for j, c in enumerate(coefficients) if c), None)
                )
            require(
                first_orders == [12, 11, 12] == cert['row_orders'],
                'Rudin common-factor-reduced exact contacts',
            )
        require(sum(degrees) == order, 'Rudin determinant degree bound', key)
        # F_0=1 and these residual cancellations imply z^order divides det Q.
        # Thus the degree bound and this nonzero constant prove det Q=scalar*z^order.
        for z in [1, -2, -1, 2, 3]:
            mat = flint.fmpz_mat(
                [
                    [sum(x * z**j for j, x in enumerate(poly)) for poly in row]
                    for row in rows
                ]
            )
            require(
                int(mat.det()) == scalar * z**order,
                'Rudin determinant specialization',
                (key, z),
            )
        require(
            scalar == cert['determinant_scalar'] and scalar != 0,
            'Rudin nonzero determinant scalar',
            key,
        )
        for q, p in [(128, 243), (8, 9), (2048, 2187)]:
            require(q**order > p**eta, 'Rudin positive paid threshold', (key, q, p))
        require(2**order < 3**eta, 'Rudin 3/2 price control', key)
    return certificates


def padic_values(q, p, K):
    a = v2(q)
    terms = K // a + 3
    mod = 1 << K
    beta = q * pow(p, -1, mod) % mod
    R = S = 0
    power = 1
    for i in range(terms):
        r = (-1) ** (i & i >> 1).bit_count()
        R = (R + r * power) % mod
        S = (S + (-1) ** i * r * power) % mod
        power = power * beta % mod
    require(power == 0, 'Rudin value obligation 1')
    return (R, S)


def first_scale(q, p, w, eta, C, H, degree):
    t = 1
    while q ** (w * t) * (p - q) ** degree <= C * H * p ** (eta * t):
        t *= 2
    return t


def value_tests(cert):
    counts = 0
    maxval = 0
    for q, p in [(128, 243), (8, 9), (2048, 2187)]:
        for b in [
            (1, 0, 0),
            (0, 1, 0),
            (0, 0, 1),
            (1, -1, 0),
            (2, 3, -5),
            (2**20 + 1, 3**10, -(5**8)),
        ]:
            H = sum(map(abs, b))
            t = first_scale(q, p, 11, 9, 560, H, 1)
            bound = 11 * v2(q) * t
            R, S = padic_values(q, p, bound + 1)
            z = (b[0] + b[1] * R + b[2] * S) % (1 << bound + 1)
            require(z and v2(z) < bound, 'Rudin value obligation 2')
            counts += 1
            maxval = max(maxval, v2(z))
        for b in [
            (1, 0, 0, -1, 0, 0),
            (2, 0, 0, -1, 0, -1),
            (-1, 0, 0, 0, 1, 0),
            (1, 2, 3, 4, 5, 6),
            (2**20 + 1, 3**10, -(5**8), 7**5, -(11**4), 13**3),
        ]:
            H = sum(map(abs, b))
            t = first_scale(q, p, 48, 42, cert['constant'], H, 2)
            bound = 48 * v2(q) * t
            R, S = padic_values(q, p, bound + 1)
            mod = 1 << bound + 1
            mon = [1, R, S, R * R, R * S, S * S]
            z = sum((c * x for c, x in zip(b, mon))) % mod
            require(z and v2(z) < bound, 'Rudin value obligation 3')
            counts += 1
            maxval = max(maxval, v2(z))
    return dict(tests=counts, max_valuation=maxval)


def source_tests():
    results = []
    for q, p, Delta, A, B in [
        (128, 243, 36, 115, 251),
        (8, 9, 2, 1, 5),
        (2048, 2187, 128, 139, 2363),
    ]:
        for length in [4, 8, 12, 24, 48]:
            r = [(-1) ** (i & i >> 1).bit_count() for i in range(length)]
            e = [(1 - x) // 2 for x in r]
            mod = q**length
            T = sum((e[i] * p ** (length - 1 - i) * q**i for i in range(length)))
            inv = pow(p**length * A, -1, mod)
            x = (-(p**length) * B - Delta * (p - q) * T) * inv % mod
            if x == 0:
                x = mod
            y = F(A * x + B, Delta)
            for bit in e:
                y = F(p * y + (p - q) * bit, q)
            require((Delta * y).denominator == 1 and y > 0, 'Rudin value obligation 4')
            b0 = -p * (2 * A * x + 2 * B + Delta)
            b1 = Delta * (p - q)
            content = gcd(b0, b1)
            primitive = (b0 // content, b1 // content, 0)
            K = v2(q) * length + 2
            R, _S = padic_values(q, p, K + max(0, v2(content)) + 8)
            z = b0 + b1 * R
            require(z % (1 << v2(q) * length + 1) == 0, 'Rudin value obligation 5')
            H = sum(map(abs, primitive))
            t = first_scale(q, p, 11, 9, 560, H, 1)
            require(
                v2(q) * length + 1 - v2(content) < 11 * v2(q) * t,
                'Rudin value obligation 6',
            )
            results.append(
                dict(
                    q=q,
                    p=p,
                    length=length,
                    source=str(x),
                    Delta=Delta,
                    A=A,
                    B=B,
                    content=content,
                    primitive_height=H.bit_length(),
                    K=v2(q) * length + 1 - v2(content),
                    bound=11 * v2(q) * t,
                    endpoint_numerator=str((Delta * y).numerator),
                )
            )
    return results


def affine_forms(cases):
    basis = load_certificates()['linear']

    def mul(A, B):
        return [
            [sum((x * y for x, y in zip(row, col))) for col in zip(*B)] for row in A
        ]

    def det(A):
        x = flint.fmpq_mat(
            [[flint.fmpq(v.numerator, v.denominator) for v in row] for row in A]
        ).det()
        return F(int(x.p), int(x.q))

    out = []
    for case in cases:
        q, p = (case['q'], case['p'])
        N = case['length']
        x = int(case['source'])
        Delta, A, B = (case['Delta'], case['A'], case['B'])
        beta = F(q, p)
        t = 1
        T = [[F(int(i == j)) for j in range(3)] for i in range(3)]
        while 11 * t <= N:
            rows = [
                [
                    sum((F(c) * beta ** (t * j) for j, c in enumerate(poly)))
                    for poly in row
                ]
                for row in basis['rows']
            ]
            h0 = mul([[F(-p * (2 * B + Delta)), F(Delta * (p - q)), F(0)]], T)[0]
            h1 = mul([[F(-2 * p * A), F(0), F(0)]], T)[0]
            H = abs(-p * (2 * A * x + 2 * B + Delta)) + Delta * (p - q)
            useful = 0
            for i, j in combinations(range(3), 2):
                D = t - 1 + (basis['degrees'][i] + basis['degrees'][j]) * t
                aa = det([h1, rows[i], rows[j]]) * p**D
                bb = det([h0, rows[i], rows[j]]) * p**D
                require(
                    aa.denominator == bb.denominator == 1, 'Rudin value obligation 7'
                )
                aa, bb = (int(aa), int(bb))
                g = gcd(aa, bb)
                if not g:
                    continue
                raw = aa * x + bb
                ap, bp = (aa // g, bb // g)
                val = ap * x + bp
                require(
                    abs(raw) * (p - q) <= 560 * H * p ** (9 * t),
                    'Rudin value obligation 8',
                )
                require(
                    abs(raw) <= 1120 * (abs(A * x + B) + Delta) * p ** (9 * t),
                    'Rudin exact original-chart norm price',
                )
                K = 11 * v2(q) * t - v2(g)
                require(raw % (1 << 11 * v2(q) * t) == 0, 'Rudin value obligation 9')
                if val:
                    useful += 1
                    require(v2(val) >= K, 'Rudin value obligation 10')
                    if K >= 0:
                        require(abs(val) >= 1 << K, 'Rudin value obligation 11')
                out.append(
                    dict(
                        q=q,
                        p=p,
                        length=N,
                        t=t,
                        pair=[i, j],
                        original=str(x),
                        a=str(ap),
                        b=str(bp),
                        content=str(g),
                        K=K,
                        nonzero=bool(val),
                        valuation=v2(val),
                    )
                )
            require(useful, 'Rudin value obligation 12')
            z = beta**t
            T = mul(T, [[F(1), F(0), F(0)], [F(0), F(1), z], [F(0), F(1), -z]])
            t *= 2
    return out


def run():
    certificates = certificate_checks()
    values = value_tests(certificates['quadratic'])
    sources = source_tests()
    forms = affine_forms(sources)
    require(
        values['tests'] == 33 and len(sources) == 15 and len(forms) == 54,
        'Rudin finite domains complete',
    )
    return {
        'certificates': 2,
        'value_tests': values,
        'source_cases': sources,
        'primitive_affine_forms': forms,
    }
