"""Exact finite checks for L10967; --quick has the same scope.

Run from the repository root with uv run --no-sync python on this file.
Uses exact integers/fractions and deterministic finite inputs; no solver.
Expected runtime: several seconds. This does not verify the unbounded proof.
"""
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    (here / 'output').mkdir(exist_ok=True)
    checker = Checker()
    for filename in ('junctions.py', 'tagged_edits.py', 'region_bounds.py'):
        command = [sys.executable]
        if not __debug__:
            command.append('-O')
        command.append(str(here / 'util' / filename))
        result = subprocess.run(command, text=True, capture_output=True)
        print(result.stdout, end='')
        if result.returncode:
            print(result.stderr, file=sys.stderr)
        checker.check(filename, result.returncode == 0, 'nonzero exit' if result.returncode else '')
        if result.returncode:
            break
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
