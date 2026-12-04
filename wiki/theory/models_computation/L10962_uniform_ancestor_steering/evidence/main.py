"""Exact finite author checks; --quick has identical coverage."""
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    checker = Checker()
    target = here.parents[1] / 'L10961_fractional_maximum_deficit/evidence/util/maximum_and_ancestors.py'
    command = [sys.executable]
    if not __debug__:
        command.append('-O')
    command.append(str(target))
    result = subprocess.run(command, text=True, capture_output=True)
    if result.returncode:
        print(result.stdout)
        print(result.stderr, file=sys.stderr)
    checker.check('exact finite replay', result.returncode == 0,
                  'nonzero exit' if result.returncode else '')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
