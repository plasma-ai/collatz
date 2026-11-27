"""Exact contact families and full original prices from retained integer inverses."""

import importlib.util
import itertools
import math
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

PATH = (
    Path(__file__).resolve().parents[3]
    / 'L11243_integral_source_zero_division/evidence/util/division.py'
)
SPEC = importlib.util.spec_from_file_location('contact_division', PATH)
division = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(division)
qd = division.qd


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def norm(row):
    return sum(abs(int(x)) for x in row)


def multiply(a, b, lookup):
    row = [0] * len(lookup)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    row[lookup[tuple(sorted((i, j)))]] += x * y
    return row


def matrices(e, j, k=None):
    d = j + 1
    k = 2 * j - 1 if k is None else k
    need(len(e) >= d + k and set(e) <= {0, 1}, 'complete binary contact word')
    monos = list(itertools.combinations_with_replacement(range(d + 1), 2))
    lookup = {m: i for i, m in enumerate(monos)}
    t = 1 + next(i for i, bit in enumerate(e[:d]) if bit)
    linear = []
    for i in range(1, d + 1):
        if i != t:
            row = [0] * (d + 1)
            row[i] = 1
            row[t] -= e[i - 1]
            linear.append(row)
    products = [
        multiply(a, b, lookup) for i, a in enumerate(linear) for b in linear[i:]
    ]
    shifted = [
        multiply(a[1:] + [0], b, lookup)
        for i, a in enumerate(linear)
        for b in linear[i:]
    ]
    ps, zs = fmpz_mat(products), fmpz_mat(shifted)
    c = qd.efficient_contacts(e, ps, monos, k)
    h = fmpz_mat([[e[i + r] for r in range(d)] for i in range(d)])
    b = fmpz_mat(
        [
            [sum(a * e[i + r] for i, a in enumerate(row)) for r in range(j)]
            for row in linear
        ]
    )
    need(abs(int(b.det())) == abs(int(h.det())), 'pivoted Hankel determinant')
    if h.det() and k == 2 * j - 1:
        need(c.rank() == k, 'constant-loss product rank')
    return c, ps, zs, monos, linear, h


def image_invariants(c):
    h = c.transpose().hnf()
    k = c.nrows()
    top = fmpz_mat([[h[i, j] for j in range(k)] for i in range(k)])
    index = int(top.det())
    need(index > 0, 'full image index')
    inverse = fmpq_mat(top).inv()
    scalar = math.lcm(*(int(x.denominator) for row in inverse.tolist() for x in row))
    return index, scalar


