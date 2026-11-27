"""Exact controls, complete ordinary histories and a finite pruned search.

Run from the repository root. Quick mode reduces the two complete source ranges.
The universal price is open; passing these tests supplies no proof of it.
"""

import runpy
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = runpy.run_path(str(Path(__file__).parent / 'util' / 'checks.py'))
    for name in ('local_controls', 'guarded_originals', 'binary_lift_beam'):
        try:
            result = checks[name]()
            checker.check(name, True, str(result))
        except Exception as error:
            checker.check(name, False, str(error))
    complete = runpy.run_path(str(Path(__file__).parent / 'util' / 'complete_prices.py'))
    for name in ('rational_control', 'one_lift_control', 'complete_originals', 'complete_range'):
        try:
            result = complete[name](quick=args.quick) if name.startswith('complete_') else complete[name]()
            checker.check(name, True, str(result))
        except Exception as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
