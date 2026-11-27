"""Finite evidence for L1464-L1466 using exact rational/polynomial arithmetic.

Full: unshifted orders 7..42 by sevens and 70, shifted 14/28/42,
generic coefficient gcd at 7/14/21, operator identities and rational signs.
Quick omits certificate orders above 14 and generic gcds above 7;
operator and specialization-dividend checks through order 21 remain.
"""

import json
from tools import evidence_parser
from util.checks import CHECKER
from util.divisors import operator_checks, content_checks, estimate_checks
from util.pencil import certificate
from util.symbolic import generic_content


def main():
    args = evidence_parser(__doc__).parse_args()
    expected = {
        7: (169, 213),
        14: (1089, 1276),
        21: (3329, 3755),
        28: (7473, 8228),
        35: (14059, 15275),
        42: (23740, 25469),
        70: (104347, 109250),
    }
    for n in (7, 14) if args.quick else tuple(expected):
        print(json.dumps(certificate(n, expected=expected[n])), flush=True)
    shifts = {14: (-2, 891, 1065), 28: (-4, 6055, 6792), 42: (-6, 19169, 20890)}
    for n in (14,) if args.quick else tuple(shifts):
        a, H, V = shifts[n]
        print(json.dumps(certificate(n, shift=a, expected=(H, V))), flush=True)
    for n in (7,) if args.quick else (7, 14, 21):
        print(json.dumps(generic_content(n)), flush=True)
    operator_checks()
    print(json.dumps(content_checks()), flush=True)
    print(json.dumps(estimate_checks()), flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
