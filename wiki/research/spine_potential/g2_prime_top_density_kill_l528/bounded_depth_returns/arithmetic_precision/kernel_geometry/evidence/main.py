"""Reconstruct the finite auxiliary-kernel rank, content and height checks.

Check all 128/1024/8192 next-row profiles at n=4/6/8, the actual evaluation
map and division kernel on all 64/512 profiles at n=4/6, all assignments
and minors on those smaller profiles, saturated bases through n=32, and
the specified binary-digit-parity cofactor witnesses through n=80.
Arithmetic: exact Python integers, Fraction and python-flint; floating
logarithms and timings are descriptive only. Dependencies: repository
tools.Checker and python-flint. Run from the repository root:
uv run --no-sync python <this directory>/main.py
Expected runtime: under three minutes. Quick retains the full finite scope.
These tests do not prove a uniform height bound, a P5 count or the H2 bridge.
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('Full finite coverage retained.')
    here = Path(__file__).resolve().parent
    output = here / 'output'
    output.mkdir(exist_ok=True)
    fresh = Path(tempfile.mkdtemp(prefix='kernel_', dir=output))
    env = dict(os.environ, P5_KERNEL_OUTPUT=str(fresh))
    checker = Checker()
    for name in ('ranks', 'evaluation', 'lattices', 'minors'):
        print('Checking ' + name, flush=True)
        log = fresh / (name + '.log')
        with log.open('w') as stream:
            result = subprocess.run(
                [sys.executable, '-O', str(here / 'util' / (name + '.py'))],
                env=env,
                stdout=stream,
                stderr=subprocess.STDOUT,
                check=False,
            )
        checker.check(name, result.returncode == 0, f'Exit {result.returncode}; {log}')
        if result.returncode:
            print(log.read_text())
            return checker.finish()
    ranks = json.loads((fresh / 'ranks.json').read_text())
    checker.check(
        'complete next-row profiles',
        [r['profiles'] for r in ranks['complete']] == [128, 1024, 8192],
    )
    cofactor = ranks['cramer'][-1]
    checker.check(
        'exact cofactor failure',
        cofactor['n'] == 80 and cofactor['height_above_threshold'],
    )
    checker.check('cofactor coefficient bits', cofactor['coefficient_bits'] == 34970)
    checker.check(
        'exact-valuation raw margin fails', cofactor['exact_phi_margin_bits'] == -2247
    )
    evaluation = json.loads((fresh / 'evaluation.json').read_text())
    checker.check(
        'complete evaluation profiles',
        [r['complete_profiles'] for r in evaluation] == [64, 512],
    )
    minors = json.loads((fresh / 'minors.json').read_text())
    checker.check(
        'complete minor profiles',
        [r['profiles'] for r in minors['complete']] == [64, 512],
    )
    checker.check(
        'strict content excess example',
        any(
            r['n'] == 32
            and r['label'] == 'digit_parity'
            and r['tropical_v3'] == 3106
            and r['actual_gcd_v3'] == 3110
            and r['prime_to_3_content_bits'] == 1
            for r in minors['large']
        ),
    )
    lattices = json.loads((fresh / 'lattices.json').read_text())
    checker.check('declared lattice grid', len(lattices) == 32)
    print('Disposable output:', fresh)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
