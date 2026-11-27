"""Exact finite min-plus entry inequalities and vertex-potential tests; the asymptotic comparison is separate."""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.path_cases import path_tests

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        data = path_tests()
        checker.check(
            'min-plus entry inequalities', data['entry_bound_checks'] == 19600
        )
        checker.check(
            'vertex potentials preserve values and linear lower bounds',
            data['signed_potential_checks'] == 6300,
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
