"""Rebuild actual affine transport certificates and their declared finite tests.

Full deterministic check; exact integers and Fraction arithmetic only. Uses
the repository Python environment and helpers/inputs relative to this file.
Expected runtime: a few minutes. No quick mode. The slope-class finite
remainder, repunit remainder, mixed norm separation and complete local
mixed-edge prefix cover are proof-bearing. Other finite domains test
identities, inequality boundaries or counterexamples, not asymptotic
coverage. The decoder tests do not by themselves
prove TAIL; neither complete rational avoidance nor integer exclusion is checked.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

EVIDENCE = Path(__file__).resolve().parent
OUTPUT = EVIDENCE / 'output'
CHECKER = Checker()


def require(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def run(name, *args):
    label = name + ''.join('_' + str(arg) for arg in args)
    dest = OUTPUT / (label + '.json')
    dest.unlink(missing_ok=True)
    with dest.open('w') as stream:
        result = subprocess.run(
            [sys.executable, '-O', str(EVIDENCE / 'util' / (name + '.py')),
             *map(str, args)], stdout=stream, stderr=subprocess.PIPE,
            text=True, check=False)
    if result.returncode:
        print(result.stderr, file=sys.stderr)
    require(result.returncode == 0, label + ': obligations pass under optimized Python')
    return json.loads(dest.read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    slope = run('psi_bod_certificate')
    require(slope['triples'] == 162239 and slope['bod_triples'] == 42136
            and slope['independent_checks'] == 31245,
            'complete expanded finite remainder and independent class formula domain')
    words = run('word_forcing_certificate')
    require(words['word_pairs'] == 32587 and words['tight_loss'] == 3
            and words['e3_family'] == 100 and len(words['native_controls']) == 4,
            'word forcing, affine defects, overlap repair and all native controls')
    run('nonzero_ll_probe')
    periodic = run('periodic_nonzero_ll')
    require(periodic['rotation_points'] == 121
            and periodic['terminal_remainder_checks'] == 16
            and [case['K'] for case in periodic['sources']] == [306, 15601],
            'exact rotation coverage, cyclic formulas and both large nonzero witnesses')
    endpoints = run('endpoint_regressions')
    require(endpoints['lower_transport'] == {'ratio_matches': 93419,
            'actual_amplitudes': 66223, 'epsilon_0': 66223}
            and endpoints['long_return']['projected_pair'] == [10, 5]
            and endpoints['long_return']['scalar'] == '25185954575304774473045/486',
            'all retained lower transports and the long-return nonunit scalar survive')
    pt = run('pt_structure')
    require(pt['stats']['matches'] == 15615
            and pt['stats']['terminal_unit_slope_presentations'] == 1482
            and len(pt['potential_odd_integral_kappa']) == 29,
            'complete pair/terminal sample with every potential integral shift retained')
    support = run('pt_support_bound')
    require(support['counts']['checked'] == 528
            and support['counts']['nonunit_primitive_divisors'] == 65,
            'both support thresholds with all valuation branches and nonunit divisors')
    inverse = run('pt_integer_decoder')
    require(inverse['trapping_edges'] == [[-1,-1,[1,1,1,1]],[-1,-3,[3,1,1,1]]]
            and len(inverse['finite_shift_bounds']) == 28,
            'entire six-state trapping graph and 28 nonfixed sampled shifts')
    for blocks, shapes, units in [(1,13,4), (2,171,0), (3,2327,48), (4,17043,192)]:
        data = run('pt_unit_shapes', blocks)
        require(data['counts']['genuine_phase_shapes'] == shapes
                and data['counts'].get('unit_slope_shapes', 0) == units,
                f'all declared phase chambers at {blocks} blocks')
    forks = run('pt_shift_forks')
    require(forks['interior_only'] and any(x['actual_unit_forks'] for x in forks['shifts']),
            'two-sided residue compatibility alone leaves surviving interior forks')
    transport = run('pt_core_transport')
    require(transport['forward_integer_transports'] == 27
            and transport['backward_integer_transports'] == 23
            and transport['exact_word_mass_checks'] == 2040
            and transport['native_controls'] == 4,
            'both denominator-clearing directions, exact word masses and native controls')
    mixed_tail = run('mixed_tail_certificate')
    require(mixed_tail['mixed']['small_delta_lower'] == '122/3125'
            and mixed_tail['tails']['ternary_decodings'] == 12500
            and mixed_tail['tails']['binary_decodings'] == 15000
            and len(mixed_tail['controls']) == 4,
            'exact mixed separation, oracle-free decoding and native shifted controls')
    residual = run('residual_certificate')
    require(residual['bod_comparisons'] == 51 and residual['adaptive'] == 28
            and residual['max_offset'] == '54480484761/17179869184'
            and residual['ps_large_loss'] == 4,
            'actual LOW counterexamples, periodic repairs and adaptive surviving floors')
    clusters = run('cluster_certificate')
    require(clusters['legs'] == 13 and clusters['response_gaps'] == 51
            and clusters['local_ratio_matches'] == 1785
            and clusters['repunit_pairs'] == 42,
            'affine LOW responses, actual cluster reductions and the relaxed-sign counterexample')
    residual_transport = run('residual_transport_certificate')
    require(residual_transport['legs'] == 8
            and residual_transport['actual_sign'] == '51/128'
            and residual_transport['mixed_K1'] == '0'
            and [r['bound_s'] for r in residual_transport['prefix_cover']] == [6, 21],
            'actual sign and mixed counterexamples, terminal slopes and complete local prefix cover')
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
