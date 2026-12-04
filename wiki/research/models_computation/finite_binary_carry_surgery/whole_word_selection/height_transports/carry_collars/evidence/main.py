"""Exact finite evidence for ordinary-error carries and their scoped limits.

Checks fixed native inputs, every stated collar seed, supplied-pair all-scale
optima, support witnesses and bounded parity-code domains. Uses exact integers
and Fraction plus the adjacent retained word algebra. No success cache is read.
"""

from tools import Checker, evidence_parser
from util import certificates, codes, support


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--details', action='store_true')
    args = parser.parse_args()
    checker = Checker()
    cases = [
        ('source-only ordinary-error descent', certificates.source_only),
        ('complete source-derived collar controls', certificates.controls),
        ('local unit cap counterexample', certificates.local_failure),
        ('strict interior and offset-congruence optima', certificates.interior_and_optima),
        ('supplied-target scale 2^74 certificate', certificates.large_scale),
        ('repeated multiplicative support fixtures', support.repeated_support),
        ('primitive singular height word', support.primitive_singular),
        ('integral normalization counterexample', support.normalized_signed),
        ('additive support escape without descent', support.additive_escape),
        ('finite parity-code windows and polynomial first test', codes.audit),
    ]
    for name, run in cases:
        try:
            detail = run()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
            if args.details:
                print(detail)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
