"""Replay exact comparison witnesses and original-bank transport.

Default and --quick run the same finite suite. Expected runtime is below
five minutes on one core, memory below 4 GiB. No discovery search is used.
The parameterized claims depend on their written proofs, not this sample.
"""
import sys
from tools import Checker, evidence_parser
from util import checks


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()
    for name, test in (
        ('exact dual certificates and positive sign repairs', checks.dual_certificates),
        ('balanced antichain and fifteen paid pairs', checks.paid_pairs),
        ('clustered and two-defect integral constructions', checks.defect_bases),
        ('singular feedback and middle-band sign repairs', checks.middle_repairs),
        ('exact localization constants and common-root division', checks.constants_and_roots),
        ('34 actual originals, 244 transported comparisons and controls', checks.original_transport),
    ):
        try:
            test()
        except Exception as error:
            checker.check(name, False, repr(error))
            return checker.finish()
        checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
