# evidence: full
"""Replay nine exact paid-cone witnesses and explicit failed shortcuts.

Exact integer/rational arithmetic. The default includes coupled orders
4,8,12,16,20; --quick omits only that Gaussian calculation.
"""

import json
from tools import Checker, evidence_parser


def show(name, row):
    print(json.dumps({'test': name, 'result': row}, sort_keys=True), flush=True)


from util import positive, series, ladder, earlier


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for module in (positive, series, ladder, earlier):
        module.CHECKER = checker
    show('paid_cones', positive.dilation_checks())
    show('real_and_prefix_controls', positive.real_counterexamples())
    show('compatibility_and_sign_tests', earlier.run(args.quick))
    if not args.quick:
        show('gaussian_controls', positive.ladder_checks())
    else:
        print('QUICK: omitted the coupled Gaussian systems.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
