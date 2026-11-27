"""Verify the paired 5/2-band cover and exact finite 8/3-band constructions.

Run from the repository root with uv run --no-sync python -O followed by
this file's path. Both modes run the full check, in seconds, with exact
Python integer and Fraction arithmetic. The cover treats ALL positive odd
inputs greater than one, not a bounded input census. The arbitrary-length
construction is proved in _proof.md; finite instances check its implementation.
These checks do not exclude all paired cycles or prove a height-dependent
dwell bound. No external data or optional packages are needed.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from cover import control_cycles, cover, critical_window, grammar_check, native
from fraction_cover import fraction_cover


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        grammar = grammar_check()
        bands = [cover(2, 1, 7), cover(9, 4, 10), cover(5, 2, 41)]
        base = cover(5, 2, 41, minimum_start=1)
        critical = [critical_window(n) for n in (1, 4, 16, 40, 41, 96, 256, 1024)]
        controls = control_cycles()
        rational_counts, rational_last = fraction_cover()
    except (ValueError, ArithmeticError) as error:
        checker.check('exact construction obligations', False, str(error))
        return checker.finish()
    checker.check('all binary words through ten have the stated grammar', grammar == 2046)
    checker.check('the all-input covers close at the stated depths',
                  all(row['closed'] for row in bands)
                  and [len(row['layers']) for row in bands] == [7, 10, 41])
    checker.check('rational-line cover with native residue lifting agrees at every depth',
                  rational_counts == [row['cylinders'] for row in bands[-1]['layers']])
    witness = bands[-1]['last_witness']
    checker.check('forty rows occur for arbitrarily large ordinary inputs',
                  witness['length'] == 40 and witness['upper'] is None
                  and witness['word'] == '2122122112212211221221221122122112212212'
                  and witness['start'] == 14727720994710254393)
    checker.check('both implementations produce the complete same sharp cylinder',
                  rational_last == (witness['word'], (witness['lower'], witness['upper'],
                                                    witness['residue'], witness['modulus'])))
    for multiple in (0, 1, 17):
        values = native(witness['start'] + multiple * witness['modulus'],
                        tuple(map(int, witness['word'])))
        checker.check(f'native forty-row witness at cylinder lift {multiple}',
                      2 * max(values) <= 5 * min(values))
    checker.check('the omitted base is a genuine nonclosing control',
                  not base['closed'] and base['last_witness']['start'] == 1
                  and set(base['last_witness']['word']) == {'2'})
    checker.check('critical-band construction reaches every requested depth',
                  [row['length'] for row in critical] == [1, 4, 16, 40, 41, 96, 256, 1024])
    checker.check('critical-band integer countercontrol exceeds forty rows',
                  critical[-1]['start'] > 1 and critical[-1]['length'] == 1024
                  and 3 * critical[-1]['maximum'] <= 8 * critical[-1]['start'])
    checker.check('eight controls keep their native recurrences and grammar', len(controls) == 8)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'checks.json').write_text(json.dumps(
        {'bands': bands, 'base_control': base, 'critical_windows': critical,
         'native_controls': controls}, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
