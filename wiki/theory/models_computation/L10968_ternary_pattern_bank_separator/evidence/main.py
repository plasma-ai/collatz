"""Exact finite evidence for L10968; --quick has identical scope.

Run from the repository root with uv run --no-sync python on this file.
Checks 1294 literal paths, an eleven-row dual on 1561 columns, nine ternary
steering instances and four complete native cycles. Exact integers, no solver.
Expected runtime: a few seconds. No arbitrary ternary-reader claim is tested.
"""

import json
from tools import Checker, evidence_parser
from util.ternary_bank import certificate_check, control_check, steering_check


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, check in [('literal rows and exact separator', certificate_check),
                         ('bounded-edit steering instances', steering_check),
                         ('complete native cycles', control_check)]:
        try:
            result = check()
        except Exception as error:
            checker.check(label, False, repr(error))
            break
        print(json.dumps(result))
        checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
