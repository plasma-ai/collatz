"""Bounded Q/U relations, complete formal bases, and useful-flag prices."""

from __future__ import annotations

import json
import math
from fractions import Fraction as F

from flint import fmpq_poly, fmpz_mat, nmod_mat

from .even_common import (
    BASE,
    PRIME,
    coeff,
    demand,
    flag_levels,
    fq,
    matrix,
    modrank,
    pairprice,
    pc,
    pol,
)


def modular(n, d, J, D, S):
    width = (S + 1) * (d + 1) * (D + 1)
    r = 2 * pow(3, -1, PRIME) % PRIME
    rho = 32 * pow(27, -1, PRIME) % PRIME
    rows = []
    for t in range(n):
        w = [
            pow(r, pc.tape(J + t + j, 'actual') - pc.tape(J, 'actual'), PRIME)
            for j in range(d + 1)
        ]
        a = [v * pow(rho, t + j, PRIME) % PRIME for j, v in enumerate(w)]
        for s in range(S + 2):
            for e in range(D + t * d + 1):
                row = [0] * width
                for j in range(d + 1):
                    ell = e - t * j
                    if 0 <= ell <= D:
                        if s <= S:
                            row[(s * (d + 1) + j) * (D + 1) + ell] = a[j]
                        if s >= 1:
                            row[((s - 1) * (d + 1) + j) * (D + 1) + ell] = -w[j] % PRIME
                if any(row):
                    rows.append(row)
    rank = nmod_mat(rows, PRIME).rank()
    return dict(
        n=n,
        d=d,
        J=J,
        D=D,
        parameter_degree=S,
        rows=len(rows),
        columns=width,
        rank_mod_prime=rank,
        nullity_upper=width - rank,
        prime=PRIME,
    )


def equations(n, d, J, D, S):
    rows = []
    for t in range(n):
        w = [
            pc.r ** (pc.tape(J + t + j, 'actual') - pc.tape(J, 'actual'))
            for j in range(d + 1)
        ]
        a = [v * pc.rho ** (t + j) for j, v in enumerate(w)]
        for s in range(S + 2):
            for e in range(D + t * d + 1):
                row = [F(0)] * ((S + 1) * (d + 1) * (D + 1))
                for j in range(d + 1):
                    ell = e - t * j
                    if 0 <= ell <= D:
                        if s <= S:
                            row[(s * (d + 1) + j) * (D + 1) + ell] = a[j]
                        if s >= 1:
                            row[((s - 1) * (d + 1) + j) * (D + 1) + ell] = -w[j]
                if any(row):
                    den = math.lcm(*(v.denominator for v in row))
                    values = [int(v * den) for v in row]
                    content = math.gcd(*values)
                    rows.append([v // content for v in values])
    return fmpz_mat(rows)


def specialize(row, n, d, J, D, S, full_integer=False):
    u = -pc.c0 / (pc.c1 * pc.rho**J)
    scale = u.denominator**S if full_integer else 1
    return [
        fmpq_poly(
            [
                fq(
                    scale
                    * sum(
                        F(row[(s * (d + 1) + j) * (D + 1) + e]) * u**s
                        for s in range(S + 1)
                    )
                )
                for e in range(D + 1)
            ]
        )
        for j in range(d + 1)
    ]


def binary_values(row, n, d, J, D, S):
    P = specialize(row, n, d, J, D, S, True)
    values = [
        6561**D
        * F(str(P[m](fq(pc.q))))
        * 2 ** (pc.tape(J + m, 'actual') - pc.tape(J + n, 'actual'))
        for m in range(n, d + 1)
    ]
    demand(
        all(v.denominator == 1 for v in values),
        'full parameter specialization clearing',
    )
    return list(map(int, values))


def replay():
    count = 0
    for name, expected_count in [
        ('even_parameter_ranks.json', 12),
        ('even_parameter_expanded.json', 12),
    ]:
        records = json.loads((BASE / name).read_text())
        demand(len(records) == expected_count, 'entire bounded-parameter rank domain')
        for expected in records:
            args = [expected[k] for k in ['n', 'd', 'J', 'D', 'parameter_degree']]
            actual = modular(*args)
            demand(actual == expected, 'exact modular coefficient rank')
            if name == 'even_parameter_ranks.json':
                demand(
                    actual['nullity_upper'] == 0,
                    'zero rational polynomial space certified',
                )
            count += 1
    data = json.loads((BASE / 'even_parameter_basis.json').read_text())
    args = [data[k] for k in ['n', 'd', 'J', 'D', 'S']]
    demand(args == [4, 6, 9, 18, 2], 'entire rational parameter repair domain')
    n, d, J, D, S = args
    A = equations(*args)
    B = fmpz_mat([list(map(int, r['formal_coefficients'])) for r in data['rows']])
    demand(
        A * B.transpose() == fmpz_mat(A.nrows(), B.nrows()),
        'all bivariate coefficient equations',
    )
    demand(
        B.nrows() == 3 and modrank(A) + 3 == A.ncols(),
        'complete rational parameter kernel',
    )
    smith = B.snf()
    demand(
        all(smith[i, i] == 1 for i in range(3)), 'complete integral parameter kernel'
    )
    grade, index_bits = flag_levels(
        [binary_values(list(map(int, r)), *args) for r in B.tolist()]
    )
    demand((grade, index_bits) == (37, 61), 'entire parameter useful-flag index')
    flagged = json.loads((BASE / 'even_parameter_flag.json').read_text())
    BF = fmpz_mat(
        [list(map(int, r['formal_coefficients'])) for r in flagged['records']]
    )
    demand(
        A * BF.transpose() == fmpz_mat(A.nrows(), BF.nrows()),
        'all flagged bivariate equations',
    )
    ss = BF.snf()
    demand(
        math.prod(int(ss[i, i]) for i in range(3)) == 2**61,
        'complete flagged formal sublattice index',
    )
    demand(flagged['index_bits'] == 61, 'retained binary intersection exponent')
    all_records = [(r, False) for r in data['rows']] + [
        (r, True) for r in flagged['records']
    ]
    for record, is_flagged in all_records:
        row = list(map(int, record['formal_coefficients']))
        P = specialize(row, *args, full_integer=is_flagged)
        den = math.lcm(*(v.denominator for p in P for v in coeff(p)))
        IP = [p * den for p in P]
        content = math.gcd(*(int(v) for p in IP for v in p.coeffs()))
        P = [p / fq(content) for p in IP]
        demand(
            all(
                not sum((x * p for x, p in zip(sr, P)), pol(0))
                for sr in matrix(n, d, J)
            ),
            'same complete source after parameter specialization',
        )
        actual = pairprice(P, n, J)
        for key, value in actual.items():
            demand(value == record[key], 'entire parameter source-pair field ' + key)
        demand(
            max(abs(x).bit_length() for x in row) == record['parameter_bits'],
            'formal coefficient price',
        )
        demand(
            max(abs(int(v)).bit_length() for p in P for v in p.coeffs())
            == record['coefficient_bits'],
            'specialized coefficient price',
        )
        demand(max(p.degree() for p in P) <= D, 'whole specialized degree cap')
        if not is_flagged:
            demand(
                str(den) == record['parameter_denominator']
                and str(content) == record['parameter_content'],
                'complete parameter denominator and content',
            )
        else:
            demand(
                all(v % 2**grade == 0 for v in binary_values(row, *args)),
                'entire useful-grade sublattice membership',
            )
    return {
        'modular_cases': count,
        'complete_formal_rank': 3,
        'useful_flag_index_bits': 61,
        'whole_source_pairs': 6,
    }
