"""Exact finite evidence for switched targets and exponent cylinders.

Checks both departure depths and endpoint guards, fixed original power and
periodic sources, two nonpower logarithms, and distinct native map controls.
No finite census proves zero-tail exclusion or unrestricted H2 coverage.
"""

import json
from pathlib import Path
from tools import Checker, evidence_parser
from util import checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        result = checks.run()
        checker.check('internal_exact_checks', checks.checks.passed)
        checker.check('word_domain', result['centre_switch_cases'] == 6971)
        checker.check(
            'fixed_power_cuts',
            [r['accepted_T'] for r in result['fixed_roots']] == [14, 23],
        )
        stall = result['longest_zero_lift_in_census']
        checker.check(
            'stalled_original_exponent',
            stall[0] == 13 and stall[1]['N'] == 1215047510 and stall[1]['T'] == 42,
        )
        checker.check(
            'periodic_guard_coverage',
            [r['accepted'] for r in result['periodic_fixtures']]
            == ['', '', '33', '23', '3', '', ''],
        )
        checker.check(
            'nonpower_coverage',
            [r['name'] for r in result['nonpower_controls']]
            == ['weak_fake', 'strong_fake'],
        )
        checker.check(
            'native_negative_cycle', all(r['N'] == 2 for r in result['negative_cycle'])
        )
        checker.check(
            'native_quinary_prefix', result['quinary_literal']['end'] == 214550063188
        )
        checker.check(
            'analytic_branch_domain',
            [r['input_count'] for r in result['analytic_inverse_first_test']]
            == [32, 32],
        )
        output = Path(__file__).with_name('output')
        output.mkdir(exist_ok=True)
        (output / 'results.json').write_text(json.dumps(result, indent=2) + '\n')
    except (Exception, SystemExit) as error:
        checker.check('complete_replay', False, f'{type(error).__name__}: {error}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
