"""Deterministic exact evidence; see the local scope page.

Run from the repository root. Full and quick modes have the same coverage.
"""
import runpy
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    base = Path(__file__).resolve().parent / 'util'
    for name in ['departures.py', 'structured_sources.py', 'changing_returns.py', 'general_center_controls.py']:
        try:
            runpy.run_path(str(base / name))
        except Exception as exc:
            checker.check(name, False, str(exc))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
