"""Recompute two complete Pell-intersection certificates with exact arithmetic.

Default: both stated fixtures, full-unit checks, exact logarithm enclosures,
proved global index ceilings, rational reduction and exhaustive recurrences.
The analytic justification and source qualification are in the owning proof.
"""
from pathlib import Path
import json
from fractions import Fraction

from tools import Checker, evidence_parser
from util import fixtures


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    live = False
    try:
        fixtures.check(False, 'deliberate failure test')
    except ArithmeticError:
        live = True
    checker.check('failed obligations survive optimization', live)
    rows = fixtures.run()
    checker.check('matched complete intersection', rows[0]['solutions'] == [(1,1,1,1,1)])
    checker.check('unequal complete intersection', rows[1]['solutions'] == [])
    checker.check('certified strict index cutoffs', [r['J_strictly_below'] for r in rows] == [12,9])
    checker.check('displayed rational separation bounds',
                  Fraction(rows[0]['epsilon_lower']) >= Fraction(133,500)
                  and Fraction(rows[1]['epsilon_lower']) >= Fraction(451,1000))
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'certificates.json').write_text(json.dumps(rows, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
