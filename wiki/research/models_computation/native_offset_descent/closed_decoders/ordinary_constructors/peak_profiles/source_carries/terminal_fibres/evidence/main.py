"""Exact author evidence for fixed-entry terminal fibres and their limits.

Checks two retained literal words, all native source/target exponents, modular
progressions, every unhalved height, pumping at selected powers, the seven
terminal representatives, eighteen finite congruence tests, rational debt and
whole-period countercontrols, and the seven-entry local-payer test. Infinite
claims use the separate construction proof. Standard-library exact arithmetic
plus the repository tools package; typically under two minutes and 1 GiB.
Run this file from the repository root. Inputs are sibling assets; writes
nothing. No ordinary cycle coverage, independent tier or L526 proof is implied.
"""

from util import fixed, pump, density, debt, ensemble, periods, arbitrary_entry
from util.checks import CHECK
from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for module in (fixed, pump, density, debt, ensemble, periods, arbitrary_entry):
        module.run()
        print(module.__name__ + ': verified')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
