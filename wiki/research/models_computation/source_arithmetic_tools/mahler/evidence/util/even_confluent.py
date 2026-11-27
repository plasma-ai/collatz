"""Complete confluent kernels, Euler images, and paired-row tail valuations."""

from __future__ import annotations

import json
import math
from fractions import Fraction as F

from flint import fmpz_mat

from .even_common import BASE, X, coeff, demand, det, fq, matrix, pairprice, pc, pol


def confluent(n, d, J):
    A = matrix(n, d, J)
    return [[p * j**s for j, p in enumerate(row)] for row in A for s in range(2)]


def one(n, J):
    d = 2 * n
    A = confluent(n, d, J)
    print('confluent determinant start', n, J, flush=True)
    P = [
        (-1) ** j * det([[row[k] for k in range(d + 1) if k != j] for row in A])
        for j in range(d + 1)
    ]
    common = pol(0)
    for p in P:
        common = common.gcd(p)
    P = [p // common for p in P]
    den = math.lcm(*(v.denominator for p in P for v in coeff(p)))
    P = [p * den for p in P]
    cont = math.gcd(*(int(v) for p in P for v in p.coeffs()))
    P = [p / fq(cont) for p in P]
    EP = [X * p.derivative() for p in P]
    demand(
        all(not sum((a * p for a, p in zip(row, P)), pol(0)) for row in A),
        'all confluent equations',
    )
    demand(
        all(
            not sum((a * p for a, p in zip(row, EP)), pol(0)) for row in matrix(n, d, J)
        ),
        'Euler derivative keeps every original row',
    )
    D = max(p.degree() for p in P)
    demand(n * (n - 1) <= D, 'upper-envelope degree obstruction')
    rows = []
    for name, pp in [('P', P), ('EulerP', EP)]:
        if not any(pp):
            rows.append(dict(name=name, zero=True))
            continue
        rec = pairprice(pp, n, J)
        rec.update(
            name=name,
            degree=max(p.degree() for p in pp),
            coefficient_bits=max(
                abs(int(v)).bit_length() for p in pp for v in p.coeffs()
            ),
            polynomials=[[str(v) for v in p.coeffs()] for p in pp],
        )
        rows.append(rec)
    # Exact paired-row Newton gain for the supported cofactor line.
    vals = [F(str(p(fq(pc.q)))) for p in P]
    base = sum(
        pc.tape(J + 2 * n - t - 2, 'actual') + pc.tape(J + 2 * n - t - 1, 'actual')
        for t in range(n)
    )
    shifted = sum(
        pc.tape(J + 2 * n - t - 1, 'actual') + pc.tape(J + 2 * n - t, 'actual')
        for t in range(n)
    )
    gains = []
    for u in range(n, n + 4):
        R = sum(
            pc.q ** (u * j) * pc.h(J + u + j, 'actual') / pc.z ** (J + u + j) * vals[j]
            for j in range(d + 1)
        )
        expected = 20 * pc.C(n) + pc.tape(J + u, 'actual') + shifted - base
        demand(
            pc.v2(R) - pc.v2(vals[d]) == expected,
            'exact entire confluent residual valuation',
        )
        gains.append(
            dict(
                u=u,
                relative_v2=expected,
                complete_tail_term_v2=10 * pc.C(J + u) + 38 * (J + u) + pc.v2(R),
            )
        )
    demand(
        all(
            a['complete_tail_term_v2'] < b['complete_tail_term_v2']
            for a, b in zip(gains, gains[1:])
        ),
        'strict subsequent tail increments',
    )
    predicted = (
        pc.v2(int(rows[0]['denominator']))
        + 11
        + gains[0]['complete_tail_term_v2']
        - pc.v2(int(rows[0]['content']))
    )
    demand(
        predicted == rows[0]['K'],
        'new cofactor valuation at the fully refunded original pair',
    )
    nonzero = [rec for rec in rows if 'pair' in rec]
    pairrank = (
        fmpz_mat([list(map(int, rec['pair'])) for rec in nonzero]).rank()
        if nonzero
        else 0
    )
    ans = dict(
        n=n,
        d=d,
        J=J,
        D=D,
        common_divisor_degree=common.degree(),
        pair_rank=pairrank,
        confluent_tail=gains,
        rows=rows,
    )
    print(
        {k: ans[k] for k in ['n', 'd', 'J', 'D', 'common_divisor_degree', 'pair_rank']},
        flush=True,
    )
    print(
        [
            {
                k: v
                for k, v in r.items()
                if k not in ['polynomials', 'pair', 'denominator', 'content']
            }
            for r in rows
        ],
        flush=True,
    )
    return ans


def pure(n):
    # The sharp polynomial example for the degree obstruction.
    P = [pol(1)]
    for t in range(n):
        for repeat in range(2):
            nxt = [pol(0) for _ in range(len(P) + 1)]
            for j, p in enumerate(P):
                nxt[j] -= X**t * p
                nxt[j + 1] += p
            P = nxt
    for t in range(n):
        for s in range(2):
            demand(
                not sum((j**s * X ** (t * j) * p for j, p in enumerate(P)), pol(0)),
                'pure confluent product',
            )
    demand(max(p.degree() for p in P) == n * (n - 1), 'sharp pure degree')
    return dict(n=n, d=2 * n, D=n * (n - 1))


def replay():
    count = 0
    for name, domain in [
        ('even_confluent.json', [(2, 5), (3, 7), (4, 9)]),
        ('even_confluent_repaired.json', [(2, 3), (3, 5), (4, 7), (5, 9), (6, 11)]),
    ]:
        data = json.loads((BASE / name).read_text())
        demand(
            [(r['n'], r['J']) for r in data['actual']] == domain,
            'entire confluent source domain',
        )
        for expected in data['actual']:
            actual = one(expected['n'], expected['J'])
            for row in actual['rows']:
                row.pop('polynomials', None)
            demand(
                actual == expected,
                'complete confluent degrees, tails and original prices',
            )
            count += 1
        demand(
            [pure(n) for n in range(1, 9)] == data['sharp'],
            'eight sharp constant-weight degree tests',
        )
    return {'actual_cases': count, 'sharp_degree_cases': 8}
