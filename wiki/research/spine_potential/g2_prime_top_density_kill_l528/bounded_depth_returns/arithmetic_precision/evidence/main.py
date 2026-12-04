"""Exact finite checks for periodic precision, affine-run Padé forms,
binary-perturbed auxiliary lattices and ordinary pd-chain controls.

Reconstruct 11312 marked CRT windows, all 44594 maximal periodic factors
through 45 runs, the complete band-60 starred sets, the pd family at
r=1,2,5,13,34, the declared Gaussian and fitted rectangle orders, every
binary local profile at n=4,6, and Thue--Morse lattice orders through 48.
Integer and Fraction arithmetic certifies the conclusions. Floating-point
logarithms and elapsed times are descriptive only.
Dependencies: standard library, NumPy, SymPy and repository tools.Checker.
Run from repository root: uv run --no-sync python <this directory>/main.py
Expected runtime: under three minutes. Quick retains all finite coverage.
No uniform two-image estimate, general P5 count or fixed-source H2 bound
is certified by these finite computations.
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
    fresh = Path(tempfile.mkdtemp(prefix='precision_', dir=output))
    env = dict(os.environ, P5_PRECISION_OUTPUT=str(fresh))
    checker = Checker()
    for name in ('structural', 'pade_forms', 'rectangles', 'auxiliary_lattice'):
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
    structural = json.loads((fresh / 'structural.json').read_text())
    checker.check(
        'complete CRT grid', structural['periodic']['crt_marked_cases'] == 11312
    )
    checker.check(
        'complete periodic grid',
        structural['repetition']['maximal_factors_checked'] == 44594,
    )
    local = json.loads((fresh / 'auxiliary_lattice_local.json').read_text())
    checker.check(
        'complete local profiles',
        [r['complete_local_profiles'] for r in local] == [64, 512],
    )
    checker.check(
        'positive certified pair margins',
        all(r['minimum_certified_pair_margin'] > 0 for r in local),
    )
    print('Disposable output:', fresh)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
