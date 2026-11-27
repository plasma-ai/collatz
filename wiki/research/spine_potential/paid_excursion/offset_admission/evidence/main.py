"""Exact offset coding, native source search, local-charge and tail controls.

Run from the repository root with uv run --no-sync python -O <this path>.
Uses the repository environment and exact integer/Fraction checks.
Floating drift diagnostics never certify an inequality or counterexample.
Full and quick modes both check all positive sources below 2^46 by the
proved cylinder-pruning reduction, then replay the finite control groups.
Expected runtime: under a minute on one core, less than 1 GiB. No network,
private inputs or cached success records. Finite checks prove no infinite
integer exclusion and no native asymptotic upper supplier.
"""

import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import admission
import ancestry_bursts
import block_payments
import direct_replay
import endpoint_tests
import late_tail_controls
import local_charge
import offset_tools
import post_bit_search
import source_escape


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    results = {}
    groups = {
        'full endpoint mass, original-paid counterexamples and controls': endpoint_tests.run,
        'literal finite offset and native-multiplier controls': offset_tools.run,
        'positive native finite local-charge counterexample': local_charge.run,
        'primitive ancestors and unbounded-offset burst control': ancestry_bursts.run,
        'complete source search below 2^46': lambda: source_escape.run(46),
        'small source search below 2^12': lambda: source_escape.run(12),
        'all forced cylinders through depth 42': lambda: admission.scan(42),
        'native ceiling recurrences on all depth-12 cylinders': admission.finite_formula_checks,
        'locked blocks, precision counterfamily and exact amortization': block_payments.run,
        'late native finite tails and complete 1083-step witness': late_tail_controls.run,
        'targeted actual-time potential counterexamples': post_bit_search.run,
    }
    for name, run in groups.items():
        try:
            results[name] = run()
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
    try:
        large = results['complete source search below 2^46']
        small = results['small source search below 2^12']
        checker.check(
            'complete finite coverage and maximum',
            large['fixed_sources_followed'] == 439190
            and large['cylinder_nodes'] == 1853130
            and not large['violations']
            and large['longest'][0] == (77, 47900411685033),
        )
        replay = direct_replay.run(small, large)
        checker.check(
            'direct Gamma-interval replay of original sources',
            replay['small_sources'] == 4095
            and replay['depth_12_survivors'] == 43
            and replay['small_maximum_length'] == 19
            and replay['large_replays'] == 32,
        )
        rows = results['all forced cylinders through depth 42']
        checker.check(
            'exact count identity and native stalled-minimum witness',
            [r['count'] for r in rows[1:15]]
            == [2, 3, 4, 5, 6, 8, 11, 15, 20, 26, 33, 43, 57, 76]
            and rows[42]['count'] == 148858
            and all(rows[n]['min_positive'] == 3041127 for n in range(33, 39)),
        )
        checker.check(
            'all eleven benchmark originals and explicit burst admission failure',
            len(
                results['literal finite offset and native-multiplier controls'][
                    'eleven_originals'
                ]
            )
            == 11
            and results['primitive ancestors and unbounded-offset burst control'][
                'bursts'
            ]['m27_failure']
            == {'time': 7, 'actual_x': 161, 'requested_parity': 0},
        )
    except Exception as exc:
        checker.check('coverage and original-source scope', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
