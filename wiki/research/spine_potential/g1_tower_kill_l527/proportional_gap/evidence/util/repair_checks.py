"""Finite repairs and countermodels; none is a cofinal obstruction theorem."""

from __future__ import annotations

from itertools import combinations
from math import comb

from flint import fmpz

from . import (
    cofactor_filters,
    core,
    derivative_formal,
    derivative_pairs,
    field_descent,
    rectangular,
)
from .affine_norm import require, v2
from .derivative_checks import hnf, rows_of, value


def check_profile(checker):
    n = 4
    aa, bb = core.sequence(3, 1, 10, 110)
    precision = 20000
    rho = fmpz(core.bank(3, 1, 10, precision))
    lower = rectangular.clocks(n)
    kk = lower(tuple(range(n, 2 * n)))
    rows = []
    for jj in combinations(range(2 * n), n):
        pp = rectangular.primitive_minor(aa, bb, n, jj)
        rows.append([c << (kk - lower(jj)) for c in pp])
    matrix = hnf(rows)
    profile = [precision] * 5
    for row in rows_of(matrix):
        for j in range(5):
            derivative = [comb(k, j) * row[k] for k in range(j, 5)]
            if any(derivative):
                profile[j] = min(profile[j], value(derivative, rho, precision))
    require(profile == [12067, 7552, 4081, 1604, 0], 'full degree-four Taylor profile')
    require(
        v2(matrix.det()) == 25326 and sum(profile) == 25304,
        'Taylor envelope misses coupled index',
    )
    checker.check('actual full minor lattice has 22 additional dyadic index bits', True)
    t0 = max(0, max((10 - order + j - 1) // j for j, order in ((1, 10), (2, 0))))
    checker.check('translation-radius shortcut countermodel', t0 == 5 and t0 > 10 - 10)
    nodes = [
        (206 + 13 * r + 3 * eps, -155 - 10 * r) for r in range(10) for eps in (0, 1)
    ]
    reflected = [(130 - x, -100 - y) for x, y in nodes]
    invariant = lambda xy: 100 * xy[0] + 130 * xy[1]
    require(
        {invariant(z) for z in nodes} == {450, 750}, 'original reflection invariants'
    )
    require({invariant(z) for z in reflected} == {-450, -750}, 'reflected invariants')
    for x in nodes:
        for y in reflected:
            dx, dy = x[0] - y[0], x[1] - y[1]
            require(
                not (dy % -100 == 0 and dx == (dy // -100) * 130),
                'reflected point classes must be distinct',
            )
    checker.check('400 cross-class tests for literal bilateral reflection', True)


def run(checker, quick):
    check_profile(checker)
    expected = {
        1: (114, 1024),
        2: (268, 2617),
        3: (464, 4788),
        4: (702, 7536),
        8: (2110, 24415),
    }
    for ns in (1, 2) if quick else (1, 2, 3, 4, 8):
        result = field_descent.approximation(ns, 5 * ns)
        require(
            (result['V'], result['H']) == expected[ns],
            'complete field descent value and norm',
        )
        checker.check(
            f'field order={ns}: simultaneous annihilation, projection and primitive value-height',
            True,
        )
    for a, eta, margin in ((3, -1, -2349), (5, 1, -3566)):
        result = field_descent.approximation(2, 10, a, eta)
        require(result['margin'] == margin, 'field-descent control')
    checker.check('field descent sign and multiplier controls', True)

    expected_filters = {
        2: ((291, 961), (492, 5404)),
        4: ((2162, 4422), (2460, 15514)),
        6: ((6976, 11828), (7359, 31759)),
    }
    for n in (2, 4) if quick else (2, 4, 6):
        results = cofactor_filters.run(n, 4, (0, 1))
        for r, expected in zip((1, 4), expected_filters[n]):
            row = next(z['result'] for z in results if z['s'] == 0 and z['R'] == r)
            require(
                (row['V'], row['H']) == expected,
                'complete q-filter denominator and norm',
            )
        require(
            all(z['result']['margin'] < 0 for z in results),
            'negative finite q-filter margins',
        )
        checker.check(f'n={n}: all q-cofactor filters R=0,...,4 at s=0,1', True)
    for a, eta in ((3, -1), (5, 1)):
        results = cofactor_filters.run(4, 4, (0, 1), a, eta)
        require(all(z['result']['margin'] < 0 for z in results), 'q-filter controls')
    checker.check('q-cofactor sign and multiplier controls', True)

    result = derivative_formal.run(2, 1)
    require(
        result['complete'] and result['steps'] == 5,
        'bounded monomial reduction terminal condition',
    )
    best = max(
        z['result']['margin']
        for z in result['final']
        if z['label'] and not z['result']['zero']
    )
    require(best == -13, 'monomial reduction odd margin')
    checker.check('degree-two formal monomial reductions and complete norms', True)
    if quick:
        return
    for coset, maxnew, attempts, reductions in (
        (False, 120, 3059, 79931),
        (True, 80, 80, 100),
    ):
        result = derivative_pairs.run(2, 1, maxnew, coset)
        require(
            result['added'] == maxnew
            and result['attempts'] == attempts
            and result['reductions'] == reductions,
            'bounded critical-pair domain replay',
        )
        require(result['best']['margin'] == -13, 'critical-pair best odd margin')
        require(not result['complete'], 'bounded first test is not a complete basis')
        if not coset:
            require(
                sum(row['label'] for row in result['history']) == 7,
                'new odd critical-pair count',
            )
        checker.check(
            f'coset_priority={coset}: exact bounded critical-pair repair and odd characters',
            True,
        )
