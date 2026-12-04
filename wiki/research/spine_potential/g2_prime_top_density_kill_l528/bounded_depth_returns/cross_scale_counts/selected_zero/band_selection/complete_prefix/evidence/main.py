# evidence: full
"""Rebuild and check complete-prefix counts and the shared past-variance bound.

Run from the repository root with:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/evidence/main.py

Full domain: complete literal bands 12,18,27,40,60,91; prefix depths 0..11;
the complete band-60 past tree and unresolved depths 0..35; three independent
transported-tail reconstructions; native guarded controls through band136.
Rebuilds every intermediate, including the C++ programs, in a new ignored
output directory. No cached success or private input is consumed. Dependencies:
Python standard library, tools.Checker, the existing affine cylinder module,
the sibling native_histories.json, and clang++ or g++ with C++17/__int128.
C++ uses bounded exact unsigned 128-bit arithmetic only through band91;
Python uses integers and Fractions, with rational upper bounds on square roots.
One thread, under 4 GiB, usually a few minutes. --quick has the same coverage.
Finite evidence does not establish a uniform supplier, P5 exclusion or H2.
Failures remain active under python -O and produce a nonzero exit.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('Full coverage retained; no reduced mode.', flush=True)
    here = Path(__file__).resolve().parent
    util = here / 'util'
    output = here / 'output'
    output.mkdir(exist_ok=True)
    fresh = Path(tempfile.mkdtemp(prefix='complete_', dir=output))
    env = dict(os.environ, P5_PREFIX_EVIDENCE_OUTPUT=str(fresh))
    compiler = shutil.which('clang++') or shutil.which('g++')
    checker = Checker()
    checker.check('C++17 compiler available', compiler is not None)
    if compiler is None:
        return checker.finish()

    def run(label, command):
        start = time.monotonic()
        print(f'Checking {label}', flush=True)
        log = fresh / (label.replace(' ', '_') + '.log')
        with log.open('w') as stream:
            result = subprocess.run(
                command, env=env, stdout=stream, stderr=subprocess.STDOUT, check=False
            )
        checker.check(
            label, result.returncode == 0, f'Exit {result.returncode}; details in {log}'
        )
        print(f'Elapsed seconds: {time.monotonic() - start:.2f}', flush=True)
        return result.returncode == 0

    for name in ('aggregate', 'completion_profiles'):
        if not run(
            'compile ' + name,
            [
                compiler,
                '-O3',
                '-std=c++17',
                str(util / (name + '.cpp')),
                '-o',
                str(fresh / name),
            ],
        ):
            return checker.finish()
    for b in (40, 60, 91):
        command = [str(fresh / 'aggregate'), str(b), str(fresh / f'aggregate_{b}.json')]
        if b != 91:
            command.append('dump')
        if not run(f'complete band {b}', command):
            return checker.finish()
    for b in (60, 91):
        if not run(
            f'complete prefixes {b}',
            [
                str(fresh / 'completion_profiles'),
                str(b),
                str(fresh / f'completion_{b}.json'),
            ],
        ):
            return checker.finish()
    helpers = (
        'independent_sets',
        'analyze_partition',
        'prefix_completion_test',
        'analyze_completions',
        'check_controls',
        'current_comparison',
        'weight_cone',
        'marginal_correction',
        'past_variance',
        'variance_certificate',
        'path_variance',
        'tail_weight_check',
        'check_press_controls',
        'check_results',
    )
    for name in helpers:
        if not run(name, [sys.executable, str(util / (name + '.py'))]):
            return checker.finish()
    result = json.loads((fresh / 'path_variance_result.json').read_text())
    print('Exact path upper bound:', result['total_upper'], flush=True)
    print('Disposable detailed results:', fresh, flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
