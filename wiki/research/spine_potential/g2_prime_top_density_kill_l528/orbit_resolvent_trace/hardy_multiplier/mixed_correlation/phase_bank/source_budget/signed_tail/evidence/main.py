# ruff: noqa: E402
"""Exact evidence for signed scale tails and joint phase-product trials.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/evidence/main.py

Rebuilds lag moments, all length-nine parity cylinders for three maps, eight
retained integer lift witnesses, complete-source cutoffs, sharp monotone
profiles, periodic all-cut certificates, finite family supports, nonzero-ray
trials, ten joint product spaces, the certified source-27 all-degree interval,
and the fixed full-lattice non-orbit control. No quadrature decides a claim.
All arithmetic is integer or rational; unsigned 64-bit arithmetic only screens
for unequal integer differences, with exact fallback for possible aliases.

Dependencies: the repository environment, python-flint, numpy, and adjacent
retained-bank helpers. No private paths or cached successes are read. Expected
runtime: a few minutes. --quick retains full coverage. --outdir optionally
writes disposable details. Finite checks supplement the written author proofs;
they do not establish the open cofinal supplier by extrapolation.
"""

from pathlib import Path
import json
import os
import sys

for variable in ['OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS']:
    os.environ[variable] = '1'
from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from tail_paths import require
import moment_lifts
import moments
import source_cutoff
import envelope
import periodic
import return_average
import products
import product_ceiling
import lattice_control
import control_helpers
from fractions import Fraction as F


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        data = records['moment_lifts'] = moment_lifts.run()
        require(
            data['moment_cases'] == 60 and len(data['lifts']) == 8,
            'moment and lift coverage',
        )
        require(
            [r['equations'] for r in data['cylinders']] == [43008] * 3,
            'all length-nine cylinder equations',
        )
        require(
            [r['preperiod'] for r in data['lifts']]
            == [6795, 6788, 6519, 7166, 7840, 7156, 7700, 8702],
            'retained complete lift inputs',
        )
        checker.check(
            'lag moments, finite cylinders, eight completed source witnesses', True
        )
        data = records['moments'] = moments.run()
        require(
            data['resolvent_checks'] == 400 and len(data['same_moment_examples']) == 4,
            'resolvent and same-moment coverage',
        )
        checker.check('exact Cauchy resolvents and two-moment limitation', True)
        glides = records['source_cutoffs'] = source_cutoff.glides()
        require(
            len(glides) == 12 and sum(v['cuts_tested'] for v in glides) == 1932,
            'completed-source cutoffs',
        )
        data = records['envelope'] = envelope.run(glides)
        require(
            data['sharp_profiles'] == 57 and data['generic_cutoffs'] == 1970,
            'sharpness and generic calibration coverage',
        )
        checker.check(
            'sharp envelopes and twelve nonvacuous all-cut certificates', True
        )
        data = records['periodic'] = periodic.run()
        require(
            len(data['trials']) == 20
            and len(data['families']['finite_support_checks']) == 44
            and len(data['families']['small_family_cases']) == 95,
            'full-successor and family coverage',
        )
        require(
            F(data['families']['worst_limit_upper']) == F(-4019, 486912),
            'uniform large-family sign',
        )
        checker.check(
            'full-successor periodic trials and both completion families', True
        )
        data = records['return_average'] = return_average.run()
        require(
            sum(v['actual_positive'] for v in data['cases']) == 432
            and sum(not v['actual_positive'] for v in data['cases']) == 6,
            'nonzero-ray coverage',
        )
        require(
            F(data['full_pd_witness']['successor_trial']['exact_full_energy']) == 130,
            'eligible full-pd cycle witness',
        )
        checker.check('signed full-form nonzero-return obstruction and controls', True)
        data = records['products'] = products.run()
        require(
            len(data) == 10 and sum(F(v['full_joint_gain']) > 0 for v in data) == 7,
            'product first-test coverage',
        )
        row = next(v for v in data if v['label'] == 'source27')
        require(
            F(row['old_w']) == F(2567, 12839)
            and F(row['product_w']) == F(3285319, 16432967),
            'source-27 exact product witness',
        )
        ceiling = records['product_ceiling'] = product_ceiling.run(data)
        low, high = map(F, ceiling['all_degree_cost_interval'])
        require(
            high - low < F(165, 10**21)
            and F(ceiling['further_gain_upper']) < F(254, 10**11),
            'certified all-degree interval and residual credit',
        )
        checker.check(
            'ten coupled product spaces and certified all-degree ceiling', True
        )
        data = records['lattice_control'] = lattice_control.run()
        require(
            data['lattice_index'] == 1
            and len(data['tests']) == 10
            and data['first_forcing_failure'] == [0, 1, 2, 1],
            'fixed-source full-lattice control',
        )
        checker.check('full-pd height control with divergent logarithmic mass', True)
        records['controls'] = control_helpers.run()
        checker.check(
            'full-pd pointwise failure and exact finite quinary control', True
        )
    except Exception as exc:
        checker.check('all required obligations complete', False, str(exc))
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / 'checks.json').write_text(json.dumps(records, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
