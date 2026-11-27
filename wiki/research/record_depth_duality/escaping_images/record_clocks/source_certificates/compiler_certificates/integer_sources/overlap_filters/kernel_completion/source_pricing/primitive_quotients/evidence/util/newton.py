"""Checks retaining the original source through Newton-order extension."""

from __future__ import annotations

from itertools import product

from .native import cone_tests, dyadic_tests, native, need, table, weights


def check_newton(quick):
    if not quick:
        result = cone_tests()
        need(result['checks'] == 27369, 'complete negative-source count')
        need(
            [r['count'] for r in result['stats']] == [12, 66, 297, 1267, 5115, 20612],
            'per-order negative-source cover',
        )
        witnesses = result['witnesses']
        need(
            witnesses['normalized_order_increases']['g'] == 9664,
            'increasing normalized-budget witness',
        )
        need(
            witnesses['normalized_order_decreases']['g'] == 10222822336,
            'decreasing normalized-budget witness',
        )
        need(
            witnesses['shift_cost_decreases']['g'] == 223352,
            'shift-cost counterexample',
        )
    dyadic = dyadic_tests()
    need(
        len(dyadic['polynomials']) == 9 and len(dyadic['actual_sources']) == 35,
        'dyadic polynomial and native guard domains',
    )
    k, width = 15, 16
    modulus = 8**width
    w = weights(k)
    count = accepted = 0
    for pattern in product((0, 1), repeat=4):
        e = [int(z < 0) for z in w]
        for j, digit in zip((0, 4, 8, 12), pattern):
            e[j] = digit
        credit = -sum(z * digit for z, digit in zip(w, e))
        need(
            credit > 8 * modulus,
            'all negative residues affordable inside this cylinder',
        )
        for residue in range(8):
            a = residue - 8
            g = credit + modulus * a
            ee, states = native(g, 40)
            need(
                g > 0 and ee[:width] == e, 'prescribed local signature at one original'
            )
            f = [v - u for u, v in zip(states, states[1:])]
            need(table(f)[k][0] == a < 0, 'original negative Newton coefficient')
            digit = (-a - sum(z * bit for z, bit in zip((1, 4, 6, 4), pattern))) % 8
            need((digit <= 1) == (len(ee) > width), 'exact next-digit guard')
            if digit <= 1:
                need(ee[width] == digit, 'same-original continuation digit')
                accepted += 1
            count += 1
    need(count == 128 and accepted == 32, 'complete local signature cover')
