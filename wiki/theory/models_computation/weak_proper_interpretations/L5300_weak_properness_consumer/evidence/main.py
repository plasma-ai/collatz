"""Exact finite literal simulation and cyclic controls; the all-orbit consumer is a separate proof."""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.controls import checks

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        data = checks()
        checker.check(
            'all declared literal starts and controls',
            data['literal_steps_checked'] == 5997,
        )
        checker.check('wrong odd digit is detected', data['wrong_odd_digit_detected'])
        checker.check('no divergence inference', data['divergence_claim'] is False)
        output = HERE / 'output'
        output.mkdir(exist_ok=True)
        (output / 'results.json').write_text(json.dumps(data, indent=2) + '\n')
        print(json.dumps(data, indent=2))
    except (ValueError, ArithmeticError, KeyError, TypeError, RuntimeError) as error:
        checker.check('exact finite obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
