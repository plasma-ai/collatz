"""Finite primitive cross-root witnesses; exact integers/rationals, under a minute.

Checks all four retained pairs at T=255,1023, including full contact, complete
coefficient gcds, primitive cross Newton separation and original-bank values.
The two sign/multiplier controls are replayed. No LLL or optimality assumption
enters verification, and finite certificates imply no cofinal size theorem.
"""

import json
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
from tools import evidence_parser
from util.common import (CHECKER, cross_polynomial, original_form, polyval, prefix,
                         primitive_pair, require, shortcut_prefix, source, stage, valuation)

ASSETS = Path(__file__).resolve().parent / 'assets' / 'pairs.json'
EXPECTED = {
    (4, 2): ([51, 52], 88, 3, [10934, 10934], [2447, 2442]),
    (4, 15): ([16, 17], 22, 2, [10934, 10934], [1947, 1945]),
    (5, 2): ([270, 269], 521, 2, [46738, 46740], [10071, 10069]),
    (5, 31): ([36, 36], 57, 2, [46740, 46740], [9023, 9022]),
}


def check_case(case):
    k, extra = case['k'], case['extra']
    signs = stage(k)
    length, depth = len(signs), k + 8
    n = (length + 1) // 2 + extra
    expected_bits, cross_bits, content_bits, value_orders, margin_floors = EXPECTED[k, extra]
    pairs = case['pairs']
    require(len(pairs) == 2, 'exactly two witness pairs')
    for number, pair in enumerate(pairs):
        q, r = pair['q'], pair['r']
        require(len(q) == n + 1 and len(r) == n, 'specified Padé band degrees')
        require(all(type(x) is int for x in q + r), 'integer coefficient domain')
        require(gcd(*q, *r) == 1, 'complete polynomial coefficient gcd')
        require(sum(abs(x) for x in q + r).bit_length() == expected_bits[number],
                'retained polynomial norm')
        for i in range(length):
            coefficient = sum(q[j] * signs[i - j] for j in range(min(i, n) + 1))
            require(coefficient == (r[i] if i < n else 0), 'exact polynomial contact')
    cross = cross_polynomial(pairs[0]['q'], pairs[0]['r'], pairs[1]['q'], pairs[1]['r'])
    require(all(c == 0 for c in cross[:length]), 'cross has the full contact factor')
    residual = cross[length:]
    require(any(residual), 'cross is a nonzero polynomial')
    content = gcd(*residual)
    primitive = [c // content for c in residual]
    require(gcd(*primitive) == 1, 'full primitive cross content removed')
    require(content.bit_length() == content_bits, 'retained cross content size')
    require(sum(abs(c) for c in primitive).bit_length() == cross_bits,
            'retained primitive cross norm')
    require(primitive[0] != 0 and valuation(primitive[0]) == 3,
            'primitive cross constant has exact two-valuation three')
    for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
        u, v = multiplier**(depth + 1), 2**(depth + 4)
        w = Fraction(2 * v * v, u * u)
        terms = [(valuation(c) + i * valuation(w), i)
                 for i, c in enumerate(primitive) if c]
        minimum = min(value for value, _ in terms)
        require([i for value, i in terms if value == minimum] == [0] and minimum == 3,
                'unique Newton minimum at the actual rational clock')
        require(valuation(polyval(primitive, w)) == 3, 'exact cross evaluation confirms Newton')
        blocks = source(k) + [(depth + 1, 2), (depth + 1, 3)]
        m, s, intercept = prefix(blocks, multiplier, offset)
        require((m, s, intercept) == shortcut_prefix(blocks, multiplier, offset),
                'block and step-by-step original prefixes agree')
        bank = Fraction(-intercept, multiplier**m)
        _, initial_clock, _ = prefix(source(k - 1), multiplier, offset)
        guaranteed = initial_clock + length * (2 * depth + 9) + depth + 4
        forms = []
        for number, pair in enumerate(pairs):
            slope, constant = original_form(pair['q'], pair['r'], k, multiplier, offset)
            require(valuation(slope * bank + constant) >= guaranteed,
                    'raw original-bank precision')
            slope, constant, _ = primitive_pair(slope, constant)
            val = valuation(slope * bank + constant)
            require(gcd(slope, constant) == 1, 'full specialized coefficient gcd')
            require(slope != 0 and val < s + depth + 1 + valuation(slope),
                    'unretained tail cannot change the measured value')
            forms.append((slope, constant))
            if multiplier == 3:
                require(val == value_orders[number], 'retained original-bank valuation')
                height = abs(slope) + abs(constant)
                floor = margin_floors[number]
                require(2**(val - floor - 1) < height < 2**(val - floor),
                        'strict integer enclosure of the paid margin')
        require(forms[0][0] * forms[1][1] != forms[0][1] * forms[1][0],
                'specialized original-bank forms are independent')
    print(f'checked T={length}, extra={extra}: primitive cross valuation 3')


def main():
    parser = evidence_parser('Exact finite primitive cross-root certificates', quick=False)
    parser.add_argument('--input', type=Path, default=ASSETS,
                        help='check proposed witnesses before retaining them')
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    cases = data['cases']
    require(len(cases) == 4 and {(c['k'], c['extra']) for c in cases} == set(EXPECTED),
            'complete declared finite input domain')
    for case in cases:
        check_case(case)
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
