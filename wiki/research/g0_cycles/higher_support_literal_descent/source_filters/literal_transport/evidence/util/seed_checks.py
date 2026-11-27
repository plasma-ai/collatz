"""Check the declared arithmetic domains and literal source expressions."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from functools import cache
from math import gcd, prod
from pathlib import Path

from . import common as C, cubic_probes, seed_hulls, seed_orbits, seed_probes
from .convolution import literal, period

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def expected(group):
    return json.loads((ASSETS / 'seed_domains.json').read_text())[group]


def normalized(value):
    return json.loads(json.dumps(value))


@cache
def validate_sources():
    for name, w, m, b in seed_probes.CONTROLS:
        X = literal(w, m, b)
        C.need(
            period(w) == len(w) == len(set(X)), name + ' original source is primitive'
        )
        C.need(
            len({x.denominator for x in X}) == 1 and gcd(X[0].denominator, m) == 1,
            name + ' conductor is fixed by literal iteration',
        )


def compare(rows, group):
    validate_sources()
    wanted = expected(group)
    C.need(len(rows) == len(wanted), 'complete declared ' + group + ' source list')
    for row, reference in zip(rows, wanted):
        actual = normalized(row)
        if group in ('crt', 'orbits'):
            actual['seeds'] = sorted(actual['seeds'], key=Q)
        if group == 'quadratic':
            actual['tests'] = [
                {key: test[key] for key in ('repaired', 'statistics', 'denominators')}
                for test in actual['tests']
            ]
        if group == 'cubic_simultaneous':
            actual['graph_statistics'] = actual['full_bounded_graph']['statistics']
        for key, value in reference.items():
            C.need(actual[key] == value, group + ' exact ' + row['name'] + ' ' + key)


def algebra():
    C.need(len(seed_probes.conductor()) == 16, 'sixteen full-conductor certificates')
    C.need(
        len(seed_probes.retained_conductor()) == 6, 'six retained conductor projections'
    )
    result = seed_probes.polynomial()
    C.need(
        len(result['formal_quadratics']) == 10,
        'all native and rational polynomial controls',
    )
    C.need(
        len(seed_probes.resonances()) == 2,
        'complete quadratic and cubic resonance domains',
    )


def windows():
    compare(seed_probes.pencils(), 'pencils')
    compare(seed_probes.planes(), 'planes')


@cache
def crt():
    rows = seed_probes.crt_quadratic()
    compare(rows, 'crt')
    return rows


def witnesses():
    rows = json.loads((ASSETS / 'arithmetic_returns.json').read_text())
    C.need(len(rows) == 3, 'two quadratic witnesses and one genuine cubic witness')
    for row in rows:
        w = tuple(row['source'])
        X = literal(w, 3, 1)
        E = row['expression']
        value = sum(prod(X[i] for i in inds) for inds in E['positive_products'])
        value -= sum(prod(X[i] for i in inds) for inds in E['negative_products'])
        if 'alpha' in E:
            value += E['alpha'] * X[E['quadratic_phase']] ** 2
        i, j = E['gap']
        value += E['coefficient'] * (X[i] - X[j])
        y = E['sign'] * value / 2 ** E['shift']
        C.need(y == Q(row['seed']), 'actual arithmetic source relation')
        path, cycle, outside = seed_hulls.trace(y, 3, 1, max(X))
        C.need(outside is None, 'full literal bounded return')
        C.need(list(map(str, cycle)) == row['cycle'], 'exact target phases')
        C.need(
            list(map(str, path[: -len(cycle)])) == row['transient'],
            'exact transient phases',
        )
        target = tuple(row['target'])
        C.need(
            literal(target, 3, 1) == cycle,
            'all target valuations and closing seam',
        )
        C.need(
            period(target) > 1 and (period(target), max(cycle)) < (period(w), max(X)),
            'rank below the original primitive source',
        )
        C.need(
            X[0].denominator == 13 * 186793 and cycle[0].denominator == 13,
            'actual conductor cancellation',
        )
        if 'source_phases' in row:
            C.need(
                list(map(str, X)) == row['source_phases'],
                'independently reconstructed source',
            )
            C.need(
                [seed_orbits.v2((3 * z + 1).numerator) for z in path[: -len(cycle)]]
                == row['transient_exponents'],
                'every transient valuation',
            )
        if 'alpha' in E:
            P, pos, neg, leading = seed_hulls.first_cubic(X, w, 3)
            C.need(
                pos == (14, 14, 14) and neg == (3, 12, 12),
                'first genuine cubic resonance',
            )
            C.need(
                leading == -Q(X[0].denominator * 3**27, 2**51) != 0,
                'nonzero formal cubic coefficient',
            )
            C.need(P % X[0].denominator == 0, 'initial cubic conductor congruence')
    X = literal((1,) * 12 + (2, 3, 7), 3, 1)
    C.need(X[1] ** 2 - X[0] * X[2] == (X[0] + 1) / 4, 'quadratic collapse is explicit')
    C.need(
        5 * 186793 * (X[1] - X[0]) / 4096 == Q(10305, 13),
        'same finite value has an affine relation',
    )


def seeds():
    compare(seed_probes.quadratic_seeds(), 'quadratic')
    crt()
    witnesses()


def orbits():
    C.need(
        seed_orbits.selftest() == {'exact_parameter_tests': 6156},
        'signed finite-orbit comparison domain',
    )
    compare(seed_orbits.run(), 'orbits')
    compare(seed_hulls.original_seed_hulls(crt()), 'hulls')


def cubics():
    compare(cubic_probes.run(), 'cubic_sequential')
    compare(seed_hulls.cubic(), 'cubic_simultaneous')
    witnesses()
