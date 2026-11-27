"""Author evidence for opposite-degree anchors and two-state certificates.

Run from the repository root with:
uv run --no-sync python
wiki/research/g0_cycles/shared_integer_values/paired_anchors/evidence/main.py

Exact integers, Fraction, and python-flint. Default: replay all exposed
witnesses, 30424 primitive necklaces through K=14, 248 bounded rational
cycles, and 4868 deterministic block trials. Allow several minutes.
--quick checks the witnesses, controls and complete eight-state entry
exclusion only; it omits all three larger finite domains. Neither mode
proves a uniform strict supplier or supplies independent verification.
Inputs resolve from this tree; no cached output is used or written.
"""

from util.coupled_checks import coupled_checks
from util.finite_domains import block_perturbations, necklaces, rational_cycles
from util.paired_checks import paired_checks

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [('coupled odometer, three Sylvester determinants and controls', coupled_checks),
              ('lower anchor, sharp stabilization, exact counterexamples and controls', paired_checks)]
    if args.quick:
        print('REDUCED COVERAGE: witnesses only; three larger domains omitted.', flush=True)
    else:
        checks += [('all primitive minimum-three necklaces through K=14', necklaces),
                   ('all admitted rational cycles inside the stated finite boxes', rational_cycles),
                   ('deterministic primitive block perturbations', block_perturbations)]
    for name, run in checks:
        try:
            run()
            checker.check(name, True)
        except (ValueError, ArithmeticError, OSError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
