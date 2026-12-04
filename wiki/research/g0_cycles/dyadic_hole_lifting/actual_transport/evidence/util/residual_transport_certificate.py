"""Recompute actual transport witnesses, identities and the finite local cover.

Only the complete mixed-edge prefix cover is an exhaustive proof component.
Other finite domains check algebra, counterexamples and scoped applications;
they do not establish probability events or ordinary integer coverage.
"""
import json
from pathlib import Path
import subprocess
import sys

from affine_responses import need

UTIL = Path(__file__).resolve().parent
OUTPUT = UTIL.parent / 'output'
LEGS = ('transport_checks', 'terminal_slope_checks', 'mixed_resonance_checks',
        'transport_controls', 'aligned_collapse_checks', 'mixed_polynomial_checks',
        'mixed_single_edge_checks', 'mixed_three_edge_certificate')


def main():
    OUTPUT.mkdir(exist_ok=True)
    results = {}
    for name in LEGS:
        target = OUTPUT / (name + '_results.json')
        target.unlink(missing_ok=True)
        with (OUTPUT / (name + '.log')).open('w') as stream:
            result = subprocess.run([sys.executable, '-O', str(UTIL / (name + '.py'))],
                                    stdout=stream, stderr=subprocess.PIPE,
                                    text=True, check=False)
        if result.returncode:
            print(result.stderr, file=sys.stderr)
        need(result.returncode == 0, name + ': exact obligations under optimized Python')
        need(target.is_file(), name + ': fresh output')
        results[name] = json.loads(target.read_text())
    transport = results['transport_checks']
    need(sum(transport[k]['leading']['matches'] for k in ('K306', 'K15601')) == 164,
         'declared constant-scale identity domain')
    need(transport['actual_sign']['R'] == '51/128', 'actual sign refutation')
    terminal = results['terminal_slope_checks']
    need(sum(terminal[k]['checks'] for k in ('K306', 'K15601')) == 356,
         'terminal slope domain with reductions, fallbacks and canceled labels')
    need(results['mixed_resonance_checks']['K15601']['matches'] == 177,
         'actual mixed repunit identity domain')
    control = results['transport_controls']
    need(len(control['native_controls']) == 4 and control['full_map_decodes'] == 3905,
         'all native controls and complete-map decoding domain')
    need(not results['aligned_collapse_checks']['canonical'],
         'aligned-collapse test retains its noncanonical limitation')
    mixed = results['mixed_single_edge_checks']
    need(mixed['K1'] == '0' and mixed['actual_units'] == ['1/24', '1/162']
         and mixed['gap_bound_passed'] and mixed['forbidden_word_checks'] == 20,
         'actual mixed witness and one-edge residual bound')
    cover = results['mixed_three_edge_certificate']['certificate_checks']
    need([(r['complete_prefixes'], r['leaves'], r['bound_s']) for r in cover]
         == [(5, 4, 6), (490, 24, 21)], 'complete finite obstruction cover')
    print(json.dumps(dict(legs=len(LEGS), leading_matches=164, terminal_slopes=356,
                          mixed_repunit_matches=177, actual_sign='51/128', mixed_K1='0',
                          prefix_cover=cover, native_controls=4)))


if __name__ == '__main__':
    main()
