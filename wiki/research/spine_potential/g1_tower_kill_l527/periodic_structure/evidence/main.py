"""Recheck exact periodic-closure identities, structural fixtures and finite domains.

From the repository root:
    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py

Uses exact integer/Fraction predicates and deterministic seeds, plus the shared
tools harness. Descriptive logarithms never decide acceptance. The full run
reproduces the original clock selection and checks every additional retained
clock input and reported finite domain. It does not prove the target or
certify the all-parameter author arguments by enumeration. Output is disposable.

Use --lifts-only for the primary-lift identities, controlled-denominator
height tests, dual clock selection, control transfers and distinct factors.
That restricted run takes about ten seconds; it omits all older evidence legs.
"""

from __future__ import annotations

import runpy
import sys
from pathlib import Path
from time import monotonic

from tools import Checker, evidence_parser


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--lifts-only', action='store_true',
                        help='Check only primary-lift identities, height and factor repairs.')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    (root / 'output').mkdir(exist_ok=True)
    sys.path.insert(0, str(root / 'util'))
    from checks import check, checker as exact

    checker = Checker()
    # Direct retained fixtures and integer arithmetic anchors run before the
    # longer finite-domain legs; every error produces a nonzero final status.
    legs = (
        'closure',
        'balanced',
        'block_traps',
        'paired_doubling',
        'run_cofactors',
        'inverse_complements',
        'arithmetic_checks',
        'arithmetic_clocks',
        'pell_powers',
        'norm_repairs',
        'factor_checks',
        'full_factor_test',
        'repunit_factors',
        'formal_and_tail',
        'clock_intervals',
        'partial_power',
        'interface_checks',
        'repunit_scope',
        'cyclotomic',
        'factor_collisions',
        'recurrence_lift',
        'local_residues',
        'toll_lattice',
        'power_lifts',
        'parity_repunit',
        'selection_scope',
        'elementary_substitutions',
        'sparse_defect',
        'height_and_strips',
        'phase_slips',
        'prefix_strips',
        'circle_order',
        'large_excursions',
    )
    lift_legs = (
        'primary_identity', 'denominator_lifts', 'extended_height',
        'dual_selector', 'primary_transfer', 'bilinear_complement', 'lift_scope',
    )
    legs = lift_legs if args.lifts_only else legs + lift_legs
    for name in legs:
        started = monotonic()
        print(f'Checking {name}', flush=True)
        try:
            runpy.run_path(str(root / 'util' / f'{name}.py'), run_name='__main__')
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(name, True)
        print(f'Elapsed {monotonic() - started:.2f}s', flush=True)
    check(bool(legs), 'Evidence has a nonempty domain')
    checker.check('all exact obligations', exact.passed)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
