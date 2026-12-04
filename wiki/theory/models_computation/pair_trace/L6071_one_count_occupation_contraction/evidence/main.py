"""Exact all-length refutation of one-count deep occupation contraction.

Run from the repository root with uv run --no-sync python -O and this path.
Full and quick modes coincide; expected under one minute and 1 GiB.
Dependencies: standard library and repository Checker/evidence_parser.
Constructs the complete gap-law distributions through count five in
Q(sqrt(2)), verifies positivity and unit mass, checks 155 direct finite
chronological gap products with their omitted tail, and checks the exact
P=3,B=5 and B=10 witnesses. All-length geometric sums are folded modulo
the full multiplicative order of 2. Floating values are display only.
No bounded-block or cumulative renewal inequality is decided.
"""

import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    spec = importlib.util.spec_from_file_location(
        'tilted_offset', HERE / 'util' / 'tilted_offset_checks.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.main()
    witness = result['deep_one_count_witnesses'][0]
    expected_before = [str(F(12943104, 134217727)), str(F(371296, 134217727))]
    denominator = 2417851639229258349412351
    expected_after = [str(F(-134293580054356747670528, denominator)),
                      str(F(155600865661499456762496, denominator))]
    checker.check('exact probability witness at count three, boundary five',
                  witness['P'] == 3 and witness['B'] == 5
                  and witness['probability_before'] == expected_before
                  and witness['probability_after'] == expected_after)
    checker.check('strict violation decided in Q(sqrt(2))',
                  module.Q(*map(F, witness['square_difference'])).sign() > 0)
    checker.check('second deep witness at boundary ten',
                  any(row['P'] == 3 and row['B'] == 10
                      and module.Q(*map(F, row['square_difference'])).sign() > 0
                      for row in result['deep_one_count_witnesses']))
    checker.check('complete normalized laws and independent chronological products',
                  result['normalized_distributions_through'] == 5
                  and result['independent_gap_products_checked'] == 155)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'exact_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
