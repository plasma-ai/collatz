"""Exact evidence for L3920-L3922 and occupied-source transport limits.

Default and --quick have identical coverage: under one minute and 2 GiB.
All computations use integer or Fraction arithmetic. Complete smaller-source
traces are restricted to the declared intervals below 159 and 871. Positional
words are not ordinary H1 realizers. This checker exercises finite identities
and witnesses; the all-order claims require their written proofs.
"""

from tools import evidence_parser
from util.checkpoints import (
    CHECKER,
    finite_controls,
    pd_checks,
    pins,
    two_prime_product,
    oscillatory_schedule,
    need,
)
from util.heads import bank_tests, deferred_tests, branch_pressure, source_margin


def main():
    evidence_parser(__doc__).parse_args()
    for leg in (
        finite_controls,
        pd_checks,
        pins,
        two_prime_product,
        oscillatory_schedule,
        bank_tests,
        deferred_tests,
        branch_pressure,
        source_margin,
    ):
        leg()
    need(3**5 < 2**8, 'strict ternary concentration margin')
    need(5**3 > 2**5, 'no corresponding quinary margin')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
