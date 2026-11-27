"""Optional finite discovery, separate from the exact evidence entry point.

From the repository root, use this path with --phase-tests to reproduce the
documented density/slice panels. With no flag, select stopped columns for
K=9,H=85,J<=15, residual original budget 128 and reference budget 400.
Options expose the finite search domain. Results go only into ignored output/;
they are candidates, not proofs. Round coefficients into a separate rational
witness and check it before retention. Requires numpy and scipy for the search.
Run one process under an appropriate memory ceiling; no parallel jobs spawn.
"""

import argparse
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase-tests', action='store_true')
    parser.add_argument('--shortcut-depth', type=int)
    parser.add_argument('--band', type=int, default=9)
    parser.add_argument('--horizon', type=int, default=85)
    parser.add_argument('--reference-max', type=int, default=15)
    parser.add_argument('--rounds', type=int, default=100)
    parser.add_argument('--source', choices=('full', 'bad'), default='bad')
    args = parser.parse_args()
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',
               MKL_NUM_THREADS='1')

    def run(name, *parameters):
        subprocess.run([sys.executable, str(HERE / 'util' / (name + '.py')),
                        *map(str, parameters)], check=True, env=env)

    if args.shortcut_depth is not None:
        if args.shortcut_depth < 0:
            parser.error('shortcut depth must be nonnegative')
        run('shortcut_capacity', args.shortcut_depth)
    elif args.phase_tests:
        for name in ('flatness', 'l2flat'):
            run(name, 6, 22, out / (name + '.json'))
        run('l2window', 12, 16, 20, 22, out / 'l2window.json')
        for K in (16, 22):
            run('sparse_regular', K, 64, out / f'sparse_regular_{K}.json')
            run('slice_control', K, 200, out / f'slice_control_{K}.json')
        run('green_cs')
    else:
        if min(args.band, args.reference_max) < 0 or min(args.horizon, args.rounds) < 1:
            parser.error('band indices must be nonnegative and clocks/rounds positive')
        run('stopped_lp', args.band, args.horizon, args.reference_max, 400,
            out / 'candidate.json', args.rounds, args.source)


if __name__ == '__main__':
    main()
