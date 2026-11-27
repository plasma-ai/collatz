"""Rebuild the paid module, root, clock and compression controls.

Every probe runs afresh. Exact guards survive Python optimization. Finite
successes do not prove a cofinal estimate on one positive integer history.
"""
from pathlib import Path
import json
import os
import subprocess
import sys
import traceback

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
OUT = HERE / 'output'
NAMES = (
    'staircase', 'decimated', 'first_tests', 'moving_charge',
    'adapted_operators', 'polynomial_module', 'module_scale',
    'module_controls', 'root_filters', 'endpoint_comparison',
    'structural_module', 'complete_words', 'positive_compression',
    'charged_compression', 'isotropic_compression', 'compression_controls',
    'simultaneous_pd_control',
)


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    verdict = Checker()
    OUT.mkdir(exist_ok=True)
    env = dict(os.environ)
    env['PYTHONPATH'] = str(ROOT) + os.pathsep + env.get('PYTHONPATH', '')
    env['PYTHONINTMAXSTRDIGITS'] = '1000000'
    flags = ['-O'] if sys.flags.optimize else []
    try:
        for name in NAMES:
            print('Checking', name, flush=True)
            result = subprocess.run(
                [sys.executable, *flags, str(HERE / 'util' / (name + '.py'))],
                cwd=ROOT, env=env, capture_output=True, text=True,
            )
            (OUT / (name + '.log')).write_text(result.stdout + result.stderr)
            if not verdict.check(name, result.returncode == 0,
                                 result.stderr[-6000:] or result.stdout[-6000:]):
                return verdict.finish()
        verdict.check('complete finite staircase and decimation domains',
                      len(read('staircase')) == 24 and len(read('decimated')) == 50)
        phases = read('first_tests')
        verdict.check('seventy phase encodings and all eligible bursts through stage sixteen',
                      len(phases['phases']) == 70
                      and [r['stage'] for r in phases['bursts']] == list(range(2, 17)))
        verdict.check('all complete-prefix moving charges',
                      len(read('moving_charge')) == 237)
        verdict.check('all-mask and unchanged-source module domains',
                      len(read('module_scale')) == 8 and len(read('module_controls')) == 10)
        verdict.check('root filters and endpoint-only controls',
                      len(read('root_filters')) == 18 and len(read('endpoint_comparison')) == 28)
        verdict.check('structural and adaptive complete-word domains',
                      len(read('structural_module')) == 3 and len(read('complete_words')) == 3)
        verdict.check('six positive-section searches, including the recorded finite failure',
                      len(read('positive_compression')) == 6)
        radical = read('charged_compression')
        isotropic = read('isotropic_compression')
        verdict.check('fifteen paid radical levels and nine isotropic levels',
                      len(radical) == 3 and sum(len(r['results']) for r in radical) == 15
                      and len(isotropic) == 3
                      and sum(len(r['results']) for r in isotropic) == 9)
        controls = read('compression_controls')
        verdict.check('three actual cycle controls preserve the source root',
                      len(controls) == 3
                      and all(int(r['actual_hankel_determinant']) == 0 for r in controls)
                      and all(not r['positive_definite_pair'] for r in controls)
                      and 28 == 27 + 1 and 8 == 9 - 1 and 32 == 25 + 7
                      and 3**3 < 2**5 < 5**3)
        growth = read('simultaneous_pd_control')
        verdict.check('4096 exact abstract growth controls, explicitly not actual words',
                      growth['checked'] == 4096 and not growth['is_actual_word']
                      and growth['min_increment_V_minus_U'] >= 0)
    except Exception:
        traceback.print_exc()
        verdict.check('portable evidence execution', False)
    return verdict.finish()


if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())
