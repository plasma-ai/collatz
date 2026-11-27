# ruff: noqa: E402
"""Exact and interval-certified evidence for carries and mixed residue cells.

Run from the repository root with uv run --no-sync python -O followed by
this file's path. Checks finite endpoint cocycles, original all-cut phase
algebras, an all-degree local counterexample, integer-character errors,
the polynomial formal control, coefficient packets, pair transport,
residue rectangles and exact positive fibers. One full-integral control
uses Arb at 100 bits with a proved midpoint integration error.

Arithmetic: integers, rationals and certified Arb balls (python-flint).
Dependencies: repository environment and retained adjacent evidence helpers.
Runtime: a few minutes; --quick retains all obligations. --outdir writes
disposable detailed records. No private paths or cached success are read.
These finite checks supplement author proofs and do not settle the open
fixed-source covariance payment or award independent verification.
"""

from pathlib import Path
from fractions import Fraction
import json
import os
import sys

for variable in ['OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS']:
    os.environ[variable] = '1'

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import carry_checks
import carry_controls
import conditional_refinements
import residue_certificates
from carry_checks import check


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        records['correctors'] = carry_checks.corrector_audit()
        check(records['correctors']['checked_windows'] == 22491,
              'endpoint audit covers every specified window')
        controls = records['carry_controls'] = carry_controls.run()
        check(controls['polynomial_control']['first_failure']['time'] == 3,
              'formal word retains its fixed-source failure')
        check([z['exact_squared_L2_distance'] for z in controls['shadow_distance']]
              == [4, 8, 16, 40, 80], 'exact unbounded phase-error family')
        check(len(controls['residue_forcing']) == 8, 'native packet coverage')
        checker.check('endpoint identities, formal control and coefficient packets', True)

        refined = records['conditional_refinements'] = conditional_refinements.run()
        window = refined['signed_window']
        check(window['A_full_pd'] and window['B_full_pd'], 'full-future pd witness')
        check(window['signed_increase_lower'] == '10839/134217728',
              'exact all-degree local failure')
        check(window['fourth_moment_B'] == '11090', 'new fourth moment')
        check(len(refined['cases']) == 24, 'all original and formal controls retained')
        checker.check('complete original algebras and all-degree window counterexample', True)

        cells = records['residue_certificates'] = residue_certificates.run()
        check(len(cells['cases']) == 13, 'residue and transport control coverage')
        originals = cells['cases'][:10]
        check(all(not z['forcing_failures'] and z['endpoints']
                  and not z['pair_transport']['failures'] for z in originals),
              'original successor equations, endpoints and both transport cases')
        check(all(z['forcing_failures'] and z['pair_transport']['failures']
                  for z in cells['cases'][10:]), 'non-orbit failures are exposed')
        source = cells['cases'][0]
        check(source['mixed_fourth_energy'] == '1088', 'exact mixed cell energy')
        fiber = cells['full_pd_positive_fiber']
        check(fiber['interaction_exp6'] ==
              '4906633359956724574173125/4240727163552834879750144',
              'exact positive logarithmic fiber')
        check(fiber['resolvent_counterexample']['value'] ==
              '429945886846/46711402539975', 'exact positive resolvent fiber')
        check(Fraction(fiber['positive_part_integral_lower']) > 0,
              'certified open positive fiber set')
        checker.check('residue rectangles, pair transport and positive original fibers', True)
        checker.check('positive full-integral control with certified quadrature error', True)
    except Exception as exc:
        checker.check('all required obligations complete', False, str(exc))
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / 'checks.json').write_text(json.dumps(records, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
