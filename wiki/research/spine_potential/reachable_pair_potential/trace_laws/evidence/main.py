"""Exact affine-law witnesses and explicitly numerical positive-fold tests.

Run from the repository root with uv run --no-sync python <this path>.
Full and --quick run identical coverage: sources through 65536 for the
stopped laws, exact mod-729 counterexample, 61440 matched-power source
steps, and floating laws through depth 11. Runtime is normally seconds.
Python integers/Fraction carry exact obligations; numpy binary64 FFT and
fold values are diagnostics only. No infinite-time limit is checked.
"""
from pathlib import Path
import os
import subprocess
import sys
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    root = Path(__file__).resolve().parent
    env = dict(os.environ)
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
                'VECLIB_MAXIMUM_THREADS'):
        env[key] = '1'
    for name in ('exact_repairs.py', 'stopped_law.py', 'press_positive.py'):
        result = subprocess.run([sys.executable, '-O', str(root/name)],
                                env=env, capture_output=True, text=True)
        checker.check(name, result.returncode == 0,
                      (result.stderr + result.stdout)[-3000:] if result.returncode else '')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
