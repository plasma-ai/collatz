"""Exact replay for L4547-L4549 and original-source inverse operations.

Default checks reconstruct smooth-core predecessors for y<=4000, the named
literal guards and both native controls, eight complete-tail counterexamples
and two further completion fixtures, the all-length cycle-prefix exclusion at
507, twelve single-burst guards, and the complete length-18 inverse-tail cover
with all integrality-permitted attachments. The length-24 cover with 1<=t<=7
and t<l is also regenerated. No cached output is read. Integer/Fraction checks
remain active under python -O. Allow a few minutes and under 1 GiB. --quick
omits the larger length-24 cover. Infinite statements require the arguments.
Run from the repository root with uv run --no-sync python and this file's path.
"""

from tools import Checker, evidence_parser
from util import exact, ancestors, completion, cycles, coverage


def main():
    parser = evidence_parser(__doc__ or '')
    args = parser.parse_args()
    checks = [
        ('ordinary smooth-core normalization and signed control', exact.normalization),
        ('literal original-price guards and native controls', ancestors.families),
        ('finite surplus repair and mixed-point failure', ancestors.finite_repairs),
        (
            'rational completion, exact charge and complete-tail counterexamples',
            completion.check,
        ),
        ('all-length cycle-prefix exclusion with two exhaustive methods', cycles.check),
        (
            'single-burst formula and compact union bound first tests',
            ancestors.single_burst,
        ),
        (
            'all tails through length 18 with every admissible attachment',
            coverage.all_attachments,
        ),
    ]
    if not args.quick:
        checks.append(
            (
                'tails through length 24 with attachments 1 through 7',
                coverage.fixed_attachments,
            )
        )
    checker = Checker()
    for label, check in checks:
        try:
            check()
        except (
            ArithmeticError,
            ValueError,
            KeyError,
            IndexError,
            RuntimeError,
            StopIteration,
        ) as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
