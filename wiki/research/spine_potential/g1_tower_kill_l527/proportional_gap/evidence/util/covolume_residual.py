"""Exact tests of the split-family annihilator and residual local bound.

These are finite algebra tests, not an asymptotic inference or a Q55 test.
"""

from __future__ import annotations

import json
import math
from itertools import combinations

from flint import fmpq, fmpq_mat, fmpq_poly

from util.asymmetric_windows import require


def valuation(x, p):
    x = fmpq(x)
    if not x:
        return 10**9
    n, d = (abs(int(x.p)), int(x.q))
    answer = 0
    while n % p == 0:
        n //= p
        answer += 1
    while d % p == 0:
        d //= p
        answer -= 1
    return answer


def family(length, q, beta):
    x = fmpq_poly([0, 1])
    us = [q ** (i - 1) for i in range(1, length + 1)]
    vs = [q ** (length - i - 1) / beta for i in range(1, length + 1)]
    rows = []
    for j in range(length + 1):
        row = fmpq_poly([1])
        for root in us[:j] + vs[j:]:
            row *= x - root
        rows.append(row)
    return (us, vs, rows)


def reducer(h, D, q, beta):
    length = 2 * D + 1
    N = 2 * h - length
    H = h - D
    x = fmpq_poly([0, 1])
    eminus = (x - 1) * (x - q ** (-1) / beta)
    w = [q ** (-H - 1), q ** (-H - 1) / beta]
    eplus = (x - w[0]) * (x - w[1])
    relations = [
        x**j * eminus - q ** (N + j + 3) * x ** (j + 1) * eplus
        for j in range(length - 2)
    ]

    def reduce(poly):
        for j in range(length - 3, -1, -1):
            poly -= relations[j] * (poly[j + 3] / relations[j][j + 3])
        require(poly.degree() <= 2, 'Exact obligation: poly.degree() <= 2')
        return [poly[i] for i in range(3)]

    return (reduce, w)


def source_rows(h, D, q, beta):
    reduce, _ = reducer(h, D, q, beta)
    _, _, polynomials = family(2 * D + 1, q, beta)
    return [reduce(poly) for poly in polynomials]


def local_index(rows, p):
    matrix = [list(row) for row in rows]
    answer = 0
    for col in range(3):
        val, ii, jj = min(
            (valuation(matrix[i][j], p), i, j)
            for i in range(col, len(matrix))
            for j in range(col, 3)
        )
        require(val < 10**9, 'Exact obligation: val < 10 ** 9')
        answer += val
        matrix[col], matrix[ii] = (matrix[ii], matrix[col])
        for row in matrix:
            row[col], row[jj] = (row[jj], row[col])
        for i in range(col + 1, len(matrix)):
            multiple = matrix[i][col] / matrix[col][col]
            require(
                not multiple or valuation(multiple, p) >= 0,
                'Exact obligation: not multiple or valuation(multiple, p) >= 0',
            )
            for j in range(col, 3):
                matrix[i][j] -= multiple * matrix[col][j]
    return answer


def order_mod(q, p):
    residue = int(q.p) * pow(int(q.q), -1, p) % p
    value = residue
    answer = 1
    while value != 1:
        value = value * residue % p
        answer += 1
    return answer


def test_annihilator():
    count = 0
    removed_count = 0
    x = fmpq_poly([0, 1])
    for q, beta in [
        (fmpq(2), fmpq(3, 2)),
        (fmpq(3), fmpq(5, 2)),
        (fmpq(5, 2), fmpq(7, 3)),
    ]:
        for length in [3, 5, 9, 13]:
            _, _, polys = family(length, q, beta)
            U = fmpq_mat([[poly[i] for i in range(length + 1)] for poly in polys])
            B = math.prod(1 - beta * q**n for n in range(2 - length, length + 1))
            inverse = U.inv() * B
            allowed = abs(int(q.p * q.q * beta.p * beta.q))
            for entry in inverse.entries():
                den = int(entry.q)
                while (g := math.gcd(den, allowed)) > 1:
                    den //= g
                require(den == 1, 'Exact obligation: den == 1')
            identity = fmpq_mat(
                [[int(i == j) for j in range(length + 1)] for i in range(length + 1)]
            )
            require(
                inverse * U == identity * B,
                'Exact obligation: inverse * U == identity * B',
            )
            if length >= 5:
                us, _, _ = family(length, q, beta)
                for n in range(2 - length, length + 1):
                    G = fmpq_poly([1])
                    for i in range(1, length + 1):
                        if i <= length + n - i <= length:
                            G *= x - us[i - 1]
                    require(
                        G.degree() + 2 <= length,
                        'Exact obligation: G.degree() + 2 <= length',
                    )
                    for r in range(3):
                        poly = G * x**r
                        P = fmpq_mat([[poly[i] for i in range(length + 1)]])
                        coefficients = P * inverse / (1 - beta * q**n)
                        for entry in coefficients.entries():
                            den = int(entry.q)
                            while (g := math.gcd(den, allowed)) > 1:
                                den //= g
                            require(den == 1, 'Exact obligation: den == 1')
                        require(
                            coefficients * U == P * (B / (1 - beta * q**n)),
                            'Exact obligation: coefficients * U == P * (B / (1 - beta * q ** n))',
                        )
                        removed_count += 1
            count += 1
    print(
        json.dumps(
            dict(
                stage='linear_factor_annihilator',
                checks=count,
                collision_removal_checks=removed_count,
            )
        ),
        flush=True,
    )


