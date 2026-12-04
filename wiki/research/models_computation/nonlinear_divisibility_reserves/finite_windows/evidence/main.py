"""Replay finite-window and joint local-observation evidence.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/finite_windows/evidence/main.py

Default and --quick perform the same complete finite check: 36 parity climbs,
all 20916 reset states, 24 reset-preserving paths, 1364 sources at each of five
window scales, 272 retained F_2 core inputs, all 216 native packet tests,
four signed/quinary controls, three failed guarded repairs, 27 adjacent-record
paths with 171 core edges, three native block-prefix criteria, and 11 creation
inputs. Exact Python integers/Fraction, the retained L9883 model, and the
odd_core readout supply all data. No optimizer, network or termination oracle
is used. Runtime is seconds to tens of seconds. The symbolic all-height
claims require their mathematical proofs; these finite tests do not establish
global payment. All failed obligations exit nonzero, also under python -O.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import adjacent_local, check, guard_repair, peak_capture, reset_blind

from tools import Checker, evidence_parser


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        fixtures = json.loads(
            (Path(__file__).resolve().parent / 'assets/inputs.json').read_text()
        )
        results = check.run()
        check.require(
            [r['source'] for r in results['blind_replay']] == fixtures['blind_sources'],
            'declared 36 original sources, not a substituted sample',
        )
        rows = results['repaired_first_test']['2']['rows']
        check.require(
            [r['m'] for r in rows] == fixtures['core_sources'] and len(rows) == 272,
            'declared complete 272-core input list',
        )
        resets = reset_blind.run()
        check.require(
            [r['m'] for r in resets['rows']] == fixtures['reset_sources'],
            'declared 24 reset sources',
        )
        guarded = guard_repair.run(resets['rows'])
        adjacent = adjacent_local.run()
        adjacent_data = json.loads((check.HERE / 'adjacent_results.json').read_text())
        check.require(
            [r['source'] for r in adjacent_data['paths']]
            == fixtures['adjacent_sources']
            and [r['depth'] for r in adjacent_data['paths']]
            == fixtures['adjacent_depths'],
            'declared adjacent-record source and depth coverage',
        )
        check.require(
            adjacent['literal_paths'] == 27
            and adjacent['F2_tested_climb_edges'] == 171,
            'literal path and core-edge coverage',
        )
        peaks = peak_capture.run()
        print(
            json.dumps(
                {
                    'blind_paths': len(results['blind_replay']),
                    'reset_states': resets['reset_states'],
                    'core_inputs': len(rows),
                    'native_sources': guarded['native_sources'],
                    'packet_sources': guarded['packet_sources'],
                    'adjacent_paths': adjacent['literal_paths'],
                    'adjacent_core_edges': adjacent['F2_tested_climb_edges'],
                    'block_criteria': len(peaks['block_bounds']),
                    'creation_inputs': peaks['creation_inputs'],
                },
                sort_keys=True,
            )
        )
        checker.check(
            'exact native windows, controls, local-record climbs and prefix criteria',
            True,
        )
    except (ArithmeticError, ValueError, KeyError, IndexError, OSError) as error:
        checker.check(
            'exact native windows, controls, local-record climbs and prefix criteria',
            False,
            str(error),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
