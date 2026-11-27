"""Whole-original guard and paid common-future evidence."""

import runpy
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = runpy.run_path(str(Path(__file__).parent / 'util' / 'checks.py'))
    for name in ('paid_join', 'controls'):
        try:
            result = checks[name]()
            checker.check(name, True, str(result))
        except Exception as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
