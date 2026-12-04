"""Exact finite binary-clock evidence; no uniform GH or Collatz proof.

Default: all 42 native source minima, three rational duals and 2126 bank
fixtures. Standard-library integer/rational arithmetic and tools.Checker;
single threaded, roughly a minute and less than 3 GiB. --quick reduces only
the height check to 17 minima; the duals and bank fixtures remain complete.
"""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import bank
import digit_duals
import height


def duals():
    assets = HERE / 'assets'
    raw = json.loads((assets / 'digit_bank_exact_dual.json').read_text())
    rows = [digit_duals.verify(raw, None)]
    ordered = json.loads((assets / 'ordered_digit_bank.json').read_text())
    height.need([raw['width'] for raw in ordered] == [4, 8], 'both ordered repairs')
    rows.extend(digit_duals.verify(raw, raw['width']) for raw in ordered)
    expected = [(None, 245, 258, 13), (4, 18, 34, 7), (8, 258, 514, 19)]
    height.need([(r['width'], r['atoms'], r['coordinates'], r['negative_columns'])
                 for r in rows] == expected, 'exact certificate coverage')
    return '521 exact native atoms; phase constants cancel; all digit drops nonpositive'


def run(owner=None):
    args = evidence_parser(__doc__).parse_args()
    fixtures = json.loads((HERE / 'assets' / 'height_minima.json').read_text())
    groups = {
        'height': lambda: height.check(fixtures, args.quick),
        'duals': duals,
        'bank': lambda: bank.check(fixtures),
    }
    selections = {'L9314': ('height',), 'L9315': ('duals',), 'L9316': ('bank',)}
    selected = selections[owner] if owner else tuple(groups)
    checker = Checker()
    for name in selected:
        try:
            detail = groups[name]()
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(f'{name}: {detail}', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(run())