def test_formal_collision():
    count = 0
    failures = []
    x = fmpq_poly([0, 1])
    for h, D in [(6, 1), (12, 2), (24, 4)]:
        length = 2 * D + 1
        for q in [fmpq(2), fmpq(5, 3)]:
            for n in range(2 - length, length + 1):
                beta = q ** (-n)
                us, vs, polys = family(length, q, beta)
                G = polys[0]
                for poly in polys[1:]:
                    G = G.gcd(poly)
                common = [
                    us[i - 1]
                    for i in range(1, length + 1)
                    for j in range(i, length + 1)
                    if i + j - length == n
                ]
                expected = fmpq_poly([1])
                for root in common:
                    expected *= x - root
                require(expected == G, 'Exact obligation: G == expected')
                rank = fmpq_mat(
                    [[poly[i] for i in range(length + 1)] for poly in polys]
                ).rank()
                require(
                    rank == length + 1 - G.degree(),
                    'Exact obligation: rank == length + 1 - G.degree()',
                )
                reduce, w = reducer(h, D, q, beta)
                if G.degree() + 2 <= length:
                    determinant = fmpq_mat([reduce(G * x**j) for j in range(3)]).det()
                    product = math.prod(
                        -root * (root - w[0]) * (root - w[1]) for root in common
                    )
                    require(
                        determinant == product and determinant,
                        'Exact obligation: determinant == product and determinant',
                    )
                    require(
                        fmpq_mat([reduce(poly) for poly in polys]).rank() == 3,
                        'Exact obligation: fmpq_mat([reduce(poly) for poly in polys]).rank() == 3',
                    )
                else:
                    failures.append(
                        [h, D, n, fmpq_mat([reduce(poly) for poly in polys]).rank()]
                    )
                count += 1
    require(
        failures == [[6, 1, 1, 2], [6, 1, 1, 2]],
        'the only insufficient-degree collisions have h6, n1 and rank two',
    )
    print(
        json.dumps(
            dict(
                stage='formal_collision_rank_and_left',
                checks=count,
                insufficient_degree=failures,
            )
        ),
        flush=True,
    )


def test_local_bound():
    count = 0
    positive = []
    for h, D in [(12, 2), (24, 4)]:
        length = 2 * D + 1
        K = h + D + 1
        q = fmpq(2)
        for p in [5, 7, 11, 13, 17, 19, 31, 37, 47, 59]:
            ell = order_mod(q, p)
            t0 = valuation(q**ell - 1, p)
            for n in [2 - length, 1, length]:
                for exponent in [1, 3, 7]:
                    beta = q ** (-n) * (1 + fmpq(p) ** exponent)
                    rows = source_rows(h, D, q, beta)
                    index = local_index(rows, p)
                    require(index >= 0, 'Exact obligation: index >= 0')
                    values = [
                        valuation(1 - beta * q**j, p)
                        for j in range(2 - length, length + 1)
                    ]
                    maximum = max(values)
                    vB = sum(values)
                    require(index <= 3 * vB, 'Exact obligation: index <= 3 * vB')
                    periods = K // ell
                    bound = 12 * periods * min(t0, maximum) + 12 * valuation(
                        math.factorial(periods), p
                    )
                    require(index <= bound, 'Exact obligation: index <= bound')
                    if index:
                        positive.append(
                            dict(
                                h=h,
                                p=p,
                                n=n,
                                exponent=exponent,
                                index=index,
                                bound=bound,
                            )
                        )
                    if h == 12 and exponent == 1:
                        direct = min(
                            valuation(fmpq_mat([rows[i] for i in inds]).det(), p)
                            for inds in combinations(range(length + 1), 3)
                        )
                        require(direct == index, 'Exact obligation: direct == index')
                    count += 1
    print(
        json.dumps(
            dict(stage='local_prime_power_bound', checks=count, positive=positive)
        ),
        flush=True,
    )


def test_deep_periods():
    count = 0
    maximum_index = 0
    h, D = (12, 2)
    length = 2 * D + 1
    K = h + D + 1
    for p in [5, 7]:
        for q in [fmpq(1 + p**3), fmpq(-1 + p**4)]:
            ell = order_mod(q, p)
            t0 = valuation(q**ell - 1, p)
            for n in [2 - length, 1, length]:
                for exponent in [1, 4, 9]:
                    beta = q ** (-n) * (1 + fmpq(p) ** exponent)
                    index = local_index(source_rows(h, D, q, beta), p)
                    s = max(
                        valuation(1 - beta * q**j, p)
                        for j in range(2 - length, length + 1)
                    )
                    b = K // ell
                    bound = 12 * b * min(t0, s) + 12 * valuation(math.factorial(b), p)
                    require(
                        0 <= index <= bound, 'Exact obligation: 0 <= index <= bound'
                    )
                    maximum_index = max(maximum_index, index)
                    count += 1
    print(
        json.dumps(
            dict(
                stage='deep_period_prime_power_bound',
                checks=count,
                max_local_index=maximum_index,
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    test_annihilator()
    test_formal_collision()
    test_local_bound()
    test_deep_periods()
