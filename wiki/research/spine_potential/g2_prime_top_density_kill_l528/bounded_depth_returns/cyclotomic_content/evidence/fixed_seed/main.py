"""Replay the full finite fixed-seed, control, and consumer-fixture witnesses.

From the repository root: uv run --no-sync python <this file's path>.
Only exact integers and reduced rationals are used; standard library and tools.
The default reads sibling assets, re-enumerates the small word grid, and checks
every retained orbit, exit, form, signed switch, and terminal term. Runtime is
seconds. No quick mode: no partial run can certify this complete finite scope.
No infinite exclusion, general boundary coverage, or H2 conclusion is checked.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser
from util.lift_replay import check_lifts
from util.rejections import check_rejections
from util.replay import check_all


def main():
    sys.set_int_max_str_digits(0)
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--assets-dir', type=Path, default=Path(__file__).parent / 'assets')
    args = parser.parse_args()
    checker = Checker()
    names = ('inputs.json', 'census.json', 'parameters.json', 'histories.json',
             'control_minus.json', 'control_five.json', 'fixtures.json', 'lifts.json',
             'lift_a_1196.json', 'lift_a_4966.json', 'lift_a_8876.json', 'lift_a_40806.json')
    try:
        assets = {name: json.loads((args.assets_dir / name).read_text()) for name in names}
        totals = check_all(assets)
        totals['lifts'] = check_lifts(assets, assets['census.json']['candidates'])
        checker.check('full finite census, original-seed consumers, switches, endpoints, controls', True)
        for name, counts in totals.items():
            print(f'{name}: {json.dumps(counts, sort_keys=True)}')
        check_rejections(checker, assets)
    except (ValueError, KeyError, IndexError, TypeError, OSError, OverflowError, ZeroDivisionError) as error:
        checker.check('witness replay', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
