"""Finite exact controls for L4280; the arbitrary-width proof is in _proof.md.

From the repository root:
uv run --no-sync python wiki/theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/evidence/main.py

Full and --quick run the same small computation, normally a few seconds.
Python integers and Fraction are exact. The local util modules enumerate every
rule of widths 1--4, reject each nonprojection using a complete convergent
source and its entire rational image, replay each rejection through its full
period, test separation boundaries, and construct actual positive inverse
inputs rejecting three selected nonlinear rules. They also check the complete
3x-1 cycle at 5,7,10, the complete 5x+1 cycle at 1,3,8,4,2, and 135-step
quinary histories. Finite histories supply no divergence conclusion.

The controls asset retains census stages and exact selected rational witnesses.
No external source, network, private path, or cached success output is required.
Neither these controls nor their count proves the arbitrary-width theorem.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser
from util.exact import check_census_and_controls, image, windows
from util.gap import check_gap


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    try:
        inputs = json.loads((Path(__file__).parent / 'assets' / 'controls.json').read_text())
        census = check_census_and_controls()
        summary = [
            {key: value for key, value in row.items()
             if key not in ('rejections', 'classification_complete', 'projections')}
            for row in census['cases']
        ]
        checks.check('complete width 1--4 classification and exact stage counts',
                     summary == inputs['small_summary'])
        checks.check('every rejected rule has its own complete rational witness',
                     all(len(row['rejections']) == row['rules'] - row['width']
                         and len({item[0] for item in row['rejections']})
                         == len(row['rejections']) for row in census['cases']))
        checks.check('run-end marker on the convergent integer 9',
                     str(image(4, windows(9, 2))) == '271/3')
        checks.check('constant-one rule on all three signed cycle points',
                     census['twin_constant_one'] == [[5, 1, 1], [7, 1, 1], [10, 1, 1]])
        checks.check('quinary cycle and finite-only projection histories',
                     census['quinary_complete_cycle'] == [1, 3, 8, 4, 2]
                     and len(census['quinary_finite_histories']) == 6
                     and all(row['steps'] == 135 and row['scope'] == 'finite only'
                             for row in census['quinary_finite_histories']))
        gap = check_gap()
        checks.check('zero-gap boundary identities and exact positive inverse witnesses',
                     gap == inputs['gap'])
        checks.check('selected rule failures have genuinely nonintegral complete images',
                     all(int(witness['image_denominator']) > 1
                         for case in gap['constructed_violations']
                         for witness in case['witnesses']))
    except (ArithmeticError, KeyError, OSError, RuntimeError, TypeError, ValueError) as error:
        checks.check('exact controls complete without an arithmetic or input failure',
                     False, str(error))
    return checks.finish()


if __name__ == '__main__':
    sys.exit(main())
