"""Finite calibration for paired ordinary input cylinders and return suppliers.

Both modes enumerate all-phase cylinder minima through twenty-eight rows,
check every odd start from three through 2^22, and enumerate every paired
first homogeneous contraction through
forty odd rows, with exact integers and all initial grammar phases.
They also close two-cylinder compatibility for 190 specified nonzero
integer shifts through six complete blocks, preserving a zero control.
Run with uv run --no-sync python -O followed by this file's path.
Runtime is tens of seconds. No uniform supplier or cycle exclusion is verified.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from calibration import cylinder_minima, direct_input_check
from pair_shifts import finite_shift_checks

TRANS = {0: {1: 1, 2: 3}, 1: {1: 2, 2: 3}, 2: {2: 3}, 3: {2: 0}}


def first_contractions(limit):
    powers = [3**n for n in range(limit + 1)]
    inverses = [{a: pow(powers[n], -1, 1 << (a + 1)) for a in range(n, 2*n + 1)}
                for n in range(limit + 1)]
    counts = [0] * (limit + 1)
    failures = []
    descents = {}

    def visit(word, mask, mass, numerator):
        if len(word) == limit:
            return
        for exponent in (1, 2):
            new_mask = sum(1 << target for target in {
                TRANS[state][exponent] for state in range(4)
                if mask >> state & 1 and exponent in TRANS[state]})
            if not new_mask:
                continue
            new_word = word + (exponent,)
            length, new_mass = len(new_word), mass + exponent
            new_numerator = 3 * numerator + (1 << mass)
            difference = (1 << new_mass) - powers[length]
            if difference < 0:
                visit(new_word, new_mask, new_mass, new_numerator)
                continue
            if difference == 0:
                raise ValueError('unexpected equality of powers')
            counts[length] += 1
            modulus = 1 << (new_mass + 1)
            start = (((1 << new_mass) - new_numerator)
                     * inverses[length][new_mass]) % modulus
            if start == 1:
                start += modulus
            value = start
            for letter in new_word:
                native_numerator = 3 * value + 1
                valuation = (native_numerator & -native_numerator).bit_length() - 1
                if valuation != letter:
                    raise ValueError('terminal cylinder does not replay')
                value = native_numerator >> letter
            if (1 << new_mass) * value != powers[length] * start + new_numerator:
                raise ValueError('affine and native endpoints disagree')
            item = {'length': length, 'word': ''.join(map(str, new_word)),
                    'start': start, 'endpoint': value, 'descent': start - value}
            if length not in descents or start - value < descents[length]['descent']:
                descents[length] = item
            if value >= start:
                failures.append(item)

    visit((), 15, 0, 0)
    return {'limit': limit, 'terminal_counts': counts, 'failures': failures,
            'minimum_descents': list(descents.values())}


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        cylinders = cylinder_minima()
        inputs = direct_input_check()
        result = first_contractions(40)
        shifts = finite_shift_checks()
    except (ValueError, ArithmeticError) as error:
        checker.check('exact cylinder and native arithmetic', False, str(error))
        return checker.finish()
    last = cylinders['census'][-1]
    checker.check('all-phase minima through 28 beat the proposed finite floor',
                  len(cylinders['census']) == 28
                  and all(row['beats_square_root_power'] for row in cylinders['census']))
    checker.check('the complete N28 census and direct N12 minima agree',
                  last['words'] == 98289 and last['minimum'] == 7030501611
                  and last['word'] == '1221122112222221122112222222'
                  and cylinders['direct_minima_through12']
                  == [3, 7, 7, 9, 71, 71, 235, 313, 417, 3849, 17479, 17479])
    checker.check('every ordinary odd input through 2^22 exits with the tested climbing price',
                  inputs['tested_starts'] == 2097151
                  and inputs['records'][-1]['length'] == 21
                  and inputs['records'][-1]['start'] == 3968129)
    checker.check('minimum-rooted and band maxima retain their exact finite scope',
                  inputs['rooted_records'][-1]['length'] == 16
                  and inputs['rooted_records'][-1]['start'] == 844871
                  and [inputs['band_records'][ratio][-1]['length'] for ratio in (2, 4, 16)]
                  == [6, 18, 21])
    checker.check('all 1531 first-contraction words are enumerated',
                  sum(result['terminal_counts']) == 1531)
    checker.check('every tested least nonbase input strictly descends', not result['failures'])
    checker.check('all 190 specified nonzero shifts close within six blocks',
                  len(shifts['shifts']) == 190
                  and all(row['counts'][-1] == 0 for row in shifts['shifts']))
    checker.check('zero shift and the native four-block witness survive',
                  shifts['zero_counts'][-1] > 0 and shifts['witness']['delta'] == 13)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'cylinder_minima.json').write_text(json.dumps(cylinders, indent=2) + '\n')
    (output / 'direct_inputs.json').write_text(json.dumps(inputs, indent=2) + '\n')
    (output / 'first_contractions.json').write_text(json.dumps(result, indent=2) + '\n')
    (output / 'pair_shifts.json').write_text(json.dumps(shifts, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
