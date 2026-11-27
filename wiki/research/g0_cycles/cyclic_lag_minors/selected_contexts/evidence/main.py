"""Replay paid local certificates and depth-one phase profiles exactly.

Run from the repository root:
  uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/main.py

Checks all pair valuation classes and length-1,2,3 scaled windows on two
24727-state sources; balanced sums with all coefficients and affine windows;
CRT lifts; two-ended real-charge counterexamples and the declared finite
block census; the complete finite part K<65536 of the single-interval
conditional theorem; boundary-filter norms and all actual phase coefficients.
Retained inputs are words and defect profiles, not cached success. Native
signs, multipliers, offset clearings and the degree of every clearing remain
explicit. Integer/Fraction arithmetic, SymPy and single-threaded python-flint
are used. Floating output is descriptive; decisions use exact arithmetic or
outward rational bounds. Written proofs supply all universal implications.
Expected runtime: about twenty minutes, within 4 GiB. This is author evidence, not
independent review. --quick has the same coverage. Obligations survive -O.
"""
import contextlib
import importlib
import io
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import paths
from paths import require


def retained_obligations():
    def read(name):
        return json.loads((paths.OUTPUT / (name + '.json')).read_text())

    require(read('grid_validation')['grid_vs_brute_checks'] == 160, 'grid cross-check scope')
    counter = read('grid_validation')['scaled_pair_counterexample']
    require(counter['pair_core'] == 124990510596902627
            and counter['scaled_core'] == 76347547567050083
            and counter['D'] == 420491770248316829, 'scaled versus actual pair counterexample')
    charges = read('affine_contexts')
    require(charges['1']['integer_exclusion_ceiling'] == 198955
            and charges['3']['integer_exclusion_ceiling'] == 493880, 'exact affine ceilings')
    require(charges['1']['precision'] == [20, 352]
            and charges['3']['precision'] == [6, 34], 'paid two-sided precision')
    residues = read('residue_lifts')['large']
    require(all(r['growing']['first_forward_rows'] == 18511 for r in residues.values()),
            'first residue crossing of qualified same-minimum height')
    require([r['periods'] for r in read('coupled_links')['tails']] == [205510, 211902],
            'exact tail tolerance boundaries')
    block = read('two_block_classes')
    require(block.get('collision', 'found') is None
            and block['previous_trials'][-1]['ballot_words'] == 51033,
            'finite two-block class scope, not a universal claim')
    intervals = read('defect_intervals')
    require(len(intervals['records_K_below_65536']) == 35
            and intervals['records_K_below_65536'][-1]['K'] == 47468,
            'complete finite record reduction')
    require(intervals['interval_validity_checks'] == 1446
            and [r['norm'] for r in intervals['small_exceptions']] == [9, 3, 35, 37],
            'small interval exceptions')
    filters = read('boundary_filters')
    require([int(r['raw_norm']) for r in filters[:3]] == [347441, 39853971, 717652978801],
            'two-interval exact resultants')
    for r in filters[:3]:
        passed = [(t['u_minus'], t['v_plus']) for t in r['filters'] if t['norm_bound_below_D']]
        require(passed == [(0, 1)], 'full paid filter family')
    for r, expected_bits in zip(filters[3:], [183, 855]):
        require(int(r['raw_norm']).bit_length() == expected_bits
                and r['norm_valuations'] == [0, 0]
                and int(r['core_norm']) > int(r['D']), 'depth-one full-norm failure')
        repair = r['selected_sum_repair']
        require(repair[-1]['strict'] and repair[-1]['width_bits'] == 1
                and repair[-1]['zero_combinations'] == 0,
                'paid selected form survives full-norm failure')
    require(len(read('phase_identity')) == 6, 'all actual coefficients including native multiplier')
    # Retain the complete short interleaving input set in its original owner.
    from control_sources import CTRL, shortcut_from_bits
    from math import gcd, lcm
    from pairs import core
    require(len(CTRL['short_interleaved_words']) == 18, 'all short interleaving controls')
    for word in CTRL['short_interleaved_words']:
        labels = shortcut_from_bits([int(b) for b in word], 3, 1)
        q = lcm(*(x.denominator for x in labels))
        xs = [int(q*x) for x in labels]
        differences = [x-xs[0] for x in xs[1:]]
        require(gcd(*differences) == gcd(q, *xs) == 1, 'primitive clearing difference content')
        require(all(core(v)[0] >= 1 for v in differences if v), 'ordinary cleared pair floor')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    (HERE / 'output').mkdir(exist_ok=True)
    modules = [
        'input_domains', 'pairs', 'balanced_sums', 'affine_contexts', 'coupled_links',
        'scaled_windows', 'grid_validation', 'two_block_classes',
        'mechanical_words', 'residue_lifts', 'defect_intervals',
        'boundary_filters', 'native_controls', 'phase_identity',
    ]
    with TemporaryDirectory(prefix='exact_', dir=HERE / 'output') as directory:
        paths.OUTPUT = Path(directory)
        checks = [(name, importlib.import_module(name).main) for name in modules]
        checks.append(('retained exact obligations', retained_obligations))
        for label, check in checks:
            print('Checking ' + label + ' ...', flush=True)
            transcript = io.StringIO()
            try:
                with contextlib.redirect_stdout(transcript):
                    check()
            except Exception as error:
                checker.check(label, False, str(error))
                print(transcript.getvalue())
                break
            else:
                checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
