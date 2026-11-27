"""Recheck complete normal-cut norms, finite optima and specialization repairs.

Run from the repository root with:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/evidence/main.py

The default checks all 21 carry cases, six projected pairs, eight two-row
combinations, 145 quadratic forms and the declared finite controls. --quick
omits the largest carry cuts and the quadratic grid. Exact integer/rational
arithmetic uses python-flint and the retained automatic-interpolation helpers.
Float displays are excluded from certificate comparisons. Finite tests do not
prove cofinal gain growth or positive-integer realization of a formal word.
See _index.md for input coverage, runtime and the mathematical bridge.
"""

from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import audit
import carry_span
import check_normal
import combine
import quadratic
import specialize
from common import CHECKS


def read(name):
    with gzip.open(HERE / 'assets' / (name + '.json.gz'), 'rt') as stream:
        record = json.load(stream)
    if isinstance(record, dict) and 'row_assets' in record:
        rows = []
        for filename in record.pop('row_assets'):
            with gzip.open(HERE / 'assets' / filename, 'rt') as stream:
                rows.append(json.load(stream))
        record['rows'] = rows
    return record


def exact_data(value):
    """Drop diagnostic floats; preserve every exact coefficient and obligation."""
    if isinstance(value, dict):
        return {k: exact_data(v) for k, v in value.items() if not isinstance(v, float)}
    if isinstance(value, (list, tuple)):
        return [exact_data(v) for v in value]
    return value


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check('two-coordinate exhaustive controls', combine.controls() == 90)
    checker.check(
        'coefficient-space minimization controls', carry_span.check_shortest() == 120
    )
    normals = check_normal.check()
    checker.check(
        'direct kernel dimensions and normal spans',
        normals['direct_dimension_checks'] == 224
        and normals['normal_full_kernel_checks'] == 95,
    )

    plan = [(kind, N) for kind in ('tm', 'quadratic') for N in (200, 400, 800, 1600)]
    plan += [('burst', N) for N in (200, 400)]
    plan += [(kind, N) for kind in ('seed7', 'minus5', 'five13') for N in (40, 80, 160)]
    plan += [('seed63728127', N) for N in (129, 152)]
    if args.quick:
        plan = [(kind, N) for kind, N in plan if N <= 200]
    for kind, N in plan:
        expected = read(f'carry_span_{kind}_{N}')
        actual = carry_span.case(kind, N)
        checker.check(
            f'{kind} N={N}: full lift, source valuation and exact minimum',
            exact_data(actual) == exact_data(expected),
        )

    for n in (12, 20, 40):
        for N in (1, 2):
            expected = read(f'specialize_n{n}_N{N}')
            actual = specialize.case(n, N)
            checker.check(
                f'projected pair n={n}, N={N}: polynomial gcd and resultant',
                exact_data(actual) == exact_data(expected),
            )

    combinations = read('combination_costs')
    checker.check(
        'three synthetic root-capture controls',
        exact_data(combine.capture_controls())
        == exact_data(combinations['capture_controls']),
    )
    for expected in combinations['cases']:
        depths = (
            combine.forms.depths('tm', 1000)
            if expected['name'].startswith('tm_')
            else quadratic.quad
        )
        actual = combine.run_case(
            expected['name'], depths, expected['first'], expected['second']
        )
        checker.check(
            expected['name'] + ': primitive Bezout lift and charged optimum',
            exact_data(actual) == exact_data(expected),
        )

    checker.check(
        'quadratic tail and positional H1 identities',
        quadratic.check_tail_reduction()['tail_cases'] == 30,
    )
    chains = quadratic.chain_test()
    checker.check(
        'tail-chain equations duplicate the scalar equations',
        len(chains) == 32 and sum('rank' in row for row in chains) == 20,
    )
    rows = read('quadratic_forms')
    checker.check('quadratic grid coverage', len(rows) == 145)
    selected = rows if not args.quick else [row for row in rows if row['N'] <= 2]
    for expected in selected:
        actual, _, _ = quadratic.local_form(
            quadratic.quad, expected['anchor'], expected['N'], expected['L']
        )
        if exact_data(actual) != exact_data(expected):
            raise ValueError('quadratic original-prefix certificate differs')
    checker.check(
        'quadratic coefficient, gcd and exact valuation certificates', bool(selected)
    )
    for n in (8, 10):
        quadratic.two_place(
            next(
                row for row in rows if row['anchor'] == n and row['N'] == row['L'] == 2
            )
        )
    checker.check('rational parity controls', audit.rational_controls() == 8184)
    checker.check(
        'signed cycles and seed-seven Delta',
        audit.signed_controls()['cycle_steps'] == 10,
    )
    checker.check('dyadic finite jet rank tests', len(audit.hybrid_jets()) == 9)
    checker.check('internal exact obligations executed', CHECKS.passed)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