def endpoints(e, source, p, q):
    ys = [int(source)]
    need(ys[0] > 0, 'positive ordinary source')
    for bit in e:
        numerator = p * ys[-1] + (p - q) * bit
        need(numerator % q == 0, 'all endpoints belong to the same integer source')
        ys.append(numerator // q)
    need(all(a < b for a, b in zip(ys, ys[1:])), 'strict positive growth')
    return ys


def family(case):
    j, e = case['J'], case['word']
    k, d = 2 * j - 1, j + 1
    c, ps, zs, monos, linear, h = matrices(e, j)
    need(bool(h.det()), 'normal retained block')
    delta = int(case['scalar'])
    a = fmpz_mat([[int(x) for x in row] for row in case['right_inverse']])
    need(a.nrows() == c.ncols() and a.ncols() == k, 'complete inverse shape')
    identity = fmpz_mat([[int(i == j) for j in range(k)] for i in range(k)])
    need(c * a == delta * identity, 'complete integral right inverse')
    index, scalar = image_invariants(c)
    need(
        (index, scalar) == (int(case['image_index']), delta),
        'full index and least scalar',
    )
    sc = fmpz_mat(
        [[0] * c.ncols()] + [[c[i, j] for j in range(c.ncols())] for i in range(k - 1)]
    )
    need(qd.efficient_contacts(e, zs, monos, k) == sc, 'the entire jet shift')
    for row, shifted in zip(ps.tolist(), zs.tolist()):
        old, new = qd.triple(row, monos, e, d), qd.triple(shifted, monos, e, d)
        need(
            all(not x[-1] and [0] + list(x[:-1]) == list(y) for x, y in zip(old, new)),
            'formal z identity',
        )
    ac, asc = a * c, a * sc
    bound = 4 * (
        delta + max(norm(col) for mat in (ac, asc) for col in mat.transpose().tolist())
    )
    rows = [
        list(map(int, row))
        for mat in (delta * ps - ac.transpose() * ps, delta * zs - asc.transpose() * ps)
        for row in mat.tolist()
        if any(row)
    ]
    need(rows and max(map(norm, rows)) <= bound, 'whole coefficient payer')
    need(
        not any(qd.efficient_contacts(e, fmpz_mat(rows), monos, k)),
        'every contact of every family member',
    )
    return rows, monos, linear, bound, max(norm(col) for col in a.transpose().tolist())


def verify(case):
    rows, monos, linear, bound, inverse_norm = family(case)
    j, e, p, q = (case[key] for key in ('J', 'word', 'p', 'q'))
    d, k = j + 1, 2 * j - 1
    ys = endpoints(e, case['source'], p, q)
    need(
        any(sum(a * y for a, y in zip(row, ys)) for row in linear),
        'positive point outside boundary plane',
    )
    values = [sum(a * ys[i] * ys[h] for a, (i, h) in zip(row, monos)) for row in rows]
    need(all(v % q**k == 0 for v in values), 'whole-family endpoint conductor')
    useful = [i for i, value in enumerate(values) if value]
    need(useful, 'whole-family actual-source nonvanishing')
    best = min(useful, key=lambda i: norm(rows[i]))
    result = dict(
        rows=len(rows),
        useful=len(useful),
        max_row_norm=max(map(norm, rows)),
        family_bound=str(bound),
        right_inverse_max_l1=inverse_norm,
        selected_norm=norm(rows[best]),
        selected_value=str(values[best]),
        selected_valuation=qd.alg.valuation(values[best]),
    )
    if p == 243:
        need(q == 128 and ys[0] % 115 == 106 and ys[0] >= 106, 'native coset')
        n = (36 * ys[0] - 251) // 115
        need(
            115 * n == 36 * ys[0] - 251 and n == int(case['original']),
            'unchanged physical original',
        )
        lines = qd.line_coeffs(e, d, 2, monos)
        odds, payers = [], []
        for i, row in enumerate(rows):
            pc = [sum(a * b for a, b in zip(row, line)) for line in lines]
            need(
                sum(a * n**s for s, a in enumerate(pc)) == (36 * q**d) ** 2 * values[i],
                'full original polynomial identity',
            )
            if not any(pc):
                need(values[i] == 0, 'universal zero value')
                continue
            content = math.gcd(*pc)
            primitive = [a // content for a in pc]
            pv = sum(a * n**s for s, a in enumerate(primitive))
            precision = 7 * (k + 2 * d) + 4 - qd.alg.valuation(content)
            need(
                precision <= 0 or pv % (1 << precision) == 0,
                'primitive original conductor',
            )
            odd = content >> qd.alg.valuation(content)
            paid = (
                81 * (ys[0] + 1) ** 2 * p ** (2 * d) * norm(row)
                < q ** (k + 2 * d) * odd
            )
            if values[i]:
                odds.append(odd)
                payers.append(paid)
            if i == best:
                result.update(precision=precision, strict_payer=paid)
        result.update(max_odd_content=str(max(odds)), any_strict_payer=any(payers))
    else:
        need((p, q, ys[0]) == (3, 2, 7), 'unchanged ceiling control')
        need(
            norm(rows[best]) * 64 * 3 ** (2 * d) >= 2 ** (k + 2 * d),
            'necessary fixed-source metric lower bound',
        )
    for key, expected in case.get('reference', {}).items():
        need(result[key] == expected, f'retained mathematical value: {key}')
    return result
