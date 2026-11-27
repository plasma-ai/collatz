"""Exact Q(sqrt(2)) finite prefix of the infinite normalized-control counterexample."""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.rotation import checks

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        data = checks()
        checker.check(
            'exact bounded distinct normalized rows', data['exact_steps'] == 5000
        )
        checker.check(
            'infinitely repeated marker finite-prefix check',
            data['distinct_states_after_full_support_f_marker'] == 2929,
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
