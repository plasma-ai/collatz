"""Check the fuel, complete packets, auxiliary-cycle consequence and interfaces.

From the repository root: uv run --no-sync python -O on this file.
The default runs every declared domain, including the finite seed census and
native signed/S2/V7 controls. Integer and Fraction arithmetic certify every
sign, congruence and completion; floating logarithms only diagnose the fuel.
Expected runtime is under two minutes. No finite test proves uniform P2.
All inputs resolve from the repository; no saved success is an input.
"""

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
COMMON = HERE.parents[1] / 'evidence'
sys.path.insert(0, str(COMMON))
sys.path.insert(0, str(HERE / 'util'))

import checks

GROUPS = ('fuels', 'low_faces', 'census', 'packets', 'returns', 'auxiliary', 'interface', 'antipodes', 'controls')


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--select', choices=GROUPS, action='append')
    args = parser.parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()
    for name in args.select or GROUPS:
        print('Running ' + name, flush=True)
        try:
            if name == 'controls':
                driver = HERE.parents[1] / 'seeded_resets/evidence/main.py'
                result = subprocess.run([sys.executable, '-O', str(driver), '--select', 'controls'], check=False)
                if result.returncode:
                    raise ArithmeticError('native signed controls failed')
                detail = 'native signed and S2/V7 controls'
            else:
                detail = getattr(checks, name)()
            checker.check(name, True)
            print(detail, flush=True)
        except Exception as error:
            checker.check(name, False, str(error))
            return checker.finish()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
