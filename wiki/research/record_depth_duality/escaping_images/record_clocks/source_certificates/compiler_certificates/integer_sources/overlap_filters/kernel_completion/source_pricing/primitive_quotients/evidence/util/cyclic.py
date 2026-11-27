"""Cyclic primitive coordinates, native charges, and paired-column repairs."""

from __future__ import annotations

from fractions import Fraction
from math import lcm

from flint import fmpq, fmpq_mat, fmpz_mat

from .native import native, need, source


def identity(m):
    return fmpz_mat([[int(i == j) for j in range(m)] for i in range(m)])


def check_cyclic(row):
    p = [int(x) for x in row['period']]
    m = row['m']
    need(len(p) == m and p[-2:] == [1, 0], 'cyclic period boundary')
    circ = fmpq_mat([[p[(i + j) % m] for j in range(m)] for i in range(m)])
    v = circ.solve(fmpq_mat([[int(i == m - 1)] for i in range(m)]))
    vv = [Fraction(str(v[i, 0])) for i in range(m)]
    t = lcm(*((z - vv[0]).denominator for z in vv))
    need(t == int(row['T']), 'retained cyclic primitive index')
    u = [int(t * (z - vv[0])) for z in vv]
    c = u + [0] * m
    c[-2:] = [t, t]
    c[m - 2] -= t
    c[m - 1] -= t
    e = p * 3
    e[-2:] = [0, 1]
    delta = [v - u for u, v in zip(e, e[1:])]
    need(
        all(sum(delta[i + j] * c[j] for j in range(2 * m)) == 0 for i in range(m)),
        'cyclic final vector membership',
    )
    need(
        all(delta[i + j] == delta[i + j + m] for i in range(m) for j in range(m - 2)),
        'cheap paired columns',
    )
    need(
        all(sum(delta[i : i + m]) == 0 for i in range(m)),
        'cheap constant-sum direction',
    )
    g = source(e)
    need(g == int(row['original_source']), 'unchanged retained cyclic original')
    ee, states = native(g, len(e))
    need(ee == e, 'complete native word')
    gap = states[m] - states[0]
    need(gap > 0 and gap % 8 ** (2 * m - 2) == 0, 'long return source charge')
    need(
        (Fraction(9, 8) ** (2 * m) - 1) * (g + 1) + 4 * m > 8**m,
        'actual cyclic B below one',
    )
    if m == 10 and row['period'] == '0001100010':
        need(t == 11 and max(abs(z) for z in c) == 11, 'exact last minimum eleven')
    if m == 503:
        need(t * 81**m > 512**m, 'dense finite unit-prefactor counterexample')
    if p == [int(i in (m - 5, m - 4, m - 2)) for i in range(m)]:
        need(24 * t**3 * 7**m > 10**m, 'sparse exponential index bound')
    return m


def pulse_matrix(m, a, s, tail):
    z = [0] * (3 * m)
    z[m + a] = s
    if tail:
        z[-2:] = [-1, 1]
    d = [v - u for u, v in zip(z, z[1:])]
    return fmpz_mat([[d[i + j + m] - d[i + j] for j in range(m)] for i in range(m)])


def paired_identities(quick):
    total = 0
    for m in range(4, 13 if quick else 33):
        for a in range(m - 3):
            for s in (-1, 1):
                r0 = pulse_matrix(m, a, s, False)
                r = pulse_matrix(m, a, s, True)
                v = fmpq_mat(
                    [
                        [
                            fmpq(s if i + j < a or i + j >= a + m else -s, 2)
                            for j in range(m)
                        ]
                        for i in range(m)
                    ]
                )
                need(
                    fmpq_mat(r0) * v == fmpq_mat(identity(m)), 'explicit pulse inverse'
                )
                need(abs(int(r.det())) == 2, 'boundary determinant remains two')
                need(
                    max(abs(Fraction(str(z))) for z in fmpq_mat(r).inv().entries())
                    <= 2,
                    'uniform corrected inverse bound',
                )
                total += 1
    need(total == (90 if quick else 870), 'complete declared pulse grid')
    return total


