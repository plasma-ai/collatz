"""Certify the complete finite remainder of matched exponent-one separation.

Default: all 16666 cores g=5 mod 6 below 100000, directed integer logarithm
enclosures and exact Pell recurrences. No floating point, cached success or
external files. The infinite reduction is the owning mathematical proof.
"""

from fractions import Fraction
from pathlib import Path
import json

from tools import Checker, evidence_parser
from util import finite


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    live = False
    try:
        finite.check(False, 'deliberate failure test')
    except ArithmeticError:
        live = True
    checker.check('failed obligations survive optimization', live)
    result = finite.run()
    checker.check('complete finite core domain', result['count'] == 16666)
    checker.check(
        'nonbase points excluded in every finite core',
        result['all_solutions'] == 'j=J=t=R=S=1 only',
    )
    g = 100000
    q = 2500 * (g + 1)
    e = Fraction(3, 50) * (Fraction(g) - Fraction(1, 2)) ** 2
    checker.check('large-core starting inequalities', e > 2 * q and q < g * g)
    checker.check('exponential comparison boundary', 2**100 > 10**30 and g > 960)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'certificate_summary.json').write_text(json.dumps(result, indent=2) + '\n')
    print('All 16666 finite cores: base only. Infinite range requires the owning proof.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
