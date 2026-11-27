# evidence: full
"""Check exact nonbank dual witnesses, saturation, minima and coset phase.

The three specified windows are always checked. No floating-point value
decides membership, saturation or a minimum.
"""

import json
from tools import Checker, evidence_parser


def show(name, row):
    print(json.dumps({'test': name, 'result': row}, sort_keys=True), flush=True)


from util import dual, series


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    dual.CHECKER = series.CHECKER = checker
    show('dual_certificates', dual.dual_checks())
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