def check_paired(row):
    p = [int(x) for x in row['period']]
    m, a, s = row['m'], row['a'], row['sign']
    need(
        len(p) == m and p[-2:] == [1, 0] and s == 1 - 2 * p[a],
        'paired input constraints',
    )
    e = p * 3
    e[m + a] ^= 1
    e[-2:] = [0, 1]
    d = [v - u for u, v in zip(e, e[1:])]
    left = fmpz_mat([[d[i + j] for j in range(m)] for i in range(m)])
    right = fmpz_mat([[d[i + j + m] for j in range(m)] for i in range(m)])
    r = right - left
    det = int(r.det())
    need(abs(det) == 2, 'paired determinant')
    x = fmpq_mat(r).inv() * fmpq_mat(left)
    need(
        max(abs(Fraction(str(z))) for z in x.entries()) <= 3,
        'telescoped inverse-column bound',
    )
    adj_left = fmpz_mat([[int(det * x[i, j]) for j in range(m)] for i in range(m)])
    u, v = identity(m) * det + adj_left, -adj_left
    need(left * u + right * v == fmpz_mat(m, m), 'height-eight family membership')
    need(u + v == identity(m) * det, 'full rational independence')
    need(
        max(abs(int(z)) for z in list(u.entries()) + list(v.entries())) <= 8,
        'uniform complete family height',
    )
    g = source(e)
    need(g == int(row['g']) and native(g, len(e))[0] == e, 'paired same-source guards')


def ordinary_controls():
    count = 0
    for m in (8, 16, 32):
        pword = [int(i in (m - 5, m - 4, m - 2)) for i in range(m)]
        e = pword * 3
        e[-2:] = [0, 1]
        for p, q in ((3, 2), (4, 3), (5, 4), (9, 8), (10, 9), (1001, 1000)):
            dep = 0
            for j, digit in enumerate(e):
                dep = p * dep + q**j * digit
            modulus = q ** len(e)
            g = (-dep * pow(p, -len(e), modulus)) % modulus or modulus
            states = [g]
            for digit in e:
                num = p * states[-1] + digit
                need(num % q == 0, 'ordinary native guard')
                states.append(num // q)
            increments = [v - u for u, v in zip(states, states[1:])]
            gap = states[m] - g
            need(
                gap >= q ** (2 * m - 2) and gap % q ** (2 * m - 2) == 0,
                'ordinary same-source return charge',
            )
            need(
                q ** (2 * m) < sum(z * z for z in increments[: 2 * m]),
                'first-order forcing level below one',
            )
            count += 1
    need(count == 18, 'declared ordinary control grid')


def check_complementary(row):
    m = row['m']
    e = [int(x) for x in row['word']]
    period = [int(x) for x in row['period']]
    expected = period + [1 - x for x in period] + period
    expected[-2:] = [0, 1]
    need(e == expected, 'complementary word construction')
    factors = {tuple(e[i : i + m]) for i in range(len(e) - m + 1)}
    need(len(factors) == len(e) - m + 1, 'no repeated length-m factor')
    q = fmpz_mat([[e[i + j + 1] - e[i + j] for j in range(2 * m)] for i in range(m)])
    basis = fmpz_mat(row['basis'])
    need(
        q * basis.transpose() == fmpz_mat(m, basis.nrows()),
        'retained complementary basis membership',
    )
    h, transform = q.transpose().hnf(transform=True)
    need(
        abs(int(transform.det())) == 1 and transform * q.transpose() == h,
        'unimodular HNF certificate',
    )
    zero = [i for i in range(2 * m) if all(h[i, j] == 0 for j in range(m))]
    b0 = fmpq_mat([[transform[i, j] for j in range(2 * m)] for i in zero])
    b = fmpq_mat(basis)
    change = b * b0.transpose() * (b0 * b0.transpose()).inv()
    need(change * b0 == b, 'exact basis change')
    need(
        all(Fraction(str(z)).denominator == 1 for z in change.entries())
        and abs(change.det()) == 1,
        'saturated retained basis',
    )
    rows = [[int(basis[i, j]) for j in range(2 * m)] for i in range(basis.nrows())]
    a, last = fmpq_mat(rows[:-1]), fmpq_mat([rows[-1]])
    orthogonal = last - last * a.transpose() * (a * a.transpose()).inv() * a
    values = [Fraction(str(x)) for x in orthogonal.entries()]
    lower = sum(x * x for x in values) / sum(map(abs, values))
    need(lower == Fraction(row['lower']), 'exact last-minimum lower certificate')
    need(all(q[i, 0] + q[i, m] == 0 for i in range(m)), 'positive paired direction')
    g = source(e)
    ee, states = native(g, len(e))
    need(g == int(row['g']) and ee == e, 'complementary unchanged original')
    f = [v - u for u, v in zip(states, states[1:])]
    need(f[0] + f[m] > 0 and (f[0] + f[m]) % 8**m == 0, 'positive-pair source charge')
