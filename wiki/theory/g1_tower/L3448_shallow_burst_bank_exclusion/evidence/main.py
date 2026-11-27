"""Exact shallow-burst compression, Gaussian pairs, denominator bounds and cycle controls."""

import json
from tools import Checker, evidence_parser
from util import burst


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    burst.CHECKER = checker
    print(json.dumps(burst.compressed_check(), sort_keys=True))
    print(json.dumps(burst.bounds_check(), sort_keys=True))
    for n in (1, 2, 4, 8):
        print(json.dumps(burst.run(n), sort_keys=True))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
