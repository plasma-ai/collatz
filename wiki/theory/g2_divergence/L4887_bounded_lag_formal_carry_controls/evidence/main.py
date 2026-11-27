"""Verify the finite controller, source witnesses, and preparation exclusions."""

import runpy
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    util = Path(__file__).parent / 'util'
    sys.path.insert(0, str(util))
    checks = runpy.run_path(str(util / 'checks.py'))
    checker = Checker()
    for name in ('controller_check', 'control_constructions',
                 'comparability_and_loops', 'near_cycle_prefixes',
                 'ordinary_witnesses', 'finite_preparations', 'entry_unit_minima'):
        try:
            result = checks[name]()
            checker.check(name, True, str(result))
        except Exception as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
