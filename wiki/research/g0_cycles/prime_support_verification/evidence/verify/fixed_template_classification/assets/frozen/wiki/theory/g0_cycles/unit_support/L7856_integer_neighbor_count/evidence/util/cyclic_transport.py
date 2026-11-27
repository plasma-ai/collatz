"""Exact tests of source-only conductor, cyclic transport, and root saturation."""

from __future__ import annotations

import itertools
from fractions import Fraction

from .checks import require
from .pell_count import enumerate_support
from .product_lattice import matrix_of, vec
from .ternary_tests import FIX, odd_part, support


def product(pairs):
    ans = Fraction(1)
    for x, h in pairs:
        ans *= Fraction(x) ** h
    return ans


def ratio_h(states, h, m, c):
    return product(((Fraction(m * n + c, m * n), e) for n, e in zip(states, h)))


def signed_unit(r):
    return None if r == 1 else Fraction(1, r - 1)


def shifted_candidate(states, h, m, c, shift):
    k = len(states)
    X = product(((states[(i + shift) % k], h[i]) for i in range(k)))
    Y = product(((states[(i + shift + 1) % k], h[i]) for i in range(k)))
    E = sum((odd_part(m * states[(i + shift) % k] + c)[1] * h[i] for i in range(k)))
    gap = Fraction(2) ** E * Y - m * X
    if gap == 0:
        return dict(E=E, X=str(X), Y=str(Y), gap='0', valid=False)
    x = c * X / gap
    y = c * Y / gap
    valid = (
        E > 0
        and x > 0
        and (y > 0)
        and (x.denominator == 1)
        and (y.denominator == 1)
        and int(x) % 2
        and int(y) % 2
        and int(x) % m
    )
    if valid:
        require(
            m * x + c == 2**E * y, 'Exact obligation failed: m * x + c == 2 ** E * y'
        )
    return dict(
        E=E, X=str(X), Y=str(Y), gap=str(gap), x=str(x), y=str(y), valid=bool(valid)
    )


def run(data):
    out = {}
    F = FIX['R47']
    ratios = [Fraction(3 * n + 47, 3 * n) for n, e, y in F['rows']]
    require(
        all((r.numerator - r.denominator == 47 for r in ratios)),
        'Exact obligation failed: all((r.numerator - r.denominator == 47 for r in ratios))',
    )
    bounded = []
    for h in itertools.product(range(-3, 4), repeat=4):
        r = product(zip(ratios, h))
        require(
            r.denominator % 47 and (r.numerator - r.denominator) % 47 == 0,
            'Exact obligation failed: r.denominator % 47 and (r.numerator - r.denominator) % 47 == 0',
        )
        t = signed_unit(r)
        if t is not None:
            require(
                t.denominator % 47 == 0,
                'Exact obligation failed: t.denominator % 47 == 0',
            )
        if sum(h) == 1:
            bounded.append(
                dict(h=h, ratio=str(r), parameter=None if t is None else str(t))
            )
    out['R47_conductor'] = dict(
        ratios=list(map(str, ratios)), tested=7**4, weight_one=bounded
    )
    S = support(ratios)
    A = matrix_of(ratios, S)
    universe = enumerate_support(S)
    rational = []
    for t in universe['values']:
        try:
            h, free = A.gauss_jordan_solve(vec(Fraction(t + 1, t), S))
        except ValueError:
            continue
        require(free.rows == 0, 'Exact obligation failed: free.rows == 0')
        require(
            A * h == vec(Fraction(t + 1, t), S),
            'Exact obligation failed: A * h == vec(Fraction(t + 1, t), S)',
        )
        rational.append(dict(t=t, weights=list(map(str, h))))
    out['R47_division_saturation'] = dict(
        support=S, universe=universe, all_integer_parameters=rational
    )
    states = [143, 215, 323, 485, 91, 137, 103]
    h = [1, 1, 0, 0, -1, 0]
    direct = []
    for shift in [0, 1]:
        vals = states[shift : shift + len(h)]
        r = ratio_h(vals, h, 3, 1)
        t = signed_unit(r)
        direct.append(dict(states=vals, ratio=str(r), parameter=str(t)))
    require(
        direct[0]['parameter'] == '4521',
        "Exact obligation failed: direct[0]['parameter'] == '4521'",
    )
    out['ordinary_shift_failure'] = direct
    for name in ['T1', 'M5', 'M17', 'F13', 'F17', 'F1']:
        F = FIX[name]
        states = [n for n, e, y in F['rows']]
        k = len(states)
        hits = []
        shift_failures = []
        for a, b in itertools.combinations_with_replacement(range(k), 2):
            for c_ in range(k):
                h = [0] * k
                h[a] += 1
                h[b] += 1
                h[c_] -= 1
                if sum((abs(z) for z in h)) == 1:
                    continue
                cand = [
                    shifted_candidate(states, h, F['mult'], F['c'], j) for j in range(k)
                ]
                if all((r['valid'] for r in cand)):
                    hits.append(dict(h=h, shifts=cand))
                elif cand[0]['valid']:
                    shift_failures.append(dict(h=h, shifts=cand))
        twists = []
        for q in [1, 2]:
            d = k * q - 1
            for j in range(k):
                h = [q] * k
                h[j] -= d
                require(sum(h) == 1, 'Exact obligation failed: sum(h) == 1')
                cand = shifted_candidate(states, h, F['mult'], F['c'], 0)
                twists.append(dict(q=q, index=j, power=d, h=h, candidate=cand))
        out[name] = dict(
            states=states,
            nontrivial_fully_integral_triple_shifts=hits,
            integral_start_with_failed_shift=shift_failures,
            period_twists=twists,
        )
    return out
