"""Even-block contents, complete free modules, and exact binary intersections."""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as F

from flint import fmpq_poly, fmpz_mat

from .even_common import (
    BASE,
    X,
    coeff,
    coeffeqs,
    demand,
    det,
    eliminate,
    flag_levels,
    fq,
    lift,
    matrix,
    modrank,
    order,
    pairprice,
    pc,
    pol,
    primitive,
    saturate,
    summary,
)


def block(m, J):
    A = matrix(m, m, J)
    delta = det([row[:m] for row in A])
    a = m * (m - 1) * (m - 2) // 6
    EJ = pc.tape(J, 'actual')
    lower, upper = m * (m - 2) // 2, m * m // 2
    W = F(2, 3) ** EJ / F(3) ** (3 * J + 15)
    scale = F(3) ** (3 * m * (m - 1) + upper) / F(2) ** lower / W**m
    Fhat = delta * fq(scale) // X**a
    demand(order(delta) == a, 'unique reversing determinant order')
    demand(
        Fhat.degree() == (m + 1) * m * (m - 1) // 6,
        'entire normalized determinant degree',
    )
    demand(
        all(v.denominator == 1 for v in coeff(Fhat)), 'normalized determinant integral'
    )
    content = math.gcd(*(int(v) for v in Fhat.coeffs()))
    demand((2**m * 3**m) % content == 0, 'bounded binary and ternary content')

    def M(k):
        return (7 * 2 ** (28 + 5 * k) - 51 * 3 ** (15 + 3 * k)) // 5

    c = J + m - 1
    product = 2 ** (m // 2) * 3 ** (m // 2) * (M(c - 1) * M(c + 1)) ** (m // 2)
    sign = (-1) ** (m * (m - 1) // 2 + m // 2)
    demand(
        (int(Fhat[m // 2]) - sign * product) % M(c) == 0,
        'complete adjacent matching coefficient',
    )
    demand(math.gcd(M(c), M(c - 1) * M(c + 1)) == 1, 'adjacent numerator coprimality')
    d = m + 2
    AA = matrix(m, d, J)
    for i in [0, m - 1]:
        replaced = [
            [AA[t][j] if j != i else AA[t][d] for j in range(m)] for t in range(m)
        ]
        numerator = det(replaced) * fq(scale * 3 ** (3 * d + d // 2)) // X**a
        demand(
            all(v.denominator == 1 for v in coeff(numerator)),
            'full Cramer denominator price',
        )
    # This is a finite extra-row test, not a universal saturation theorem.
    tall = matrix(m + 1, m - 1, J)
    common = pol(0)
    for rows in itertools.combinations(range(m + 1), m):
        common = common.gcd(det([tall[t] for t in rows]))
    demand(common == X**a, 'finite tall pivot minors have only the monomial gcd')


def two_blocks():
    saved = json.loads((BASE / 'even_two_blocks.json').read_text())
    demand(
        [(r['n'], r['d'], r['J']) for r in saved]
        == [(5, 8, J) for J in [1, 3, 5, 9, 13]],
        'complete two-block domain',
    )
    for expected in saved:
        n, d, J = (expected[k] for k in ['n', 'd', 'J'])
        A = matrix(n, d, J)
        S, rows, cols, b1 = eliminate(
            A, list(range(n)), list(range(d + 1)), [0, 2], [0, 2]
        )
        unused, r2, c2, b2 = eliminate(S, rows, cols, [1, 3], [1, 3])
        common = pol(0)
        for rr in itertools.combinations(range(n), 4):
            common = common.gcd(det([[A[i][j] for j in range(4)] for i in rr]))
        actual = dict(
            n=n,
            d=d,
            J=J,
            first_delta=summary(b1['delta']),
            first_gcd=summary(b1['gcd']),
            second_delta=summary(b2['delta']),
            second_gcd=summary(b2['gcd']),
            full_pivot=summary(det([[A[i][j] for j in range(4)] for i in range(4)])),
            full_pivot_minor_gcd=summary(common),
            remaining_rows=r2,
            remaining_columns=c2,
            first_divisors=[summary(x) for x in b1['divisors']],
            second_divisors=[summary(x) for x in b2['divisors']],
        )
        demand(actual == expected, 'all two-stage factors and retained-row gcds')
        if J == 13:
            reduced = primitive(
                det([[A[i][j] for j in range(4)] for i in range(4)]) // X**4
            )
            demand(
                reduced(fq(F(31, 100))) * reduced(fq(F(32, 100))) < 0,
                'full pivot has a root strictly inside the unit disk',
            )
    return len(saved)


def replay_blocks():
    for m in [2, 4, 6, 8]:
        for J in [1, 3, 5, 9, 13]:
            block(m, J)
    count = two_blocks()
    return {'even_blocks': 20, 'tall_minor_grids': 20, 'two_stage_blocks': count}


def setup():
    A = matrix(5, 8, 13)
    S, rows, cols, b1 = eliminate(A, list(range(5)), list(range(9)), [0, 2], [0, 2])
    T, remaining, cs, b2 = eliminate(S, rows, cols, [1, 3], [1, 3])
    demand(
        cs == [4, 5, 6, 7, 8] and remaining == [4], 'whole two-block residual domain'
    )
    return A, T, cols, cs, b1, b2


def unpack(row, cols, cs, b1, b2):
    Y = [fmpq_poly(row[i * 22 : (i + 1) * 22]) for i in range(len(cs))]
    P = dict(zip(cs, Y))
    P.update(zip([1, 3], lift(Y, cs, b2)))
    P.update(zip([0, 2], lift([P[j] for j in cols], cols, b1)))
    return [P[j] for j in range(9)]


def flag_values(P):
    values = [
        6561**21
        * F(str(P[m](fq(pc.q))))
        * 2 ** (pc.tape(13 + m, 'actual') - pc.tape(18, 'actual'))
        for m in range(5, 9)
    ]
    demand(all(v.denominator == 1 for v in values), 'entire free binary image integral')
    return list(map(int, values))


def replay_modules():
    A, T, cols, cs, b1, b2 = setup()
    equations = coeffeqs(T, 21)
    domain = json.loads((BASE / 'even_modules.json').read_text())
    demand(
        [r['name'] for r in domain] == ['even_free21', 'even_flag21', 'even_whole21'],
        'all complete free modules retained',
    )
    count = 0
    for item in domain:
        records = []
        for part in item['parts']:
            records.extend(json.loads((BASE / part).read_text()))
        B = fmpz_mat([list(map(int, r['free_coefficients'])) for r in records])
        expected_rank = 28 if item['name'] == 'even_whole21' else 52
        demand(
            B.nrows() == expected_rank and B.ncols() == 110,
            'full free coefficient dimensions',
        )
        demand(
            equations * B.transpose() == fmpz_mat(equations.nrows(), B.nrows()),
            'all residual coefficient equations',
        )
        smith = B.snf()
        index = math.prod(int(smith[i, i]) for i in range(B.nrows()))
        expected_index = {'even_free21': 1, 'even_flag21': 4, 'even_whole21': 32}[
            item['name']
        ]
        demand(index == expected_index, 'entire integral free-lattice index')
        if expected_rank == 52:
            demand(
                modrank(equations) + B.nrows() == B.ncols(),
                'complete rational free kernel dimension',
            )
        else:
            # All 28-dimensional degree-capped free solutions correspond to
            # the 28-dimensional complete whole coefficient kernel.
            from . import polynomial_images as pi

            whole = pi.equations(5, 8, 13, 21)
            demand(
                modrank(whole) + 28 == whole.ncols(),
                'complete final-degree rational dimension',
            )
        sat = B if index == 1 else saturate(B)
        sat_values = []
        for row in sat.tolist():
            P = unpack(list(map(int, row)), cols, cs, b1, b2)
            if expected_rank == 28:
                demand(
                    max(p.degree() for p in P) <= 21,
                    'saturated whole-degree intersection',
                )
            sat_values.append(flag_values(P))
        grade, index_bits = flag_levels(sat_values)
        expected_flag = (3, 5) if expected_rank == 28 else (2, 2)
        demand(
            (grade, index_bits) == expected_flag,
            'first useful grade and complete binary index',
        )
        for rec, row in zip(records, B.tolist()):
            row = list(map(int, row))
            P = unpack(row, cols, cs, b1, b2)
            demand(
                all(not sum((x * p for x, p in zip(sr, P)), pol(0)) for sr in A),
                'all original formal rows',
            )
            clear = math.lcm(*(v.denominator for p in P for v in coeff(p)))
            IP = [p * clear for p in P]
            content = math.gcd(*(int(v) for p in IP for v in p.coeffs()))
            primitive_tuple = [p / fq(content) for p in IP]
            demand(
                str(clear) == rec['lift_denominator']
                and str(content) == rec['polynomial_content'],
                'entire polynomial denominator and content',
            )
            D = max(p.degree() for p in P)
            demand(rec['degree'] == D, 'full lifted degree')
            if expected_rank == 28:
                demand(D <= 21, 'final whole-degree cap')
            H = max(abs(x) for x in row)
            clearing = 2**4 * 3 ** (3 * 8 + 8 // 2 + 4)
            demand(
                all((v * clearing).denominator == 1 for p in P for v in coeff(p)),
                'uniform even-block denominator',
            )
            bound = 64 * 22 * math.factorial(4) * 3**4 * 2**D * H
            demand(
                max(abs(v) for p in P for v in coeff(p)) <= bound,
                'uniform rational head coefficient bound',
            )
            actual = pairprice(primitive_tuple, 5, 13)
            for key, value in actual.items():
                demand(value == rec[key], 'whole original pair field ' + key)
            demand(H.bit_length() == rec['free_bits'], 'free coefficient price')
            demand(
                max(
                    abs(int(v)).bit_length()
                    for p in primitive_tuple
                    for v in p.coeffs()
                )
                == rec['coefficient_bits'],
                'full integer coefficient price',
            )
            if index > 1:
                values = flag_values(P)
                demand(
                    all(v % 2**grade == 0 for v in values),
                    'entire useful-flag submodule membership',
                )
            count += 1
    demand(count == 132, 'all free and graded basis vectors')
    return {'complete_modules': 3, 'basis_vectors': count}
