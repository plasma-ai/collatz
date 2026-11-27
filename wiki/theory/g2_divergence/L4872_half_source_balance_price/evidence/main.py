"""Deterministic exact evidence; see the local scope page.

Run from the repository root. Full and quick modes use the same finite domain.
No cached output or private inputs are read. Failures remain active under -O.
"""
import runpy
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    base = Path(__file__).resolve().parent / 'util'
    try:
        result = runpy.run_path(str(base / 'balance_checks.py'))['run_checks']()
        checker.check('binary cylinders, 4493 original prefixes and exact price controls', result == 4493)
    except Exception as error:
        checker.check('binary cylinders, 4493 original prefixes and exact price controls', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
