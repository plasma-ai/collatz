# evidence: entry
"""Recompute the finite first-gain census with exact clocks and empty heads.

From the repository root: uv run --no-sync python -O <this path>.
Default: all 524288 starts congruent to 3 mod 4 in [2^21,2^22).
--quick: the analogous 2048 starts in [2^13,2^14), with no full-domain pins.
The full census may take several minutes and up to 2 GiB; quick is smaller.
Dependencies: Python and the repository tools package. No prior output is read.
Every possible strict-gain donor is followed until its first coefficient
contraction; a nonclosed computation raises an error. This uses the written
prefix-optimality proof and does not certify an infinite surviving integer.
"""

import json

from tools import Checker, evidence_parser
from util.gain_census import audit


def main():
    options = evidence_parser(__doc__.splitlines()[0]).parse_args()
    bound = 2**14 if options.quick else 2**22
    result = audit(bound)
    checker = Checker()
    checker.check('exact annular coverage and no unresolved source', result['starts'] == bound // 8)
    checker.check('empty-head gain is included before every reported first gain',
                  all(row['gain'] <= row['chi'] <= row['tau'] for row in result['rows']))
    if not options.quick:
        checker.check('all omitted empty-head gains occur exactly at first descent',
                      (result['missing_empty'], result['missing_empty_strictly_before_descent'],
                       result['coefficient_before_descent']) == (46417, 0, 0))
        horizons = (5, 30, 60, 80, 100, 130, 145)
        checker.check('exact finite conditional survivors, with no asymptotic inference',
                      [(result['survival'][h]['alive'], result['survival'][h]['tight'])
                       for h in horizons]
                      == [(262144, 131225), (25060, 6483), (4074, 998),
                          (1337, 349), (443, 117), (134, 36), (72, 17)])
    del result['rows']
    print(json.dumps(result, sort_keys=True, indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
