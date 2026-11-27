"""Deterministic exact finite stress tests for signed tropical recurrence; not an asymptotic proof."""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.finite_cases import (
    sparse_marker_tests,
    finite_control_tests,
    simultaneous_example,
)

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        data = {
            'sparse_marker': sparse_marker_tests(),
            'zero_rate_full_support': finite_control_tests(),
            'simultaneous': simultaneous_example(),
        }
        checker.check(
            'sparse marker support and spread',
            data['sparse_marker']['signed_matrix_pairs'] == 392
            and data['sparse_marker']['row_checks'] == 102616,
        )
        checker.check(
            'exact centered controls',
            data['zero_rate_full_support']['exact_centered_cases'] == 100,
        )
        checker.check(
            'simultaneous return powers',
            data['simultaneous']['powers_checked'] == 100
            and data['simultaneous']['max_value'] == 52,
        )
        output = HERE / 'output'
        output.mkdir(exist_ok=True)
        (output / 'results.json').write_text(json.dumps(data, indent=2) + '\n')
        print(json.dumps(data, indent=2))
    except (ValueError, ArithmeticError, KeyError, TypeError, RuntimeError) as error:
        checker.check('exact finite obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
