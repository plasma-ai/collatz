"""Exact finite checks for global canonical tails and height separation.

The default run rebuilds literal rational sources, finite window selections,
all 1691 retained gaps and their 8076 support cuts, internal prime cylinders,
full cyclic responses, four optimal deletion losses, a stable product-cylinder
counterexample, and the four integer control cycles. GMP rational and integer
comparisons decide every obligation; displayed floating logarithms are only
descriptive. No probability limit or external separation theorem is certified.
"""
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys

from gmpy2 import mpq
from tools import Checker, evidence_parser

HOME = Path(__file__).resolve().parent
OUTPUT = HOME / 'output'
OUTPUT.mkdir(exist_ok=True)
CHECKER = Checker()


def require(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def run(name, *args, result=None):
    product = OUTPUT / ((result or name) + '.json')
    product.unlink(missing_ok=True)
    with (OUTPUT / (name + '.log')).open('w') as stream:
        process = subprocess.run(
            [sys.executable, '-O', str(HOME / 'util' / (name + '.py')), *args],
            stdout=stream, stderr=subprocess.STDOUT, check=False)
    require(process.returncode == 0, name + ': fresh optimized exact replay')
    return json.loads(product.read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    print('Coverage: complete declared finite global-tail replay', flush=True)
    windows = run('window_probe', '15601', '1', '6', '17,120,600',
                  result='window_probe_15601_1_6')
    require([r['forms'] for r in windows] == [26908, 74351, 82304],
            'three declared full width-six windows')
    constants = run('constants')
    require({k: constants['constants'][k] for k in
             ('words', 'zero_leading', 'nonzero_constants')} ==
            dict(words=1364, zero_leading=156, nonzero_constants=144),
            'formal constant finite domain')
    require(sum(r['rows'] for r in constants['peak']) == 31202,
            'two entire literal peak-reference checks')
    content = run('full_content')
    require(sum(r['forms'] for r in content['canonical']) == 5085 and
            sum(r['cuts'] for r in content['canonical']) == 15133,
            'all declared canonical forms and unrolled cuts')
    require([r['full'][0] for r in content['controls']] == [54, 102, 198, 390],
            'noncanonical content counterfamily retained')
    require([(r['width'], r['full'][0]) for r in content['canonical_linear_controls']]
            == [(64, 32), (256, 128), (512, 256)],
            'three literal canonical large-content witnesses')
    binary = run('binary_cylinder')
    require(binary['canonical_completions'] == 64 and
            binary['counts'] == {'6': 16, '12': 4, '18': 1},
            'full-closure binary internal cylinder atoms')
    ternary = run('ternary_cylinder')
    require((ternary['completions'], ternary['distinct_state_residues'],
             ternary['max_atom'], ternary['hits']) == (16, 4, 4, 0),
            'ternary internal cylinder including the partial-digit limitation')
    regressions = run('regressions')
    require(len(regressions['control_cycles']) == 4,
            'four native integer control cycles')
    response = run('response')
    require(len(response['retained_profiles']) == 35 and
            [r['forms'] for r in response['wide_families']] ==
            [2419, 2419, 3780, 3840, 3780], 'response profile domains')
    require(response['exact_coins']['configurations'] == 256 and
            response['exact_coins']['full_closure_replays'] == 10,
            'eight coins and ten complete closure replays')
    survival = run('survival')
    losses = survival['wide_losses']
    require([r['width'] for r in losses] == [31, 61, 127, 251] and
            all(r['subset_check']['subsets'] == 4096 and
                r['subset_check']['zero_free_residuals'] == 1 for r in losses),
            'every residual subset and optimal amplitude survival')
    require(all(mpq(r['theta']) * 15601**4 < 1 for r in losses[-2:]),
            'two exact counterexamples to loss at most four log2 K')
    require(not any(r['close'] for r in losses),
            'amplitude-loss counterexamples do not assert close gaps')
    matched = run('matched_top')
    require(len(matched) == 4, 'four exact matched-top decompositions')
    local = run('local_certificate')
    require(local['forms'] == 35 and local['free_random_blocks'] == 4081 and
            local['cylinder_probability_power2'] == -72 and
            local['all_local_norms_at_least'] == 246 and local['response_coins'] == 0,
            'whole product cylinder and all support-local candidates')
    require(local['close_gap_outward'] ==
            ['78148267/125000000', '156365339/250000000'] and
            local['outside_strict_pair']['all_completions'],
            'exact gap enclosure and preserved nonlocal strict pair')
    retained = run('retained')
    counts = Counter()
    for row in retained:
        counts.update(row['counts'])
    require(counts == {'gaps': 1691, 'cuts': 8076} and
            all(r['response_coins'] == {'0': r['counts']['gaps']} for r in retained),
            'all retained gaps have zero usable global-response coins')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
