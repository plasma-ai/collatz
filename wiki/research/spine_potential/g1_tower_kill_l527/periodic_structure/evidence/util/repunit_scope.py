"""Check declared finite outcomes after the seven legs recompute their domains.

Only the evidence entry point runs this leg: output is never an input fixture
or a substitute for rerunning the preceding arithmetic checks.
"""
from __future__ import annotations

import json
from pathlib import Path

from checks import check

root = Path(__file__).resolve().parent.parent / 'output'


def read(name):
    return json.loads((root / (name + '.json')).read_text())


x = read('factor_checks')
check(x['inverse_identity']['cases'] == 5400, '5400 all-parity identities')
check(
    [r['minbank_upper'] for r in x['cells']] == [1, 1, 10, 2, 13, 1],
    'six complete minimum-bank bounds',
)
check(all(not r['cycles'] for r in x['cells']), 'six declared clock absences')
check(all(r['cycles'] for r in x['controls']), 'five positive control clocks')
x = read('full_factor_test')
for name, clocks, odd, even in [
    ('native', 1498, 0, 0),
    ('neg3', 1520, 4, 5),
    ('five', 1072, 8, 6),
]:
    row = x['counts'][name]
    check(
        row['clocks'] == clocks and row['sign_cases'] == 2 * clocks,
        name + ' distinct-factor domain',
    )
    check(
        row.get('exact_11', 0) == odd and row.get('exact_00', 0) == even,
        name + ' exact parity outcomes',
    )
    check(
        row.get('exact_and_small', 0) == 0,
        name + ' no exact small product in this domain',
    )
check(
    not x['cycles'] and x['split_identity_pairs'] == 2048,
    'split identities and empty finite cycle output',
)
x = read('repunit_factors')
for name, inputs, clocks in [
    ('native', 923, 797),
    ('neg3', 923, 806),
    ('five', 486, 406),
]:
    row = x['counts'][name]
    check(
        row['repunit_inputs'] == inputs and row['combined_clocks'] == clocks,
        name + ' whole-block repunit domain',
    )
    check(row.get('exact_and_small', 0) == 0, name + ' finite whole-block absence')
check(not x['cycles'], 'no whole-block finite cycles')
x = read('formal_and_tail')
for key, expected in [
    ('formal_cases', 112),
    ('nondegenerate_equalities', 57),
    ('singleton_equalities_outside_repetition_forms', 9),
    ('nonintegral_trace_checks', 512),
]:
    check(x[key] == expected, key)
x = read('clock_intervals')
for name, intervals, clocks in [
    ('native', 143, 4739),
    ('neg3', 99, 1716),
    ('five', 109, 13625),
]:
    row = x['counts'][name]
    check(
        row['nonempty_clock_intervals'] == intervals and row['clock_cases'] == clocks,
        name + ' complete whole-block clock domain',
    )
    check(
        row['global_cap_below_initial_modulus'] == intervals,
        name + ' whole-block cap condition',
    )
    check(row.get('arithmetic_pass', 0) == 0, name + ' whole-block arithmetic absence')
check(len(x['decoder_controls']) == 4, 'four independent decoder controls')
x = read('partial_power')
for name, inputs, intervals, clocks, passes in [
    ('native', 2944, 550, 14096, 0),
    ('neg3', 2816, 450, 3395, 1),
    ('five', 1536, 217, 12779, 1),
]:
    row = x['counts'][name]
    check(
        (row['repunit_inputs'], row['nonempty_intervals'], row['clock_cases'])
        == (inputs, intervals, clocks),
        name + ' complete partial-power domain',
    )
    check(
        row['global_cap_below_initial_modulus'] == intervals,
        name + ' partial-power cap condition',
    )
    check(
        row.get('arithmetic_pass', 0) == passes
        and row.get('decoder_cycle', 0) == passes,
        name + ' partial-power arithmetic and full-decoder counts',
    )
check(len(x['successes']) == 2, 'exactly two partial-power controls')
x = read('interface_checks')
check(
    x['counts']
    == dict(
        first_drop_above_floor=11332,
        first_drop_cases=26962,
        first_drop_below_floor=15630,
        modular_recurrence_cases=8256,
        rational_recurrence_cases=129,
        partial_split_tail_anchors=5,
    ),
    'full first-drop and recurrence domains',
)
check(
    set(map(int, x['carry_counts'])) == set(range(-2, 8)),
    'all ten signed carry values occur',
)
print('Recomputed finite repunit and formal-alphabet scopes agree.')
