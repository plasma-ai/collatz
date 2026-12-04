"""Replay nonlinear source comparisons and exact construction limits.

From the repository root run uv run --no-sync python followed by this
file's repository-relative path. Default and --quick run the same finite
suite. Dependencies: repository Python and the standard library only.
Expected runtime is a few seconds on one core, using less than 1 GiB.
Checks use integers and Fractions, including exact dual weights, full
dividend costs, complete quadratic integer roots, finite-field guards,
resultants and fixed-original controls. No optimizer or discovery search
is needed. Finite witnesses do not establish a universal native exclusion
or an original bank. General claims rely on the separately written proofs.
Failures remain nonzero under python -O.
"""

from tools import Checker, evidence_parser
from util import source_checks, guard_checks


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, test in (
        (
            'sharp Newton tails and positive integer counterexample',
            source_checks.newton_test,
        ),
        (
            'exact duals for digit windows of widths one through three',
            source_checks.windows,
        ),
        (
            'formal nonlinear rows, source divisibility and arithmetic guards',
            source_checks.nonlinear,
        ),
        (
            'normalized modular lifts, joint guards and coprime comparisons',
            guard_checks.run,
        ),
        ('fixed-original native cycle controls', source_checks.cycles),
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
