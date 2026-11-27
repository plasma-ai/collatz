# ruff: noqa: E402
"""Exact evidence for conditional phase products and integer-source controls.

Run from the repository root with:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/evidence/main.py

Checks the integer affine formulas on 32,760 words, complete-source past
windows, all positive least residues through length 16, rational Haar-pd
intervals, the reciprocal local-payment counterexample, 121 packet directions,
eleven single residual trials, ten full joint window corrections, twelve
conditional Fourier projections and ten all-scale variance certificates.
Source 27 supplies a strict rational counterexample to local non-increase.
Phase boxes use exact derivatives and a rational bound on pi, not quadrature.

Arithmetic: integers and rationals (python-flint); floats display values only.
Dependencies: the repository environment and adjacent retained-bank helpers.
Runtime: several minutes. --quick keeps complete coverage. --outdir writes
disposable details. No cached output or private runtime artifact is read.
Finite checks supplement author proofs; they do not prove the open cofinal
conditional payment or promote any claim's standing.
"""

from pathlib import Path
import json
import os
import sys

for variable in ['OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS']:
    os.environ[variable] = '1'

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import source_checks
import residual_filters
import joint_windows
import conditional_algebra
from residual_filters import check
from flint import fmpq


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        data = records['source_checks'] = source_checks.run()
        check(data['word_coefficients']['checked_words'] == 32760,
              'all specified affine words')
        check(len(data['past_windows']) == 11, 'complete source-family coverage')
        check([z['decoded_full_pd_words'] for z in data['population']]
              == [10, 129, 1953, 30192], 'exact shallow population counts')
        check(data['reciprocal_window']['full_pd_window'] == [165, 166]
              and data['reciprocal_window']['scale_cost_increase'] == '128/88831',
              'fixed-source reciprocal counterexample')
        cumulative_low = cumulative_high = fmpq(0)
        for row, lower, upper in zip(data['haar_pd']['per_depth'],
                                     (14, 33, 45), (15, 34, 46)):
            cumulative_low += fmpq(row['lower'])
            cumulative_high += fmpq(row['upper'])
            check(fmpq(lower, 100) < cumulative_low <= cumulative_high
                  < fmpq(upper, 100), 'cumulative rational Haar intervals')
        checker.check('integer windows, Haar intervals and local charge controls', True)

        data = records['residual_filters'] = residual_filters.run()
        check(sum(len(z['tests']) for z in data['packet_checks']['actual']) == 121,
              'packet direction coverage')
        check(len(data['residual_cases']) == 11
              and sum(z['positive_cubic_directions'] > 0
                      for z in data['residual_cases']) == 9,
              'single residual coverage')
        checker.check('single-direction packets and exact residual trial costs', True)

        data = records['joint_windows'] = joint_windows.run()
        check(len(data) == 10, 'full joint window coverage')
        row = next(z for z in data if z['label'] == 'source27_joint')
        check(fmpq(33, 5000) < fmpq(row['difference']) < fmpq(67, 10000),
              'strict local non-increase counterexample on source 27')
        checker.check('Schur reoptimization and full signed successor windows', True)

        data = records['conditional_algebra'] = conditional_algebra.run()
        check(len(data['cases']) == 12 and len(data['variance_certificates']) == 10,
              'conditional projection and variance coverage')
        row = next(z for z in data['cases'] if z['label'] == 'source27_late')
        check(row['variance_credit'] == '39257', 'source-27 variance witness')
        box = row['phase_refinement_box']
        check(box['old_value'] == '1868' and box['new_value'] == '72'
              and box['gain_lower'] == '23/34158275345664',
              'exact source-27 phase-box certificate')
        checker.check('conditional Fourier identities, inverse trials and phase boxes', True)
    except Exception as exc:
        checker.check('all required obligations complete', False, str(exc))
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / 'checks.json').write_text(json.dumps(records, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
