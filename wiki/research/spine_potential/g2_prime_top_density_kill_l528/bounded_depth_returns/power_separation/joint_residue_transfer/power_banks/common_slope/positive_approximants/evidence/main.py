"""Exact checks of positive approximants, paid filters and scalar limits.

Full deterministic mode, expected under a minute. Uses integers and rational
arithmetic for obligations; floating logarithms only display diagnostics.
Does not verify the infinite theorem, any imported valuation theorem, uniform
selection, the power boundary, or unrestricted H2. Output is disposable.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from util import checking, filters, height, pade, scalar

from tools import Checker, evidence_parser


def selection_witnesses():
    x = Fraction(128, 243)
    records = []
    cases = (
        (
            '1001011010110011',
            [1, 0, -1, -3],
            [1, 0, -1, -4],
            6,
            Fraction(4076139, 1978987),
        ),
        (
            '000101100',
            [0, 0, 0, 1, -2],
            [1, -2, -1, 1, 3],
            9,
            Fraction(-27262976, 160919697),
        ),
        (
            '000101100',
            [0, 0, 0, 1, -3],
            [1, -3, -1, 2, 4],
            8,
            Fraction(295698432, 897697007),
        ),
    )
    for code, numerator, denominator, order, expected in cases:
        conv = filters.convolution(denominator, tuple(map(int, code)))
        for j in range(order):
            wanted = numerator[j] if j < len(numerator) else 0
            checking.require(conv[j] == wanted, 'exact matched coefficient')
        ax = sum((c * x**j for j, c in enumerate(numerator)), Fraction(0))
        bx = sum((c * x**j for j, c in enumerate(denominator)), Fraction(0))
        checking.require(bx != 0 and ax / bx == expected, 'exact evaluated sign')
        checking.require(
            scalar.val(bx.numerator) == scalar.val(bx.denominator),
            'evaluated denominator is a two-adic unit',
        )
        word = ''.join('23' if bit == '1' else '32' for bit in code)
        original_n = scalar.realise_word(word)
        records.append(
            dict(
                code=code, order=order, value=str(expected), original_N=str(original_n)
            )
        )
    checking.require(
        records[0]['original_N'] == '261030139826440130462109128529553670',
        'anchored power source',
    )
    checking.require(
        records[1]['original_N'] == records[2]['original_N'] == '408986155237754265140',
        'same source for sign repair',
    )
    return records


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = {}
    legs = (
        ('fixed_source_cylinders', scalar.fixed_source_cylinders),
        ('nonanalytic_repetition', scalar.nonanalytic_repetition),
        ('three_primitive_interpolations', scalar.primitive_period_interpolation),
        ('one_root_unbounded_precision', scalar.root_count_is_not_valuation_bound),
        ('boxed_height_counterexamples', scalar.shortest_height_audit),
        ('exact_minimum_height', height.run),
        ('ordinary_source_height', scalar.ordinary_height_repairs),
        ('native_controls', scalar.controls),
        ('recurrence_filters', filters.finite_filter_tests),
        ('dyadic_filter_cost', filters.dyadic_filter_audit),
        ('unit_multiplier_repair', filters.unit_multiplier_repair),
        ('fixed_original_filter_transport', filters.fixed_original_tests),
        ('exact_pade_orders', pade.exact_pade_order),
        ('literal_power_pade', pade.actual_power_certificates),
        ('pade_controls', pade.native_control_certificates),
        ('bounded_positive_selection', pade.positive_pade_search),
        ('selection_obstructions', pade.selection_obstructions),
        ('exact_selection_repairs', selection_witnesses),
    )
    for name, function in legs:
        try:
            results[name] = function()
            checker.check(name, checking.checks.passed)
        except (Exception, SystemExit) as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
            return checker.finish()

    checker.check(
        'three_distinct_slopes',
        [scalar.data(w) for w in ('23', '32', '223', '232', '233', '323')]
        == [
            (7, 5, 172),
            (7, 5, 136),
            (10, 7, 2348),
            (10, 7, 2060),
            (11, 8, 5668),
            (11, 8, 4696),
        ],
    )
    checker.check(
        'exact_height_repair', height.exact_min_height(6140, 13) == (411, (404, 411))
    )
    checker.check(
        'brute_force_height_domain',
        results['exact_minimum_height']['brute_checked_words'] == 189,
    )
    guard_rows = results['fixed_original_filter_transport'][
        'literal_periodic_boundaries'
    ]
    checker.check(
        'seven_literal_boundary_guards',
        [r['future'] for r in guard_rows] == ['', '', '33', '23', '3', '', ''],
    )
    checker.check(
        'unchanged_original_power_at_three_scales',
        all(
            len(r['joint_scales']) == 3
            and all(q['original_N'] == r['original_N'] for q in r['joint_scales'])
            for r in results['literal_power_pade']
            if r['h'] == 8
        ),
    )
    negative = results['selection_obstructions']['negative_unique'][-1][
        'first_negative_unique'
    ]
    checker.check(
        'unique_negative_pade',
        negative is not None
        and negative['code'] == '000101100'
        and negative['value'] == '-27262976/160919697',
    )
    checker.check('all_exact_obligations', checking.checks.passed)
    output = Path(__file__).with_name('output')
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
