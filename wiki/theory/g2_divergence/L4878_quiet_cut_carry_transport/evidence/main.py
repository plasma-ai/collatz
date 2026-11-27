"""Exact tests of phase conjugations and the scaled carry, at their finite scope."""

import runpy
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = runpy.run_path(str(Path(__file__).parent / 'util' / 'checks.py'))
    for name in ('phase_conjugations', 'actual_scaled_updates', 'signed_controls'):
        try:
            result = checks[name]()
            checker.check(name, True, str(result))
        except Exception as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
