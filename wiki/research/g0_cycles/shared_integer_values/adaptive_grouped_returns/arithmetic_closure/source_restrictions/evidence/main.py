"""Replay two-block exclusion and finite prefix-transport calibrations.

Full exact check only. From the repository root run:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/evidence/main.py

Uses standard Python, gmpy2, tools.Checker and the retained matched-path
implementation. Sequential helpers write disposable products to output/.
Expected runtime below two minutes and memory below four GiB. No external
source proof, infinite supplier or independent review is certified here.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
OUT = BASE / 'output'
CHECKER = Checker(quiet=True)


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


def run(name, *args):
    result = subprocess.run(
        [sys.executable, *( ['-O'] if sys.flags.optimize else []),
         str(BASE / 'util' / (name + '.py')), *args],
        capture_output=True, text=True, check=False,
    )
    (OUT / (name + '.log')).write_text(result.stdout + result.stderr)
    if result.returncode:
        print(result.stderr, file=sys.stderr)
    need(result.returncode == 0, name + ': exact obligations')
    print(name + ': passed', flush=True)


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(exist_ok=True)
    run('two_blocks')
    row = read('two_blocks')
    need((row['tested'], row['positive'], row['odd_positive'],
          row['surviving_divisors']) == (188667, 24911, 12476, 0),
         'complete finite two-block remainder')
    run('local_and_forcing')
    row = read('small_forcing')
    need((row['coprime_canonical_starts'], row['edges']) == (3848336, 28908),
         'small-forcing graph coverage')
    need([(c['q'], c['anchors'], c['paddings']) for c in row['cycles']]
         == [(175, [83], [0]), (269, [247], [1]), (295, [737], [2])],
         'only the three fixed anchors in the exact bounded graph')
    run('native_and_prefix')
    run('cross_content_test')
    row = read('cross_content')['counts']
    need((row['words'], row['domain'], row['candidate_below_bound'],
          row['incoming_pass']) == (100, 99, 14, 0),
         'sample does not reach the eligible cross-content test')
    run('combined_section')
    row = read('combined_section')
    need((row['rectangles'], row['L_bits'], row['q_bits'], row['R_bits'],
          row['v2_L']) == (86736, 1497, 652, 1496, 660)
         and row['L_gt_qU'] and not row['R_below_U'],
         'complete combined-section finite calibration')
    params = json.loads((BASE / 'assets/compressed_words.json').read_text())
    need(len(params) == 2, 'both compressed complete source inputs')
    for item in params:
        name = item['name']
        need(item['head'] == [3, 5, 4, 0] and item['candidate'] == 6718442632655,
             'exact compressed prefix input')
        run('compressed_test', '--r', str(item['zeroes']), '--s',
            str(item['threes']), '--stem', name)
        row = read(name)
        need(row['q_gt_one'] and row['jstar'] == 28
             and row['first_forward_deviation']['step'] == 31,
             'nonintegral complete source and bounded ordinary survival')
        run('prime_sections', '--stem', name)
        run('coupled_sections', '--stem', name)
        result = read(name + '_coupled')
        if name == 'coprime_tail':
            need(len(result['refined_sections']) == 7
                 and all(r['strict'] for r in result['refined_sections']),
                 'all seven refined certificates are strict')
            need(result['combined_class'] == [80249613294185412047,
                                              901947684138138992640],
                 'same-word combined ordinary class')
        else:
            need(result['combined_class'] is None,
                 'empty sections are retained in the combined intersection')
    run('control_refinement')
    controls = read('control_refinement')
    need(len(controls) == 11 and sum(r['simultaneous_sections'] for r in controls) == 412,
         'all eleven native controls and all 412 sections')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
