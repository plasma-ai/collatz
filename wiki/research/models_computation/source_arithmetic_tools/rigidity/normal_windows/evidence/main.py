"""Exact evidence for normal-window closures and the source-aware height gap.

The default checks all 63 retained native rows with full original refunds,
natural coefficient and two-shift identities, the three norm constructions,
selected normal-window kernels, quotient area and parity, all 2048 binary
eleven-digit words, the normal interleaved extension, and signed/cycle/q=2
controls. --quick omits the homogeneous grids and exhaustive parity census.
Infinite conclusions rest on the filed proofs; no finite run proves the
open native useful-row rate. All required inputs are anchored to this file.
Products in output/ are disposable logs, never inputs or cached verdicts.
"""

from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent


def main():
    args = evidence_parser(__doc__).parse_args()
    output = BASE/'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    print('Coverage:', 'all retained examples; reduced grids' if args.quick else
          'all retained examples, homogeneous grids and parity census', flush=True)
    for name in ('closures', 'norms_native', 'geometry', 'interleaved'):
        print('Checking', name, flush=True)
        command = [sys.executable, '-O', '-B', str(BASE/'util'/(name+'.py'))]
        if args.quick:
            command.append('--quick')
        logpath = output/(name+'.log')
        with logpath.open('w') as log:
            result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT,
                                    check=False)
        if not checker.check(name, result.returncode == 0):
            print(logpath.read_text()[-7000:])
            return checker.finish()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
