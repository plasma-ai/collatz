"""Exact stopping, conditioning and complete fixed-source cone evidence.

Default and --quick have identical coverage; under one minute and 2 GiB.
Assertions use integer and Fraction arithmetic. The fixed controls are 159 and 871;
product identities use sources 1..512; symbolic cones use at most eight
blocks, j<=6; conditioned word checks use j<=4 and q<=7. All-clock
exclusion follows from complete finite trajectories and the written height
reduction. Finite admission controls enumerate starts below 200000 and all 898 possible
larger strict-price donors for 542 specified prefixes. Full-tail pd and exact
cofactor pairs are checked at 4255, 60975 and 105639; run charges use these
same anchors and sixteen formal ramp/burst blocks. Only descriptive log-height
values use floating point. Infinite Haar and reciprocal bounds require their
written proofs.
"""

from pathlib import Path
import runpy

from tools import evidence_parser
from util.common import CHECKER
from util.interfaces import (
    affine_product_tests, conductor_tests, symbolic_word_tests,
    controls, pin_test,
)
from util.stopping import forest, native_controls
from util.conditioning import first_moment, fixed_control
from util import finite_admission, run_charge


def main():
    evidence_parser(__doc__).parse_args()
    for leg in (affine_product_tests, conductor_tests, symbolic_word_tests,
                controls, pin_test, first_moment, native_controls):
        leg()
    root = next(p for p in Path(__file__).resolve().parents
                if (p / 'pyproject.toml').is_file())
    helper = runpy.run_path(str(root / (
        'wiki/research/spine_potential/g1_tower_kill_l527/'
        'coupled_source_descent/multiwindow_transport/growing_banks/'
        'changing_heads/evidence/main.py')))
    for n, clock in ((159, 12), (871, 11)):
        forest(n)
        fixed_control(n, clock, helper)
    finite = finite_admission.run()
    charges = run_charge.run()
    CHECKER.check('complete finite source and price exclusions',
                  finite['completion']['count'] == 0)
    CHECKER.check('integer-threshold forcing counterexamples',
                  [r['floor_gain'] for r in charges['actual']] == [1, 0, 0])
    print('FINITE_ADMISSION', finite['sample'], finite['completion'])
    print('RUN_CHARGE', charges['actual'])
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
