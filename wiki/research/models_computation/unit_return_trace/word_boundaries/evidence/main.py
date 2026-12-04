"""Check phase, strip, radix, and rotation-defect certificates.

Run from the repository root with uv run --no-sync python <this file>.
The default runs every stage, using integers, Fraction and exact SymPy
polynomials. Decimal rates are diagnostics only. Expected runtime is below
two minutes on one thread, with memory below 2 GiB. These checks do not
exclude arbitrary Collatz cycles or prove the open signed-divisor estimate.
"""
from pathlib import Path
import os
import subprocess
import sys

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
STAGES = ('phase_separation', 'signed_tests', 'signed_trace', 'strip_certificate', 'width_two',
          'phase_cover', 'joint_radix', 'rotation_defect', 'high_one_edit', 'assets')


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--only', nargs='+', choices=STAGES,
                        help='Reduced coverage; assets requires every preceding stage.')
    args = parser.parse_args()
    output = BASE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONHASHSEED='0')
    for stage in args.only or STAGES:
        log = output / (stage + '.log')
        with log.open('w') as stream:
            result = subprocess.run(
                [sys.executable, *(['-O'] if sys.flags.optimize else []),
                 str(BASE / 'util' / (stage + '.py'))],
                stdout=stream, stderr=subprocess.STDOUT, env=env, check=False)
        checker.check(stage, result.returncode == 0, log.read_text()[-1800:])
        if result.returncode:
            break
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
