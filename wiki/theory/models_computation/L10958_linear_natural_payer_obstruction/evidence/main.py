"""Full exact author replay; --quick has identical coverage.

See evidence/_index.md for the finite domains and proof limitations.
"""
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    checker = Checker()
    for name in SCRIPTS:
        command = [sys.executable]
        if not __debug__:
            command.append('-O')
        command.append(str(here / 'util' / name))
        result = subprocess.run(command, text=True, capture_output=True)
        if result.returncode:
            print(result.stdout)
            print(result.stderr, file=sys.stderr)
        checker.check(name + ': exact obligations', result.returncode == 0,
                      'nonzero exit' if result.returncode else '')
    return checker.finish()


SCRIPTS = ['finite_state_periods.py', 'linear_bimachine_test.py', 'linear_gate_lift.py']

if __name__ == '__main__':
    raise SystemExit(main())
