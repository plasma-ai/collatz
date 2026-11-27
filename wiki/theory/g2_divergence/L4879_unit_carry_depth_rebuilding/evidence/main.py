"""Fixed ordinary counterexamples to depth nonincrease and source-bit charging."""

import runpy
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = runpy.run_path(str(Path(__file__).parent / 'util' / 'checks.py'))
    for name in ('unit_rebuilding', 'zero_lift_entry'):
        try:
            result = checks[name]()
            checker.check(name, True, str(result))
        except Exception as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
