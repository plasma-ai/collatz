"""Replay retained return witnesses without rerunning their discovery search."""

import json
from math import gcd
from pathlib import Path

from .arithmetic import integral_root, valuation
from .checks import require
from .canonical_seeds import (
    critical_word_check, excursion_checks, lattice_countermodels, residue_checks,
)
from .periodic_forms import (
    constants, content_example, critical_identification, finite_checks, sparse_exact,
)
from .recurrence_bounds import defect_checks, finite_state_checks
from .recurrence_defects import condensation, repeated_word, zero_gaps
from .return_borders import Border, one_case, sources
from .return_minors import validate


def canonical_checks():
    require(residue_checks() == 6138, 'all short canonical quotient cases')
    require(len(lattice_countermodels()) == 8, 'large-residue small-vector examples')
    require(excursion_checks()['anchors'] > 30, 'declared excursion prefix')
    require(critical_word_check()['length'] == 4096, 'exact critical prefix length')
    return True


def normalization_checks():
    count, controls = validate()
    require(count == 204 and len(controls) == 42, 'arbitrary minor and control ranges')
    return True


def recurrence_checks():
    require(finite_state_checks() == 216, 'finite-state window range')
    require(len(defect_checks()) == 34, 'first-defect conversion range')
    require(len(repeated_word()) == 24, 'fixed-seed repetition examples')
    require(sum(row['checks'] for row in condensation()) == 128, 'condensation range')
    gaps = zero_gaps()
    require(sum(row['forced'] for row in gaps['cases']) == 35, 'forced sparse zero minors')
    require([row['s'] for row in gaps['cases'] if not row['zero']]
            == [3, 4, 48, 49, 50, 51, 52, 53], 'declared nonzero sparse minors')
    return True


def periodic_checks():
    require(finite_checks() == 480, 'all periodic-prefix and control cases')
    sparse = sparse_exact()
    require([row['precision'] for row in sparse] == [50, 9462], 'exact sparse mismatch valuations')
    require([row['surplus'] for row in sparse] == [47, 9407], 'sparse primitive surpluses')
    require({'cut': 1, 'period': 8, 'first_mismatch': 26} in critical_identification(),
            'critical periodic-continuation identification')
    require(constants()['cylinder_cases'] == 120, 'partial-block cylinder calibration')
    require(content_example()['delta'] == 5, 'explicit content-sensitive border identity')
    return True


def witness_checks():
    records = json.loads((Path(__file__).parents[1] / 'assets' / 'return_minor_lifts.json').read_text())
    require(len(records) == 53, 'all declared retained lifts are present')
    tapes = sources()
    engines = {name: Border(tape) for name, tape in tapes.items()}
    seen = set()
    for record in records:
        name, witness = record['source'], record['witness']
        engine = engines[name]
        total = [0, 0]
        common = record['common_precision']
        require(bool(witness['terms']), 'nonempty integral lift')
        for term in witness['terms']:
            form = engine.minor(term['R'], term['C'])
            require(not form['zero'], 'retained input form is nontrivial')
            require((form['A'], form['B']) == (term['A'], term['B']), 'recomputed primitive input')
            precision = max(form['M'], form['ell'])
            require(precision >= term['precision'], 'every claimed input precision is certified')
            require(term['factor'] == 1 << max(0, common - term['precision']),
                    'correct common-precision multiplier')
            for i, key in enumerate(('A', 'B')):
                total[i] += term['weight'] * term['factor'] * form[key]
        content = gcd(*total)
        require(content == witness['content'], 'complete content of the exact integral combination')
        require(max(abs(term['weight']).bit_length() for term in witness['terms'])
                == witness['max_lift_bits'], 'declared integral lift coefficient size')
        pair = tuple(value // content for value in total)
        require(pair == (witness['A'], witness['B']), 'literal combination gives the retained pair')
        precision = common - valuation(content)
        require(precision == witness['precision'], 'all even content is charged')
        require(not integral_root(*pair), 'witness has no positive integer root')
        height = abs(pair[0]) + abs(pair[1])
        require(precision - height.bit_length() == witness['surplus'], 'conservative dyadic surplus')
        actual = engine.tape.actual
        if actual is not None:
            value = pair[0] * actual + pair[1]
            require(value and valuation(value) >= precision, 'nonzero witness at the fixed integer')
            require(1 << max(0, precision) <= actual * height, 'fixed-integer consumer')
        if record['family'] == 'border':
            key = (name, record['order'], *record['borders'])
            if key not in seen:
                one_case(engine, record['order'], *record['borders'])
                seen.add(key)
    return True


def run(checks):
    groups = (
        ('canonical seed quotients, formal sources and lattice countermodels', canonical_checks),
        ('204 generalized minors and 42 control minors', normalization_checks),
        ('recurrence states, first defects and sparse zero intervals', recurrence_checks),
        ('periodic certificates, exact mismatches and bounded-repetition controls', periodic_checks),
        ('53 retained return lifts and their border identities', witness_checks),
    )
    for name, check in groups:
        try:
            checks.check(name, bool(check()))
        except Exception as error:
            checks.check(name, False, f'{type(error).__name__}: {error}')
