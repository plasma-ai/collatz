"""Replay compatible continuation, level reserve and native obstruction evidence.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/evidence/main.py

Default and --quick run the same complete finite checks: four window scales
on all 2046 odd sources from 5 through 4095, 721 retained original inputs
including all 191 packet edges, four literal control cycles, mixed-radix
run witnesses, complete exponential permutations through modulus 512,
compatible parity lifts, seven original power-family histories and five
symbolic fixed-core thresholds. Exact integers and Fraction are used;
no optimizer, network, floating-point premise or termination oracle is
consumed. Finite-test orbit caps cause failure if exhausted. Runtime is
seconds to tens of seconds. The published Bugeaud--Laurent theorem is an
explicit external premise, not verified by this program. Infinite claims
depend on their written proofs. All obligations remain active with -O.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    lpr_audit,
    moving_offset,
    power_link,
    power_transport,
    run_reserve,
    series_guard,
)

from tools import Checker, evidence_parser


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    require = lpr_audit.require
    try:
        data = json.loads(
            (Path(__file__).resolve().parent / 'assets/fixtures.json').read_text()
        )
        levels = lpr_audit.run()
        require(
            levels['diagnostics'] == data['level_diagnostics'],
            'declared complete all-odd diagnostics',
        )
        require(
            levels['retained'] == data['level_retained'],
            'declared native corpus coverage',
        )
        require(levels['controls'] == data['level_controls'], 'literal level controls')
        runs = run_reserve.run()
        require(
            data['run_dominance_206'] in runs['ordered_repair_bad'],
            'literal 28-column dominance witness',
        )
        require(
            runs['direct_core_103_175'] == data['direct_core_103_175'],
            'normalization scope',
        )
        require(
            runs['controls_for_H_plus_A21_with_native_odd_lift']
            == data['run_controls'],
            'literal run-reserve controls',
        )
        links = power_link.run()
        require(
            [row['K'] for row in links] == list(range(2, 13)),
            'declared exact creation depths',
        )
        powers = power_transport.run()
        require(powers['repeats'] == data['power_repeats'], 'compatible repeated cores')
        require(
            powers['joint_pairs'] == data['power_pairs'],
            'joint creation and exit pairs',
        )
        require(
            powers['targeted_windows'] == data['power_windows'],
            'targeted finite F2 tests',
        )
        offsets = moving_offset.run()
        histories = {row['s']: row for row in offsets['histories']}
        require(list(histories) == data['power_exponents'], 'original source exponents')
        require(
            histories[15]['first_equal_credit'] == data['floor_credit_witness'],
            'quantized credit nonpayment',
        )
        require(
            histories[3]['first_scaled_failure'] == data['scaled_credit_witness'],
            'scaled credit increase',
        )
        require(
            offsets['fixed_core_thresholds'] == data['fixed_core_thresholds'],
            'exact threshold inequalities',
        )
        series = series_guard.run()
        require(
            series['checked_prefix'] == 1024,
            'declared symbolic convergence counterexample prefix',
        )
        print(
            json.dumps(
                {
                    'level_inputs': levels['retained']['inputs'],
                    'native_edges': levels['retained']['distinct_T_edges'],
                    'packet_edges': levels['retained']['packet_edges'],
                    'power_histories': len(histories),
                    'thresholds': len(offsets['fixed_core_thresholds']),
                    'standing': 'finite checks; global payment open',
                },
                sort_keys=True,
            )
        )
        checker.check('exact compatible continuations and scoped counterexamples', True)
    except (ArithmeticError, ValueError, KeyError, IndexError, OSError) as error:
        checker.check(
            'exact compatible continuations and scoped counterexamples',
            False,
            str(error),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
