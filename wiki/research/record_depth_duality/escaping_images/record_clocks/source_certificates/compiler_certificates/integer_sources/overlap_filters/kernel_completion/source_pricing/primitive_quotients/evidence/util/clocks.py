"""Exact polynomial quotients and same-source charges for binary clock words."""

from __future__ import annotations

from fractions import Fraction
from math import lcm

from flint import fmpq_mat, fmpq_poly, fmpz_poly

from .native import native, need, source


def coefficients(p):
    return [int(x) for x in p.coeffs()]


def inverse(f, modulus):
    d, s, t = fmpq_poly(f).xgcd(fmpq_poly(modulus))
    need(d == 1, 'coprime clock quotient')
    need(s * fmpq_poly(f) + t * fmpq_poly(modulus) == 1, 'exact Bezout certificate')
    return s % fmpq_poly(modulus)


def denominator(p):
    return lcm(*(Fraction(str(x)).denominator for x in p.coeffs()))


def correlation(v, delta, count):
    product = fmpz_poly(v[::-1]) * fmpz_poly(delta)
    return [int(product[len(v) - 1 + i]) for i in range(count)]


def clock_word(ell, coins, a, period):
    m = ell + sum(coins)
    length = 3 * m - ell
    d = [0] * length
    d[a] = 1
    for coin in coins:
        for i in range(coin, length):
            d[i] += d[i - coin]
    e = list(period)
    for i in range(ell, 3 * m):
        e.append(e[i - ell] + d[i - ell])
    need(all(z in (0, 1) for z in e), 'binary clock before boundary')
    need(e[-2] == 0, 'uncharged penultimate digit')
    return e


def check_clock(row, dense=False):
    ell, coins, a = row['ell'], row['coins'], row['a']
    period = [int(x) for x in row['period']]
    need(len(period) == ell, 'period length')
    m = ell + sum(coins)
    n, d = 2 * m, m - 1
    e = clock_word(ell, coins, a, period)
    x = fmpz_poly([0, 1])
    sl = fmpz_poly([1] * ell)
    d0, y = fmpz_poly([1]), sl
    for coin in coins:
        d0 *= 1 - x**coin
        y *= fmpz_poly([1] * coin)
    p = fmpz_poly(period)
    denominator_poly = sl * d0
    recurrence = (-1) ** len(coins) * denominator_poly
    num = (p - period[0] * sl) * d0
    need(num[0] == 0, 'polynomial division by x')
    q = fmpz_poly(num.coeffs()[1:]) + x ** (ell + a - 1)
    h = d0 * p + x**a
    need(q % d0 == x ** (ell + a - 1) % d0, 'unit modulo complementary factor')
    need((x * q - h) % sl == 0, 'primitive quotient reduction')
    t = denominator(inverse(h, sl))
    need(t == int(row['T']), 'retained primitive index')
    need(denominator(inverse(q, denominator_poly)) == t, 'full denominator agrees')
    if 'above_unit_cutoff' in row:
        need(
            (t * 81**m > 512**m) == row['above_unit_cutoff'],
            'exact balanced cutoff comparison',
        )
    delta = [v - u for u, v in zip(e, e[1:])]
    pp = coefficients(recurrence)
    need(len(pp) == m and pp[-2:] == [1, 1], 'monic recurrence boundary')
    need(correlation(pp, delta, n) == [0] * n, 'all original recurrence equations')
    yy = coefficients(y) + [0] * len(coins)
    if len(coins) == 1:
        values = [1] * n
    else:
        need(len(coins) == 2, 'declared one/two-clock domain')
        values = [j + sum(coins) - 1 - a for j in range(n)]
    need(correlation(yy, delta, n) == values, 'exact clock dual before boundary')
    primitive = None
    if dense:
        matrix = fmpq_mat([[delta[i + j] for j in range(d)] for i in range(d)])
        rhs = fmpq_mat([[int(i == d - 1)] for i in range(d)])
        sol = matrix.solve(rhs)
        need(
            lcm(*(Fraction(str(z)).denominator for z in sol.entries())) == t,
            'direct Hankel primitive index',
        )
        remainder = fmpz_poly([int(-t * sol[i, 0]) for i in range(d)])
        primitive = coefficients(remainder + t * (x**m - x ** (m - 1)) * recurrence)
        need(
            len(primitive) == n and primitive[-2:] == [0, t],
            'primitive endpoint coordinates',
        )
    e[-2] = 1
    delta = [v - u for u, v in zip(e, e[1:])]
    expected = values[:]
    if len(coins) == 1:
        expected[-1] = 2
    need(correlation(yy, delta, n) == expected, 'strict dual after boundary')
    need(min(expected) > 0, 'strict nonnegative-cone separation')
    if len(coins) == 2:
        need(
            all(v - u == 1 for u, v in zip(expected, expected[1:])),
            'strict mixed order-zero/one separation',
        )
    need(
        correlation(pp, delta, 2 * m - 2) == [0] * (2 * m - 2),
        'all m-1 cheap shifts survive',
    )
    if primitive is not None:
        need(
            correlation(primitive, delta, m) == [0] * m,
            'explicit primitive last direction',
        )
    need(max(abs(z) for z in pp) == 1, 'height-one charging filter')
    g = source(e)
    if 'original' in row:
        need(g == int(row['original']), 'retained original source')
    actual, states = native(g, len(e))
    need(actual == e, 'all guards at the unchanged original')
    f = [v - u for u, v in zip(states, states[1:])]
    entrance = sum(z * f[j] for j, z in enumerate(pp))
    need(entrance > 0 and entrance % 8**m == 0, 'positive divisible source charge')
    need(entrance <= sum(f[:n]), 'height-one entrance bound')
    bill_den = (Fraction(9, 8) ** n - 1) * (g + 1) + 2 * n
    need(bill_den > 8**m, 'actual source bill below one')
    if row['kind'] == 'sparse' and period == [1] + [0] * (ell - 1):
        h0 = 1 - x**5 + x**6
        need((x**6 * h - h0) % sl == 0, 'fixed degree-six quotient')
        order = abs(int(sl.resultant(h0)))
        need(order % t == 0 and t**6 >= order, 'six-generator exponent bound')
    return m
