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
        result = runpy.run_path(str(base / 'record_checks.py'))['run_checks']()
        checker.check('1026 complete paired histories, envelopes and exact controls', result == 1026)
    except Exception as error:
        checker.check('1026 complete paired histories, envelopes and exact controls', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
