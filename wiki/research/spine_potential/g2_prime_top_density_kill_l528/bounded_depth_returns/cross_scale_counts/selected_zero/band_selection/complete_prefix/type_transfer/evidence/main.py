"""Full finite evidence for interior intervals and bilateral type transfers.

Regenerate exact complete cylinders at bands 60 and 91; compare independent
oldest/future phase constructions, typed forests, weighted pair certificates,
packet failures, ordinary pd counterexamples and periodic parity comparisons.
Exact integer/rational arithmetic handles counts; mpmath interval arithmetic
encloses the declared 43 selected characters. This is finite evidence, not a
uniform transfer estimate, P5 exclusion, H2 bridge, or independent review.
Requires the repository environment and a C++17 compiler. Allow several minutes.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('Full coverage retained; no reduced mode.', flush=True)
    here = Path(__file__).resolve().parent
    util = here / 'util'
    output = here / 'output'
    output.mkdir(exist_ok=True)
    fresh = Path(tempfile.mkdtemp(prefix='type_', dir=output))
    env = dict(os.environ, P5_TYPE_EVIDENCE_OUTPUT=str(fresh))
    checker = Checker()
    compiler = shutil.which('clang++') or shutil.which('g++')
    checker.check('C++17 compiler available', compiler is not None)
    if compiler is None:
        return checker.finish()

    def run(label, command):
        start = time.monotonic()
        print('Checking ' + label, flush=True)
        log = fresh / (label.replace(' ', '_') + '.log')
        with log.open('w') as stream:
            result = subprocess.run(command, env=env, stdout=stream,
                                    stderr=subprocess.STDOUT, check=False)
        checker.check(label, result.returncode == 0,
                      f'Exit {result.returncode}; details in {log}')
        print(f'Elapsed seconds: {time.monotonic() - start:.2f}', flush=True)
        return result.returncode == 0

    original = here.parent.parent / 'evidence' / 'util' / 'aggregate.cpp'
    for name, source in [('original', original)] + [
            (name, util / (name + '.cpp')) for name in ('interior_profiles', 'type_profiles')]:
        if not run('compile ' + name, [compiler, '-O3', '-std=c++17',
                                      str(source), '-o', str(fresh / name)]):
            return checker.finish()
    if not run('original band 60', [str(fresh / 'original'), '60',
                                   str(fresh / 'aggregate_60.json'), 'dump']):
        return checker.finish()
    for name, stem in [('interior_profiles', 'interior'), ('type_profiles', 'type')]:
        for band in (60, 91):
            if not run(f'{stem} band {band}', [str(fresh / name), str(band),
                       str(fresh / f'{stem}_{band}.json')]):
                return checker.finish()
    for name in ('straightening_check', 'pd_strip_check', 'interior_analysis',
                 'type_analysis', 'packet_transfer', 'full_type_transfer',
                 'future_phase_transfer'):
        if not run(name, [sys.executable, str(util / (name + '.py'))]):
            return checker.finish()
    if not run('periodic comparison', [sys.executable, str(util / 'repetition_check.py'),
                                      '11', str(fresh / 'repetition_result.json')]):
        return checker.finish()
    # Pin the mathematical coverage and substantive finite outcomes, not logs.
    if not run('check coverage', [sys.executable, str(util / 'check_results.py')]):
        return checker.finish()
    print('Disposable results:', fresh, flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
