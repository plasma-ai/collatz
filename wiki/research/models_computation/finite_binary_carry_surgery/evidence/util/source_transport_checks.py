"""Exact retained checks for size gates, source corrections and row transport.

All fixtures and finite ranges are constructed here or in the sibling helpers.
No success report or external file is an input. This adds roughly one minute
to the owner's full evidence on an ordinary workstation.
"""

from __future__ import annotations

from tools import Checker

from .coefficient_transport import (
    cyclotomic_test,
    exceptional_pattern_test,
    formal_order_test,
    four_integer_controls,
    local_checks,
    small_charpolynomial_tests,
    trace_growth,
)
from .corrected_gap_graphs import test as gap_graph_tests
from .correction_costs import analyze_fixture, transport_tests, unit_path_cost_test
from .local_gap_checks import bounded_width_repair, negative_mean, normal_form
from .row_rebasing import (
    canonical_winding,
    coefficient_return_counterexample,
    lifted_cycles,
    proportional_multirow,
)
from .selection_probe import (
    fixture_tests,
    nearcritical_tests,
    negative_templates,
    small_word_tests,
)
from .size_gate_controls import run_checks as size_gate_checks


def run_checks(checker: Checker) -> None:
    """Check every finite scope stated on the source-transport pages."""
    gates = size_gate_checks()
    checker.check(
        'complete native size-gate controls and unit starts 1 through 56',
        [row.get('s') for row in gates] == [71, 2617, None],
    )
    normal = normal_form()
    fixture_tests()
    checker.check(
        'matched-block normal form and missing output-parity counterexamples',
        normal['mean_without_parity'] == ['2', '13/2']
        and normal['native_mean_without_parity'] == ['17', '107/2'],
    )
    near = nearcritical_tests()
    small = small_word_tests()
    checker.check(
        'Christoffel and complete short-necklace scope checks',
        (near['count'], tuple(near['last'])) == (1261, (1999, 1261))
        and (small['necklaces'], small['narrow'], small['nonbalanced_width_below_4'])
        == (2573, 10, 18),
    )
    width = bounded_width_repair()
    checker.check(
        'high-minimum nonbalanced width-below-four counterexample',
        (width['s'], min(width['labels']), max(width['labels']))
        == (5077565, 528284879, 1722977578),
    )
    templates = negative_templates()
    negative = negative_mean()
    checker.check(
        'negative-template means preserve local unit rows but do not close',
        [row['d'] for row in templates] == [-1, -1, -139]
        and (negative['source_endpoint'], negative['output_endpoint']) == (4357, 2170)
        and negative['output'][0] == 2031,
    )
    gap = gap_graph_tests()
    transport = transport_tests()
    unit = unit_path_cost_test()
    checker.check(
        'integer gap correction, native branch obstruction and unit cost increase',
        (gap['gap_counterexample']['naive'], gap['gap_counterexample']['actual'])
        == (6, 8)
        and (transport['checks'], transport['switched']) == (43038, 21919)
        and unit['maximum'] == 4616,
    )
    expected = {5: (7, 13), 13: (1, 3), 119: (7, 8), 283: (9, 13)}
    targets = {5: 23, 13: 227, 119: 161, 283: 53}
    observed = {}
    for s, start in [(5, 19), (13, 131), (119, 125), (283, 821)]:
        fixture = analyze_fixture(s, start)
        observed[s] = tuple(
            next(
                row['bound']
                for row in variant['heavy_outputs']
                if row['min'] == targets[s]
            )
            for variant in fixture['variants']
        )
    for s, start in [(5, 23), (71, 3985), (2617, 10339)]:
        fixture = analyze_fixture(s, start)
        checker.check(
            f'complete smaller-heavy-output exclusion for offset {s} source {start}',
            all(not v['heavy_outputs'] for v in fixture['variants']),
        )
    checker.check(
        'exact optimal complete-cycle correction costs through 64', observed == expected
    )
    checker.check('integer multirow transport fixtures', local_checks() == 7514)
    checker.check(
        'all binary source-pattern monodromies through length nine',
        small_charpolynomial_tests() == 1004,
    )
    checker.check(
        'all exceptional-sector dimensions through length nine',
        exceptional_pattern_test() == {0: 818, 2: 186},
    )
    controls = four_integer_controls()
    checker.check(
        'multirow law on the four specified integer controls',
        [row['checks'] for row in controls] == [20, 297, 119, 119],
    )
    order = formal_order_test()
    sector = cyclotomic_test()
    checker.check(
        'scalar order defect and exact exceptional height lattice',
        order['difference'] == '1/4'
        and sector['heights'] == [17, 85]
        and sector['cycles'] == [[85, 187, 340, 170], [119, 238]],
    )
    growth = trace_growth(283, 821, 53)
    trace_growth(119, 125, 161)
    checker.check(
        'unrepaired coefficients can grow on a fixed bounded output cycle',
        [row['l1'] for row in growth['checkpoints']]
        == [36, 1000, 44185, 374868, 31158661, 1024599989, 14291110367, 600331418679],
    )
    sparse = [
        lifted_cycles(s, start, target)
        for s, start, target in [
            (5, 19, 23),
            (13, 131, 227),
            (119, 125, 161),
            (283, 821, 53),
        ]
    ]
    checker.check(
        'complete phase and full-congruence sparse classes through correction 64',
        [row['states'] for row in sparse] == [5, 243, 566, 2509]
        and sparse[0]['best'][0]['bound'] == 7
        and all(row['cycles_count'] == 0 for row in sparse[1:]),
    )
    multi = proportional_multirow()
    fail = coefficient_return_counterexample()
    checker.check(
        'bounded multirow repair and actual coefficient-return nonclosure',
        (multi['steps'], multi['max_norm'], multi['max_correction']) == (24, 10, 10)
        and (fail['start'], fail['end'], fail['scalar_change']) == (198, 211, 1),
    )
    lifts = [canonical_winding(13, 131, 227), canonical_winding(119, 125, 161)]
    checker.check(
        'exact row-rebased integer lifts with every phase cap and full closure',
        [(row['winding'], row['steps']) for row in lifts] == [(3, 24), (3685, 114235)],
    )
