"""Exact author evidence for L2519-L2529 and the coupled-pencil argument.

Default coverage includes all fixed algebra, actual carry and prime-power
witnesses, physical controls and the two 12625-source finite tests.  No
cached success record is a premise.  --quick skips both finite grids, the
separate 36-state and 49-state pencil checks, and the Green-interval replay.
It also skips the compiled critical-cell carry replay. --critical-only runs
only that replay, including its small Python cross-checks. The critical leg
requires a C++17 compiler and usually takes two minutes; other new checks
use Python integers and python-flint.
"""

import subprocess

from util.adjacent_firing import main as adjacent_firing
from util.cell_calibration import main as cell_calibration
from util.critical_carries import main as critical_carries
from util.prime_cycle_screen import main as prime_cycle_screen

from util.checks import (
    carry_and_fixed_algebra,
    coefficient_content_split,
    distinct_roots,
    finite_diagnostics,
    finite_pencils,
    same_root_and_global,
    uniform_fives,
)

from tools import Checker, evidence_parser


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--critical-only', action='store_true',
                        help='only the compiled critical-cell carry replay')
    args = parser.parse_args()
    if args.quick and args.critical_only:
        parser.error('--quick and --critical-only select disjoint scopes')
    checker = Checker()
    checks = [
        ('least carries, both closing eliminations and certified exceptional primes', carry_and_fixed_algebra),
        ('uniform five-power construction and finite-field pencil correction', uniform_fives),
        ('941 and 941-square distinct-root counterexamples', distinct_roots),
        ('same-root 71 shadow and unrestricted four-state counterexample', same_root_and_global),
        ('cyclotomic coefficient contents with ramification and mixed parameters', coefficient_content_split),
        ('adjacent legal firing contents, ramification and critical source', adjacent_firing),
        ('exact cell calibration and literal-return counterchecks', cell_calibration),
        ('bounded prime-offset cycles and all exact alias screens', prime_cycle_screen),
    ]
    if args.critical_only:
        print('REDUCED COVERAGE: only the critical-cell actual carries and '
              'small Python comparison cases.', flush=True)
        checks = [('critical-cell carries and complete modular root checks', critical_carries)]
    elif args.quick:
        print('REDUCED COVERAGE: both finite grids, separate 36-state and '
              '49-state pencils, Green-interval replay, and compiled '
              'critical carries omitted; '
              'checking fixed algebra, prime-power and common-root witnesses, '
              'coefficient-split and adjacent-firing tests, cell calibration, '
              'bounded cycle screens, and all nine physical controls.', flush=True)
        from util.pencil_coefficients import controls
        checks.append(('physical controls', controls))
    else:
        checks.extend([
            ('complete finite pencil coefficients and nine physical controls', finite_pencils),
            ('prefix, bounded form, spacing and exact Green-interval diagnostics', finite_diagnostics),
            ('critical-cell carries and complete modular root checks', critical_carries),
        ])
    for name, run in checks:
        print('CHECK:', name, flush=True)
        try:
            run()
            checker.check(name, True)
        except (ValueError, ArithmeticError, OSError, KeyError, subprocess.SubprocessError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
