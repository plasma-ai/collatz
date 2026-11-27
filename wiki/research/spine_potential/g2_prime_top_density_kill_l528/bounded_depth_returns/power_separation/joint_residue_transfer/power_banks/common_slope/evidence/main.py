"""Recompute common-slope banks, paid quotients and repeated-word targets.

Full mode only, normally under a minute. Exact arithmetic checks every literal
guard at each fixed original source, the two ordinary nonpowers, seven periodic
pasts, signed and quinary controls, and separately labelled formal vectors.
The numerical tests do not prove the imported Bugeaud-Laurent theorem, W6,
D12, a uniform exceptional-space bound, or unrestricted-H2 coverage.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import bank_checks, checking, literal_banks, periods

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    legs = (
        ('guarded_cylinders', bank_checks.class_audit),
        ('same_root_elimination', bank_checks.joint_tests),
        ('common_slope_identities', bank_checks.equal_slope_tests),
        ('global_partition_controls', bank_checks.control_tests),
        ('literal_banks_and_periodic_guards', literal_banks.run),
        ('equal_count_centre_valuations', periods.fixed_alphabet),
        ('formal_extra_place_counterfamily', periods.interval_form_gain),
        ('lag_defects_and_literal_filters', periods.lag_counts_and_fixtures),
        ('original_power_repeated_word_targets', periods.original_fixtures),
        ('periodic_filter_transport', periods.periodic_transport),
        ('ordinary_nonpower_targets', periods.nonpower_controls),
        ('native_signed_and_quinary_controls', periods.controls),
    )
    for name, function in legs:
        try:
            function()
            checker.check(name, checking.checks.passed)
        except (Exception, SystemExit) as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
            return checker.finish()

    merger = literal_banks.OUT['actual_global_merger']
    checker.check(
        'ordinary_merger_witness',
        (
            merger['N'],
            merger['normalized_coefficient'],
            merger['local_cost'],
            merger['global_cost'],
        )
        == (1495875590, -3943753, 262144, 189632),
    )
    checker.check(
        'distinct_periodic_first_boundaries',
        [x['future'] for x in literal_banks.OUT['periodic_fixed_parameters']]
        == ['', '', '33', '23', '3', '', ''],
    )
    rows = periods.OUT['literal_power_lag_tests']
    checker.check(
        'fixed_original_exponents_of_filter_witnesses',
        [x['original_N'] for x in rows]
        == [
            '121398018053834301098493947812212020',
            '47052167430724208914345194276744500',
            '200657999052360728906163246154509620',
            '299824514429277150243028396883252020930001874960788402601807921933620',
        ],
    )
    checker.check(
        'literal_filter_defects', [x['lag_defects'] for x in rows] == [0, 1, 8, 16]
    )
    checker.check(
        'charged_filter_source_cores',
        [x['source_core_fixed_S'] for x in rows]
        == [2597, 2597, 195899501, 735645696131591357],
    )
    targets = periods.OUT['original_power_macro_targets']
    checker.check(
        'repeated_word_piece_counts', [len(x['targets']) for x in targets] == [1, 2, 5]
    )
    checker.check(
        'moving_target_exact_witness',
        (targets[1]['targets'][1]['target'], targets[1]['targets'][1]['exact_q2'])
        == ('-43515/8141', 26),
    )
    checker.check(
        'formal_counterfamily_not_a_literal_future',
        all(
            x['q2_of_formal_sum'] == 3 and not x['literal_future_claim']
            for x in periods.OUT['extra_place_interval_basis']
        ),
    )
    checker.check(
        'large_counterfamily_formula',
        periods.OUT['linear_price_counterfamily_for_enlarged_form_class'][-1][
            'extra_v11'
        ]
        == 5114227,
    )
    checker.check('all_exact_obligations', checking.checks.passed)
    output = Path(__file__).with_name('output')
    output.mkdir(exist_ok=True)
    results = {
        'banks': bank_checks.OUT,
        'literal_banks': literal_banks.OUT,
        'periods': periods.OUT,
    }
    (output / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
