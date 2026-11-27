"""Read native-direction certificates and verify them without an LP solver."""
from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from flint import fmpz_mat

from . import common
from .source_math import matrix_kernel as kernel, need

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
COUNT = 0


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def check_bank(seed, row, m, c, record):
    """Reconstruct both coefficients independently from every original step."""
    b = len(row)
    n, g, _, _ = common.orbit(seed, b, m, c)
    banks, odds = [0], [0]
    for j in range(b):
        bit = n[j] % 2
        banks.append(m * banks[-1] + c * 2**j if bit else banks[-1])
        odds.append(odds[-1] + bit)
    aa = sum(row[b - j] * g[j] * 2 ** (b - j) * m ** odds[j] for j in range(1, b + 1))
    bb = sum(row[b - j] * g[j] * 2 ** (b - j) * banks[j] for j in range(1, b + 1))
    need(aa == int(record['original_coefficient']), 'all original source coefficients')
    need(bb == int(record['original_offset']), 'all original offset coefficients')


def check_certificate(rec, constraints, weights, target):
    global COUNT
    b = len(weights)
    a = list(map(int, rec['row']))
    need(len(a) == b and gcd(*a) == 1, 'primitive complete primal row')
    value = F(rec['value'])
    tv = dot(a, target)
    need(
        tv == int(rec['target_value']) and tv > 0, 'exact positive target normalization'
    )
    need(all(dot(a, t) == 0 for t in constraints), 'all primal constraints')
    need(F(dot(list(map(abs, a)), weights), tv) == value, 'attained rational objective')
    dual = list(map(F, rec['dual']))
    need(
        len(dual) == b and all(abs(v) <= 1 for v in dual),
        'supporting l1 dual inequalities',
    )
    basis = [list(map(int, v)) for v in rec['basis']]
    need(all(len(v) == b for v in basis), 'complete dual-basis coordinates')
    need(
        fmpz_mat(basis).rank() == b - fmpz_mat(constraints).rank(),
        'certificate spans the whole rational kernel',
    )
    need(
        all(dot(v, t) == 0 for v in basis for t in constraints),
        'dual basis lies in the exact kernel',
    )
    weighted_dual = [w * d for w, d in zip(weights, dual)]
    need(
        all(dot(v, weighted_dual) == value * dot(v, target) for v in basis),
        'dual lower bound on every kernel direction',
    )
    independent = kernel(fmpz_mat(constraints))
    need(
        gcd(*(dot(v, target) for v in independent)) == int(rec['image_generator']),
        'exact integral image generator',
    )
    COUNT += 1
    return a, value


def data(seed, N, L, m=3, c=1):
    b = N + 1
    n, g, Y, d = common.orbit(seed, b + L + 3, m, c)
    T = [[d[b + t - i] for i in range(b)] for t in range(L)]
    w = Y[1 : b + 1][::-1]
    gam = g[1 : b + 1][::-1]
    R = [d[b + L - i] for i in range(b)]
    return T, w, gam, R, n, g


