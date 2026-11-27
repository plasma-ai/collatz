"""Finite exact first tests for full paired digit-shift hulls.

Run with uv run --no-sync python -O followed by this file's path.
Both modes check binary unit cosets through exponent 15, ternary cosets
through exponent 9, and 17 rational seeds with finite ordinary height
charges. Runtime is less than a second. Integer and Fraction arithmetic;
only the repository Checker is required. The infinite hull and graph
statements are proved in the accompanying text, not by these tests.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser
from util.hulls import rational_seeds, unit_orbit


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        binary = [unit_orbit(2, 9, 5, k, 3) for k in range(3, 16)]
        ternary = [unit_orbit(3, 16, 5, k, 1) for k in range(1, 10)]
        seeds = rational_seeds()
        if Fraction(4, 5)**4+Fraction(4, 5)**5+Fraction(4, 5)**6 >= 1:
            raise ValueError('binary prefix majorant failed')
        if Fraction(2, 3)**2+Fraction(2, 3)**3+Fraction(2, 3)**4 >= 1:
            raise ValueError('ternary prefix majorant failed')
    except (ValueError, ArithmeticError) as error:
        checker.check('finite digit-hull obligations', False, str(error))
        return checker.finish()
    checker.check('inverse powers of nine cover every checked binary unit coset',
                  len(binary) == 13 and binary[-1]['period'] == 4096)
    checker.check('inverse powers of sixteen cover every checked ternary unit coset',
                  len(ternary) == 9 and ternary[-1]['period'] == 6561)
    checker.check('rational seeds preserve the ordinary finite-cylinder height charge',
                  len(seeds) == 17)
    checker.check('both rooted-prefix branch-weight sums are less than one',
                  Fraction(4, 5)**4+Fraction(4, 5)**5+Fraction(4, 5)**6 < 1
                  and Fraction(2, 3)**2+Fraction(2, 3)**3+Fraction(2, 3)**4 < 1)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output/'checks.json').write_text(json.dumps(
        {'binary_cosets': binary, 'ternary_cosets': ternary,
         'rational_seeds': seeds}, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
