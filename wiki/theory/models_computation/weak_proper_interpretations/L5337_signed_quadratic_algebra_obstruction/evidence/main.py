"""Exact finite identities and negative controls; no asymptotic proof audit."""

from __future__ import annotations

import json
from collections import deque
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

import sympy as sp

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def mm(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)
    ]


def trans(a):
    return [list(x) for x in zip(*a)]


def trace(a):
    return a[0][0] + a[1][1]


def determinant(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def quadratic_checks():
    ident = [[Q(1), Q(0)], [Q(0), Q(1)]]
    f = [[Q(5, 4), Q(0)], [Q(0), Q(5, 4)]]
    t = [[Q(3, 4), Q(-1)], [Q(1), Q(3, 4)]]
    r2 = Q(25, 16)
    rho = 2 * r2
    checked = 0
    for n in range(10):
        for w in product((0, 1), repeat=n):
            p = ident
            for digit in w:
                p = mm(p, (f, t)[digit])
            norm2 = sum(x * x for row in p for x in row)
            require(
                norm2 == trace(p) ** 2 + (p[0][1] - p[1][0]) ** 2 - 2 * determinant(p),
                'norm2 == trace(p) ** 2 + (p[0][1] - p[1][0]) ** 2 - 2 * determinant(p)',
            )
            require(
                trace(mm(p, t)) == Q(3, 4) * trace(p) + (p[0][1] - p[1][0]),
                'trace(mm(p, t)) == Q(3, 4) * trace(p) + (p[0][1] - p[1][0])',
            )
            require(
                mm(p, trans(p)) == [[r2**n, Q(0)], [Q(0), r2**n]],
                'mm(p, trans(p)) == [[r2 ** n, Q(0)], [Q(0), r2 ** n]]',
            )
            require(
                norm2 / (2 * rho**n) == Q(1, 2**n),
                'norm2 / (2 * rho ** n) == Q(1, 2 ** n)',
            )
            checked += 1
    source = r2
    target = r2**2
    require(source < target, 'source < target')
    p = [[Q(7, 3), Q(-11, 5)], [Q(13, 7), Q(-17, 11)]]
    require(
        sum(x * x for row in p for x in row)
        == trace(p) ** 2 + (p[0][1] - p[1][0]) ** 2 - 2 * determinant(p),
        'sum((x * x for row in p for x in row)) == trace(p) ** 2 + (p[0][1] - p[1][0]) ** 2 - 2 * determinant(p)',
    )
    return {
        'products_checked': checked,
        'rho': str(rho),
        'V': 'I',
        'U': 'I',
        'source': 3,
        'target': 5,
        'source_value': str(source),
        'target_value': str(target),
    }


def modular_algebra(mats):
    prime = 1000003
    d = len(mats[0])

    def modq(x):
        z = Q(x)
        return z.numerator * pow(z.denominator, -1, prime) % prime

    generators = [[[modq(x) for x in row] for row in mat] for mat in mats]
    identity = [[int(i == j) for j in range(d)] for i in range(d)]

    def multiply(a, b):
        return [
            [sum(a[i][k] * b[k][j] for k in range(d)) % prime for j in range(d)]
            for i in range(d)
        ]

    echelon = {}
    words = []
    queue = deque([(identity, '')])
    while queue:
        mat, word = queue.popleft()
        vec = [x for row in mat for x in row]
        for pivot, row in sorted(echelon.items()):
            factor = vec[pivot]
            if factor:
                vec = [(x - factor * y) % prime for x, y in zip(vec, row)]
        pivot = next((i for i, x in enumerate(vec) if x), None)
        if pivot is None:
            continue
        inverse = pow(vec[pivot], -1, prime)
        echelon[pivot] = [x * inverse % prime for x in vec]
        words.append(word)
        if len(words) == d * d:
            break
        for digit, g in enumerate(generators):
            queue.append((multiply(mat, g), word + str(digit)))
    require(len(words) == d * d, 'len(words) == d * d')
    return {'dimension': d, 'prime': prime, 'rank': len(words), 'basis_words': words}


def algebra_checks():
    base = Path(__file__).resolve().parent / 'assets'
    model = json.loads((base / 'model_5317.json').read_text())
    rows = [
        {
            'model': 'L5317 transposed to row convention',
            **modular_algebra([trans(model['F']), trans(model['T'])]),
        }
    ]
    models = json.loads((base / 'models_5325.json').read_text())
    seen = set()
    for i, model in enumerate(models):
        key = json.dumps(model['A'])
        if key in seen:
            continue
        seen.add(key)
        rows.append({'model': f'L5325 asset record {i}', **modular_algebra(model['A'])})
    f = [[Q(0), Q(-1)], [Q(1), Q(0)]]
    t = [[Q(1), Q(0)], [Q(0), Q(0)]]
    tt = mm(t, trans(t))
    fttf = mm(mm(f, tt), trans(f))
    gram = [[tt[i][j] + fttf[i][j] for j in range(2)] for i in range(2)]
    require(
        gram == [[Q(1), Q(0)], [Q(0), Q(1)]], 'gram == [[Q(1), Q(0)], [Q(0), Q(1)]]'
    )
    rows.append(
        {
            'model': 'singular odd-digit observability control',
            **modular_algebra([f, t]),
            'unit_suffix_observability_Gram': 'I',
        }
    )
    return rows


def carries(f, t, bs):
    b0, b1, b2 = bs
    return (
        b0 * f - f * b0,
        b0 * t - f * b1,
        b1 * f - f * b2,
        b1 * t - t * b0,
        b2 * f - t * b1,
        b2 * t - t * b2,
    )


def carry_rank(f, t):
    d = f.rows
    xs = sp.symbols(f'x0:{3 * d * d}')
    bs = [sp.Matrix(d, d, xs[c * d * d : (c + 1) * d * d]) for c in range(3)]
    eqs = [x for mat in carries(f, t, bs) for x in mat]
    coeff, _ = sp.linear_eq_to_matrix(eqs, xs)
    prime = 1000003
    rows = [
        [int(x.p) * pow(int(x.q), -1, prime) % prime for x in row]
        for row in coeff.tolist()
    ]
    rank = 0
    for col in range(len(xs)):
        pivot = next((k for k in range(rank, len(rows)) if rows[k][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = (rows[pivot], rows[rank])
        inv = pow(rows[rank][col], -1, prime)
        rows[rank] = [x * inv % prime for x in rows[rank]]
        for k in range(rank + 1, len(rows)):
            factor = rows[k][col]
            if factor:
                rows[k] = [
                    (a - factor * b) % prime for a, b in zip(rows[k], rows[rank])
                ]
        rank += 1
    require(rank == len(xs), 'rank == len(xs)')
    return {'modular_rank': rank, 'variables': len(xs), 'prime': prime}


def carry_space_checks():
    assets = Path(__file__).resolve().parent / 'assets'
    first = json.loads((assets / 'model_5317.json').read_text())
    families = [
        [
            sp.Matrix([[sp.Rational(x) for x in row] for row in first[d]]).T
            for d in ('F', 'T')
        ]
    ]
    models = json.loads((assets / 'models_5325.json').read_text())
    families += [
        [
            sp.Matrix([[sp.Rational(x) for x in row] for row in a])
            for a in models[i]['A']
        ]
        for i in (0, 2)
    ]
    require(
        [carry_rank(*pair)['modular_rank'] for pair in families] == [12, 48, 48],
        'three retained signed pairs have zero exact carry space',
    )


def run():
    quadratic_checks()
    algebra_checks()
    carry_space_checks()


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        run()
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        ArithmeticError,
        OSError,
    ) as error:
        CHECKER.check('well-formed exact inputs', False, str(error))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
