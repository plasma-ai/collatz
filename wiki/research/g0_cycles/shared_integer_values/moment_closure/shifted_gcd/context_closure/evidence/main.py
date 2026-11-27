"""Check the context-spacing certificates and their exact controls.

Run from the repository root:
  uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/context_closure/evidence/main.py

See evidence/_index.md for complete input domains and scope. The checker
uses rational logarithm intervals and integer arithmetic for every claimed
inequality; displayed decimal diagnostics are not certificate inputs.
No files are written. All obligations remain active under python -O.
"""

import json
from fractions import Fraction
from pathlib import Path
import runpy

from tools import Checker, evidence_parser


HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ValueError(message)


def zero_offset_returns():
    records = json.loads((HERE / 'assets' / 'zero_offset_returns.json').read_text())
    require([row['source'] for row in records] == [[4, 0], [6, 0]],
            'two retained ordinary zero-offset interfaces')
    for record in records:
        level, offset = record['source']
        row = record['return']
        residue, bits = row['residue'], row['bits']
        require(0 <= residue < 2**bits, 'canonical ordinary input cylinder')
        require(row['word'][0][0] == 4, 'first odd low exit has k=1')
        starts = [(14 * 2**bits, 14 * residue - 5),
                  (14 * 8**level * 2**bits, 14 * (8**level * residue - offset) - 5)]
        histories = []
        require(len(row['word']) == 2, 'both coupled physical words are retained')
        for (linear, constant), word in zip(starts, row['word']):
            require(len(word) == row['step'], 'complete common clock')
            history = [(Fraction(linear, 14), Fraction(constant + 5, 14))]
            for exponent in word:
                require(exponent > 0 and exponent % 3 == 1, 'allowed physical exponent')
                require(linear % 2**exponent == 0
                        and (3 * constant + 5) % 2**exponent == 0,
                        'whole-cylinder physical divisibility')
                linear, constant = 3 * linear // 2**exponent, (3 * constant + 5) // 2**exponent
                require(linear % 2 == 0 and constant % 2 == 1,
                        'exact physical exponent on the whole cylinder')
                require(linear % 14 == 0 and (constant + 5) % 14 == 0,
                        'ordinary shifted coordinates throughout')
                require(constant > 0, 'positive physical path at every nonnegative cylinder parameter')
                history.append((Fraction(linear, 14), Fraction(constant + 5, 14)))
            histories.append(history)
        lows = []
        next_level, next_offset = row['signature']
        for step in (row['oldstep'], row['step']):
            low, high = sorted(history[step] for history in histories)
            require(high == (8**next_level * low[0], 8**next_level * low[1] - next_offset),
                    'exact repeated pair signature')
            lows.append(low)
        slope, intercept = Fraction(row['slope']), Fraction(row['const'])
        require(lows[1] == (slope * lows[0][0], slope * lows[0][1] + intercept),
                'retained ordinary return domain and affine map')
        require(Fraction(row['fixed']) == intercept / (1 - slope), 'exact affine center')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = runpy.run_path(str(HERE / '_certificates.py'), init_globals={'CHECKER': CHECKER})
    result, fraction = data['out'], data['F']
    expected = json.loads((HERE / 'assets' / 'parameters.json').read_text())
    require(
        all(result['giant_closure_parameters'][key] == value
            for key, value in expected['giant_closure_parameters'].items()),
        'exact finite sample-space parameters for the rational barrier',
    )
    for alphabet, floor, bound, minimum in (
        ('all', 16874602496, '1.698479421e-10', 992331170),
        ('bin', 2**154 + 1, '7.006948989e-46',
         168434045292995556058742473466917631816142893),
    ):
        counts = data['counts'](alphabet)
        _, upper = data['reciprocal_bound'](counts, floor)
        threshold = fraction(bound)
        require(upper < threshold, 'reciprocal bound below the exact published decimal')
        record = data['first_length'](threshold, threshold)
        require(record['m'] == minimum, 'complete one-sided length certificate')
    require(data['valley'](data['counts']('bin'), 154) == [187, 258, 257],
            'binary valley contradiction at the stated depth')
    pairs = runpy.run_path(str(HERE / '_pair_controls.py'), init_globals={'CHECKER': CHECKER})
    require(pairs['checked'] == 3716 and pairs['overlaps'] == 40,
            'complete stated valuation and overlapping-string tests')
    arms = runpy.run_path(str(HERE / '_two_arm.py'), init_globals={'CHECKER': CHECKER})
    require([row['m'] for row in arms['results']] == [14, 80, 284],
            'three exact bounded-letter first tests')
    tail = runpy.run_path(str(HERE / '_zero_tail.py'), init_globals={'CHECKER': CHECKER})['out']
    require(tail['ordinary_tail_replays'] == 30 and tail['closed_controls'] == 6,
            'ordinary tail and closed-control domains')
    require([row['rows'] for row in tail['prefix_controls']] == [5, 10, 40, 160],
            'four exact reference-prefix controls')
    zero_offset_returns()
    print('Certified both period bounds, the binary minimum, and exact barrier parameters.')
    print('Replayed pair valuations, overlap counts, arm words, tail controls and two ordinary return domains.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
