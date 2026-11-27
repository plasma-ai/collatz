"""Full source tuning, two-ended carries and sourceful confinement controls."""

import json
from pathlib import Path

from util import (
    binary_approximations,
    binary_carries,
    binary_carry_controls,
    binary_short_lifts,
    binary_successors,
    carry_decoder,
    conductor_filters,
    pd_critical_tuning,
)
from util.common import need


def run(checker):
    audit = carry_decoder.run()
    inversion = audit['variable_returns']['inversion']
    need(
        [(r['t'], r['source'], r['center'], r['word']) for r in inversion]
        == [(5, 72, 108, '1'), (11, 92, 104, '110')],
        'actual original-pd order inversion',
    )
    need(
        [r['occupied_joint_cells'] for r in audit['joint_fixtures'][:2]] == [48, 48],
        'finite joint-bin diagnostics only',
    )
    checker.check(
        '8192 exact carry decodings and paid variable-return CRT',
        sum(r['decoded'] for r in audit['carry_decoder']) == 8192
        and len(audit['variable_returns']['crt_checks']) == 18
        and audit['quinary_nonverbatim_jump'] == [1, 5, 5],
    )
    tuned = pd_critical_tuning.run()
    checker.check(
        'same-pd-bank full source progression optima and complete content',
        [r['n'] for r in tuned] == [-221, -3551, -56821, -909141]
        and all(r['content'] == 3 for r in tuned),
    )
    data = json.loads(
        (Path(__file__).parents[1] / 'assets/binary_two_ended.json').read_text()
    )
    recursion = binary_carries.run(107, 9)
    need(
        all(
            recursion['state_failure'][side]['center']
            > 243 * recursion['rows'][9]['minimum']
            for side in ('first', 'second')
        ),
        'finite-state counterexample is outside the minimum-dependent interval',
    )
    checker.check(
        'complete two-ended recursion and the legal finite-state counterexample',
        recursion['rows'][-1]['count'] == 4**9
        and json.loads(json.dumps(recursion['state_failure']))
        == data['state_counterexample'],
    )
    controls = binary_carry_controls.run(recursion)
    checker.check(
        'source-priced carry repairs, independent minima and literal map controls',
        len(controls['independent_minima_comparisons']) == 12
        and len(controls['fixed_precision_counterexamples']) == 6
        and controls['quinary']['target'] == 881,
    )
    approximation = binary_approximations.run()
    checker.check(
        '728 integer filters, six exact approximation bridges and charged repeats',
        approximation['filters']['count'] == 728
        and approximation['filters']['minimum'] == [1, 243]
        and [r['first_approximation_escape'] for r in approximation['finite_bridge']]
        == [2, 4, 6, 8, 10, 12]
        and approximation['repetition_checks'] == 136,
    )
    torus = conductor_filters.run()
    checker.check(
        '5645 sourceful conductor filters and exact torus countertests',
        torus['sourceful_filters'] == 5645
        and torus['reduction_checks'] == 357
        and torus['minimum_width'] == [2, 243]
        and len(torus['witnesses']) == 6
        and len(torus['quinary']['witnesses']) == 4,
    )
    # The asset supplies expected integers and words, never a cached verdict.
    # Both large minima and the complete short interval are regenerated.
    minima = []
    for n in (23, 24):
        minima.extend(binary_successors.minimum(n, [107, 9, 12]))
    checker.check(
        'complete CRT successor minima at depths 23 and 24', minima == data['minima']
    )
    mu = next(r['mu'] for r in minima if r['n'] == 24 and r['target'] == 107)
    small = binary_short_lifts.run(24, mu)
    expected = data['short_interval']
    for key in ('n', 'count', 'left_extend', 'right_extend'):
        need(small[key] == expected[key], f'short-interval {key}')
    checker.check(
        'all 682 short cells at depth 24 exclude simultaneous extension',
        small['zero_lifts'] == [] and small['state_collisions'] == [],
    )
