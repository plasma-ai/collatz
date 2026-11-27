"""Exact witnesses for primitive paired rational period superposition.

From the repository root run uv run --no-sync python -O followed by this
file's path. Full and quick modes have identical scope: reconstruct the
7052- and 256414-block witnesses and replay all their native odd rows;
also reconstruct the three- and four-mask examples at the macro level.
Check arbitrary macro mixing, a guarded larger alphabet, mechanical
commutators and two localized-rotation scope controls as well.
Integer and Fraction arithmetic only; expected runtime is several seconds
to a minute. The infinite family is proved in _proof.md, not by this check.
Outputs are disposable. All exact inputs are the displayed macro recipes
and component periods below; no private file or cached success is read.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser
from util.superposition import construct, tall_macros
from util.repairs import (localized_checks, macro_separation_checks,
                          mechanical_checks, wide_alphabet_check)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    rows = []
    try:
        small = construct((2, 0), (0, 2), (41, 43), True)
        rows.append(small)
        checker.check('small primitive counterexample and every native row',
                      small['blocks'] == 7052 and small['expansions'] == 3526
                      and small['denominator_bits'] == 1659
                      and small['root_Y_bits'] == 1662
                      and small['odd_checks'] == 21156)
        u, v = tall_macros()
        tall = construct(u, v, (53, 59), True)
        rows.append(tall)
        checker.check('guarded primitive counterexample and every native row',
                      tall['blocks'] == 256414 and tall['expansions'] == 106318
                      and tall['denominator_bits'] == 49287
                      and tall['root_Y_bits'] == 49295
                      and tall['block_checks'] == 256414
                      and tall['odd_checks'] == 875560
                      and tall['guard_above_eleven'])
        for periods in ((7, 10, 13), (5, 7, 9, 11)):
            row = construct(u, v, periods, False)
            rows.append(row)
            checker.check(f'{len(periods)} disjoint masks reconstruct one primitive cycle',
                          row['primitive'] and row['guard_above_eleven'])
        repairs = {'separation': macro_separation_checks(),
                   'wide_alphabet': wide_alphabet_check(),
                   'mechanical': mechanical_checks(),
                   'localized': localized_checks()}
        checker.check('polynomial repairs and exact scope controls',
                      repairs['separation']['short_primitive_words'] == 10
                      and repairs['wide_alphabet']['alphabet_size'] == 131072
                      and len(repairs['mechanical']) == 3
                      and len(repairs['localized']['cycles']) == 2)
    except (ValueError, ArithmeticError) as error:
        checker.check('exact construction obligations', False, str(error))
        return checker.finish()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'checks.json').write_text(json.dumps(rows, indent=2) + '\n')
    (output / 'repairs.json').write_text(json.dumps(repairs, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