def run():
    global COUNT
    COUNT = 0
    fixtures = json.loads((ASSETS / 'native_rows.json').read_text())
    joint = json.loads((ASSETS / 'joint_lifts.json').read_text())
    for rec in joint:
        seed, N, L, m, c = int(rec['seed']), rec['N'], rec['L'], rec['m'], rec['c']
        T, w, gam, R, n, g = data(seed, N, L, m, c)
        if 'old_optimum' in rec:
            old, _ = check_certificate(rec['old_optimum'], T, w, gam)
        elif rec['label'] == 'cycle control':
            K = kernel(fmpz_mat(T + [R]))
            rank = fmpz_mat([[dot(a, gam), dot(a, w)] for a in K]).rank() if K else 0
            need(
                rank <= 1 and rank == rec['rank_after'],
                'actual control rank alternative',
            )
            continue
        else:
            old = list(
                map(
                    int,
                    next(
                        f
                        for f in fixtures
                        if int(f['source']) == seed and f['kind'] == rec['label']
                    )['row'],
                )
            )
        need(
            all(dot(old, t) == 0 for t in T) and dot(old, gam),
            'exact retained useful input',
        )
        oldprice = F(dot(list(map(abs, old)), w), 2**L * abs(dot(old, gam)))
        need(oldprice == F(rec['old_price']), 'unchanged old price')
        if 'companion' not in rec:
            need(dot(old, R) == 0, 'free conductor extension')
            continue
        v, Q = check_certificate(rec['companion'], T + [w, gam], w, R)
        alpha = abs(dot(old, R)) * Q / dot(list(map(abs, old)), w)
        need(alpha == F(rec['alpha']), 'exact correction charge')
        new = list(map(int, rec['row']))
        need(all(dot(new, t) == 0 for t in T + [R]), 'new primitive window equations')
        need(
            int(rec['content']) * dot(new, gam) == int(rec['scalar']) * dot(old, gam),
            'preserved Gamma with retained content',
        )
        need(
            int(rec['content']) * dot(new, w) == int(rec['scalar']) * dot(old, w),
            'preserved source value with retained content',
        )
        need(dot(new, w) % 2 ** (L + 1) == 0, 'new full conductor')
        actual = (
            F(dot(list(map(abs, new)), w), 2 ** (L + 1) * abs(dot(new, gam))) / oldprice
        )
        need(
            actual == F(rec['actual_factor']) and actual <= (1 + alpha) / 2,
            'complete charged price',
        )
        check_bank(seed, new, m, c, rec)
        ratio = F(rec['source_Gamma_ratio'])
        need(ratio == F(dot(old, w), dot(old, gam)), 'original pair ray')
        relation = [ratio.denominator * x - ratio.numerator * y for x, y in zip(w, gam)]
        _, pair = check_certificate(
            rec['fixed_pair_optimum'], T + [R, relation], w, gam
        )
        pairprice = pair / 2 ** (L + 1)
        need(
            pairprice == F(rec['fixed_pair_optimal_price'])
            and pairprice / oldprice == F(rec['fixed_pair_optimal_factor']),
            'complete-pair minimum and exact factor',
        )
    cases = []
    nested = json.loads((ASSETS / 'nested_prices.json').read_text())
    for rec in nested:
        seed, N, L, start = int(rec['seed']), rec['N'], rec['L'], rec['initial_N']
        T, w, gam, R, _, _ = data(seed, N, L)
        ratio = F(rec['ratio'])
        old = list(
            map(
                int,
                next(
                    f
                    for f in fixtures
                    if int(f['source']) == seed and f['kind'] != 'canonical'
                )['row'],
            )
        )
        _, ow, og, _, _, _ = data(seed, start, 3 * start // 4)
        baseline = F(
            dot(list(map(abs, old)), ow), 2 ** (3 * start // 4) * abs(dot(old, og))
        )
        need(
            baseline == F(rec['baseline']) and F(dot(old, ow), dot(old, og)) == ratio,
            'nested original input',
        )
        relation = [ratio.denominator * x - ratio.numerator * y for x, y in zip(w, gam)]
        _, pair = check_certificate(rec['optimum'], T + [relation], w, gam)
        _, free = check_certificate(rec['unrestricted_optimum'], T, w, gam)
        need(
            pair / 2**L == F(rec['price'])
            and free / 2**L == F(rec['unrestricted_price']),
            'both nested minima',
        )
        need(
            free / 2**L / baseline == F(rec['unrestricted_factor']),
            'exact unrestricted comparison',
        )
        if free / 2**L > baseline:
            cases.append((seed, N))
    need(
        cases == [(27, 26), (27, 28), (837799, 84)],
        'all claimed strict pointwise counterexamples',
    )
    need(COUNT == 15, 'all fifteen declared exact optimum certificates')
    return COUNT, cases


def source_fibers():
    """Check the earlier fixed-value lift and its complete source-zero repair."""
    records = json.loads((ASSETS / 'source_fibers.json').read_text())
    fixtures = json.loads((ASSETS / 'native_rows.json').read_text())
    first = {}
    for rec in records:
        if 'new_row' not in rec:
            continue
        seed, N, L = int(rec['seed']), rec['N'], rec['L']
        T, w, gam, R, _, _ = data(seed, N, L)
        old = list(
            map(
                int,
                next(
                    v
                    for v in fixtures
                    if int(v['source']) == seed and v['kind'] == rec['kind']
                )['row'],
            )
        )
        v = list(map(int, rec['lift']))
        a = list(map(int, rec['new_row']))
        t, ell, content = (
            int(rec['residual_generator']),
            int(rec['minimal_multiplier']),
            int(rec['content']),
        )
        K0 = kernel(fmpz_mat(T + [w]))
        need(gcd(*(dot(x, R) for x in K0)) == t, 'whole source-zero residual image')
        need(
            all(dot(v, z) == 0 for z in T + [w]) and dot(v, R) == t,
            'integral image generator',
        )
        need(ell == t // gcd(t, dot(old, R)), 'minimal multiplier for the chosen lift')
        need(
            [content * x for x in a]
            == [ell * x - ell * dot(old, R) // t * y for x, y in zip(old, v)],
            'complete primitive source-fiber lift',
        )
        need(
            all(dot(a, z) == 0 for z in T + [R]) and dot(a, gam),
            'useful next-window row',
        )
        need(dot(a, w) % 2 ** (L + 1) == 0, 'primitive full conductor')
        price = F(dot(list(map(abs, a)), w), 2 ** (L + 1) * abs(dot(a, gam)))
        need(price == F(rec['new_price']), 'exact selected lift price')
        check_bank(seed, a, 3, 1, rec)
        first[(seed, N)] = a
    optima = json.loads((ASSETS / 'source_zero_optima.json').read_text())
    need(
        [(int(r['seed']), r['N']) for r in optima] == [(27, 24), (837799, 80)],
        'both source fibers',
    )
    for rec in optima:
        seed, N, L = int(rec['seed']), rec['N'], rec['L']
        T, w, gam, _, _, _ = data(seed, N, L)
        a = list(map(int, rec['row']))
        basis = [list(map(int, v)) for v in rec['basis']]
        eta = list(map(F, rec['dual_subgradient']))
        need(len(a) == len(eta) == len(w) and all(len(v) == len(w) for v in basis),
             'complete source-zero certificate coordinates')
        value = F(rec['raw_optimum'])
        need(gcd(*a) == 1 and dot(a, gam) > 0, 'primitive useful source-zero row')
        need(all(dot(a, z) == 0 for z in T + [w]), 'complete source-zero constraints')
        need(
            fmpz_mat(basis).rank() == len(w) - fmpz_mat(T + [w]).rank(),
            'full rational kernel dimension',
        )
        need(all(dot(v, z) == 0 for v in basis for z in T + [w]), 'whole dual kernel')
        need(all(abs(x) <= 1 for x in eta), 'exact source-zero dual inequalities')
        need(
            all(
                dot(v, [x * y for x, y in zip(w, eta)]) == value * dot(v, gam)
                for v in basis
            ),
            'source-zero optimum lower certificate',
        )
        need(
            F(dot(list(map(abs, a)), w), dot(a, gam)) == value,
            'source-zero primal attains lower bound',
        )
        base = first[(seed, N)]
        J = int(rec['fiber_J'])
        final = list(map(int, rec['integer_fiber_row']))
        need(
            final == [x + J * y for x, y in zip(base, a)],
            'whole integral fixed-value repair',
        )
        need(
            dot(final, w) == dot(base, w) and dot(final, gam),
            'exact source value and nonzero Gamma',
        )
        price = F(dot(list(map(abs, final)), w), 2**L * abs(dot(final, gam)))
        need(
            price == F(rec['fiber_price']) and price < F(11, 9) * value / 2**L,
            'paid fixed-fiber price',
        )
        check_bank(seed, a, 3, 1, rec)
