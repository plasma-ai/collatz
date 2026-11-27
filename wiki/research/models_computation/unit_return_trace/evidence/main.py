"""Replay all retained unit-return constructions and exact finite certificates.

Default: all eight calibration fixtures, the noncoprime raw-map control,
window widths 1 through 10, and all four finite Dirichlet heights.
Python integer/Fraction arithmetic; C++17 is used only for exhaustive raw
functional graphs. A C++ compiler named c++ must be on PATH. See _index.md
for exact scope and runtime. No theorem obligation uses a bare assert.
"""
from pathlib import Path
import os
import subprocess
import sys
from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
OUT = BASE / 'output'
STAGES = ('native_complex', 'binary_prefix', 'prefix_glue', 'halving_counterexample',
          'cartier', 'binary_boundary', 'raw_core', 'relative_pairs', 'window_rank',
          'height_certificate', 'dirichlet')

def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--only', choices=STAGES, nargs='+', help='explicitly limit the checked clauses')
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    env = dict(os.environ, PYTHONHASHSEED='0')
    python = [sys.executable] + (['-O'] if sys.flags.optimize else [])
    for stage in args.only or STAGES:
        log = OUT / (stage + '.log')
        with log.open('w') as stream:
            if stage == 'raw_core':
                executable = OUT / 'raw_core'
                built = subprocess.run(['c++','-std=c++17','-O2',str(BASE/'util/raw_core.cpp'),'-o',str(executable)], stdout=stream, stderr=subprocess.STDOUT, env=env, check=False)
                result = built
                if built.returncode == 0:
                    with (OUT/'raw_core.jsonl').open('w') as raw:
                        result = subprocess.run([str(executable)],stdout=raw,stderr=stream,env=env,check=False)
                    if result.returncode == 0:
                        result = subprocess.run([*python,str(BASE/'util/raw_core_check.py')],stdout=stream,stderr=subprocess.STDOUT,env=env,check=False)
            else:
                result = subprocess.run([*python,str(BASE/'util'/f'{stage}.py')], stdout=stream, stderr=subprocess.STDOUT, env=env, check=False)
        checker.check(stage, result.returncode == 0, log.read_text()[-3000:])
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
