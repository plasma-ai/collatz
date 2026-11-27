"""Check the all-order periodic-prefix formulas at six exact orders.

This finite replay supplements the written all-order proof; it does not
turn the finite cases into an asymptotic certificate.
"""

import json
from tools import Checker, evidence_parser


def show(name, row):
    print(json.dumps({'test': name, 'result': row}, sort_keys=True), flush=True)


from util import periodic


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    periodic.CHECKER = checker
    for r in (3, 4, 5, 7, 12, 20):
        show('periodic_prefix', periodic.run(r))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
