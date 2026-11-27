"""Exact evidence for cyclic affine-cone transport and its finite tests.

Checks L2480's displayed certificates, L2481's localization tests, L2482's
complete 96-placement obstruction, and the finite support for open L2483.
Also checks literal integer controls and two finite sparse absence results.
All decisions use integers or exact fractions; gmpy2 is a declared repository
dependency. The sole external owner input is adaptive_arity's retained word.
Run from the repository root with uv run --no-sync python <this path>.
The full run takes several minutes with a 4 GiB ceiling; --quick omits only
the two large sparse absence checks. It supplies no universal supplier proof
and no independent verification tier. No files are written.
"""

from __future__ import annotations

from util import checks, structural

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, run in [
        (
            'literal affine certificates and selective long-source repair',
            checks.certificates,
        ),
        ('complete two-lap placement obstruction', checks.placement_obstruction),
        ('cyclic localization finite tests', checks.localization),
        ('105-word two-lap census and whole-chain failures', checks.small_census),
        ('search algorithms against exhaustive small instances', checks.algorithms),
        ('signed, multiplier, offset and transient controls', checks.controls),
        (
            'ordinary integer lifts of the local detector contexts',
            checks.transient_lifts,
        ),
        (
            'rotated adaptive zeros, integer-valued transport and degenerate expansions',
            structural.module_and_zeros,
        ),
        ('signed same-label recurrent components', structural.same_label_graphs),
        ('same-variable pullback domain coupling', structural.domain_coupling),
        (
            'complete rotation coverage of the two fixed templates',
            structural.template_rotations,
        ),
    ]:
        try:
            run()
            checker.check(name, True)
        except (ValueError, OSError, ArithmeticError) as error:
            checker.check(name, False, str(error))
    if args.quick:
        print('REDUCED RUN: the two large all-valuation sparse absences are omitted')
    else:
        try:
            checks.sparse_absences()
            checker.check('complete all-valuation sparse absences', True)
        except (ValueError, OSError, ArithmeticError) as error:
            checker.check('complete all-valuation sparse absences', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
