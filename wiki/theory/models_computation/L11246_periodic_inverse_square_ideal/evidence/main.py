"""Check the periodic inverse obstruction and its source-pair repairs.

Run from the repository root with uv run --no-sync python <this file>.
Exact integers/rationals and python-flint; uses the retained L11244 inputs
and adjacent construction helpers. Checks 22 retained pairs and three
mandatory inverse fixtures, whole product images through d=41, cubic ideal
matrices through d=257, twelve defects, and the carry correction. Expected
runtime a few minutes, single-threaded; no quick mode. This finite evidence
does not replace the infinite square-ideal proof or supply a native metric.
"""

import contextlib
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import arc_repairs
import bezout_test
import periodic_transfer
import repair_tests
import source_pairs


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    modules = [bezout_test, source_pairs, periodic_transfer, arc_repairs, repair_tests]
    for module in modules:
        with (output / (module.__name__ + '.txt')).open('w') as stream:
            with contextlib.redirect_stdout(stream):
                module.main()
        check.check(module.__name__ + ': all exact predicates', True)
    read = lambda name: json.loads((output / (name + '.json')).read_text())
    check.check('twenty-five complete inverse comparisons', len(read('bezout_test')) == 25)
    pairs = read('source_pairs')
    check.check('complete source and two-slot domain',
                len(pairs['cases']) == 22 and pairs['source_pair_comparisons'] == 4779
                and pairs['two_slot_checks'] == 256)
    ring = read('periodic_transfer')
    check.check('sixteen exact ideal quotients',
                [v['d'] for v in ring] == [5,6,7,8,9,10,11,13,17,21,25,33,41,65,129,257])
    repairs = read('repair_tests')
    check.check('squared-height finite first test and twelve defects',
                len(repairs['quadratic_transfer_first_test']) == 22
                and all(v['fits_J2H2'] for v in repairs['quadratic_transfer_first_test'])
                and len(repairs['periodic_defects']) == 12)
    arc = read('arc_repairs')
    check.check('exact positive ordinary carry fixture',
                arc['source'] == '271694121926656'
                and arc['ordinary_difference'] == '1587262066262015'
                and arc['carried_difference'] == '12400484892672')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
