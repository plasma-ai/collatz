"""Finite evidence for fully priced logarithmic-form applicability.

Run: uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/logarithms/evidence/main.py
Full domain: all 8190 binary words through length 12 at their native roots;
510 words through length 8 at each of three charts; the three positive zero
fixtures; the full forty-step reset; one fixed native re-entry source and
all donor offsets -121..121; the specified mixed-phase, affine, two-run,
common-endpoint and primitive-run witnesses; exact real-tail intervals;
centered filters on all 8190 short words; 171 retained exact slope rows;
one complete seventeen-sign rank witness and two constant boundary paths;
the 919-period augmentation obstruction; bounded-difference examples of
orders zero through two; rational fixed-height two-log constants; 20000 exact native first exits;
and all binary cylinders at the ten specified levels through 36.
Arithmetic: integers and rational numbers. Floating logarithms are labelled
diagnostics only. Dependencies: the repository's tools and python-flint.
Expected runtime: a few minutes, single-threaded. No finite check proves the
uniform arithmetic premises or independently verifies a published theorem.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

from tools import evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'util'))
from checks import CHECK, require
import calibration
import centered
import filter_barriers
import fixtures
import forms
import jets
import native
import repairs
import tails
import source_constants
import zero_rows
import integer_intersection


def tail_check():
    result = tails.main()
    certificate = json.loads((BASE / 'assets/tail_suffix_certificate.json').read_text())
    require(certificate['beta'] == '128/243' and certificate['prefix_gap_count'] == 80,
            'tail certificate exact input domain')
    for key, value in certificate.items():
        if 'interval' in key:
            require(result[key] == value, 'recomputed rational enclosure: ' + key)
    lo, hi = map(F, result['candidate_lemma6_i1_residual_interval'])
    require(F(-223672764593, 10**13) < lo <= hi < F(-223672764592, 10**13),
            'short rational enclosure excluding zero')
    return result


PARTS = {
    'calibration': calibration.main,
    'fixtures': fixtures.main,
    'forms': forms.forms,
    'windows': forms.windows,
    'reset_forms': forms.reset,
    'three_charts': forms.charts,
    'mixed_phase': forms.phase,
    'affine': forms.affine,
    'native_reentry': native.main,
    'native_logs': forms.native_log,
    'common_endpoint': forms.common_tail,
    'native_floor': forms.native_floor,
    'two_run_lifts': forms.two_run_lifts,
    'two_run_slack': repairs.two_run_positive_epsilon,
    'endpoint_factors': repairs.endpoint_factors,
    'local_product': repairs.local_product,
    'selected_outliers': repairs.selected_outliers,
    'coupled_bundles': repairs.coupled_bundles,
    'primitive_runs': repairs.primitive_runs,
    'real_tail_bridge': repairs.dubickas_compare,
    'tail_indices': tail_check,
    'source_jet': jets.main,
    'centered_words': centered.exhaustive,
    'centered_zero_rows': centered.zero_rows,
    'slope_certificates': centered.slope_certificates,
    'augmentation_guard': filter_barriers.augmentation,
    'joint_positive_cone': filter_barriers.joint_positive,
    'difference_cones': filter_barriers.difference_families,
    'source_constants': source_constants.main,
    'zero_rows': zero_rows.main,
    'integer_intersection': integer_intersection.main,
}


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--part', choices=['all', *PARTS], default='all')
    args = parser.parse_args()
    results = {}
    selected = PARTS if args.part == 'all' else {args.part: PARTS[args.part]}
    for name, run in selected.items():
        results[name] = run()
        print('Checked', name, flush=True)
    if 'two_run_lifts' in results:
        stored = json.loads((BASE / 'assets/attack_two_run_lifts.json').read_text())
        require(results['two_run_lifts']['rows'] == stored['rows'], 'all retained exact lift witnesses')
    out = BASE / 'output'
    out.mkdir(exist_ok=True)
    (out / 'results.json').write_text(json.dumps(results, indent=2, default=str) + '\n')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
