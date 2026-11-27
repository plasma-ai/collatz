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
        result = runpy.run_path(str(base / 'edit_checks.py'))['run_checks']()
        checker.check('complete signatures and original edit witnesses', result == 27)
    except Exception as error:
        checker.check('complete signatures and original edit witnesses', False, str(error))
    try:
        result = runpy.run_path(str(base / 'formal_cost.py'))['run_checks']()
        checker.check('512 exact formal steps with explicit parity failure', result == dict(odd_index=1, value='4'))
    except Exception as error:
        checker.check('512 exact formal steps with explicit parity failure', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
