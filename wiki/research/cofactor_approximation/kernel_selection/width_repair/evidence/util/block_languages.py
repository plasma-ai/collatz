"""Exact finite checks for the additional block-language duty.

Each residue representative is a finite guard fixture, never an infinite
ordinary source. No Z-number bridge is used.
"""
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output/block_languages.json'

def affine(word, multiplier=3, offset=1):
    p, c = (1, 0)
    for j, bit in enumerate(word):
        if bit == '1':
            p, c = (multiplier * p, multiplier * c + offset * 2 ** j)
    return (p, c, 2 ** len(word))

def test_pair(words, scale, shift):
    p, c, q = affine(words[0])
    p1, c1, q1 = affine(words[1])
    if not (p, q) == (p1, q1):
        raise AssertionError('exact obligation failed')
    if not (c1 - c == scale and (p - q) * shift + c == 0):
        raise AssertionError('exact obligation failed')
    tested = 0
    retained = []
    for length in range(1, 9):
        modulus = q ** length
        for eps in itertools.product((0, 1), repeat=length):
            v0 = -sum((e * q ** j * pow(p, -j - 1, modulus) for j, e in enumerate(eps))) % modulus
            while scale * v0 + shift <= 0:
                v0 += modulus
            v = v0
            x = scale * v0 + shift
            for e in eps:
                if not (p * v + e) % q == 0:
                    raise AssertionError('exact obligation failed')
                vn = (p * v + e) // q
                if not (p - q) * v + e == q * (vn - v):
                    raise AssertionError('exact obligation failed')
                for bit in words[e]:
                    if not x % 2 == int(bit):
                        raise AssertionError('exact obligation failed')
                    x = (3 * x + 1) // 2 if x % 2 else x // 2
                if not (x == scale * vn + shift and x > 0):
                    raise AssertionError('exact obligation failed')
                v = vn
            tested += 1
            if length == 8 and eps in ((0,) * 8, (1,) * 8, (0, 1) * 4):
                retained.append({'eps': list(eps), 'v0': v0, 'x0': scale * v0 + shift, 'last_v': v})
    return {'words': words, 'p': p, 'q': q, 'constants': [c, c1], 'x_scale': scale, 'x_shift': shift, 'b_scale': p - q, 'literal_fixtures': tested, 'retained_examples': retained, 'alpha_limit': math.log(q) / math.log(p / q), 'height_allowances': {str(a): str(Fraction(q ** (a + 1), p ** a)) for a in (2, 3, 5, 7)}, 'native_controls': {f'{a}x{offset:+d}': [affine(w, a, offset) for w in words] for a, offset in ((3, -1), (5, 1))}}

def main():
    rows = [test_pair(('110', '101'), 2, -5), test_pair(('11110111000', '11110110100'), 128, -17)]
    for row, fixtures in zip(rows, (((5, '110'), (7, '101')), ((17, '11110111000'),))):
        row['native_3x_minus_1_cycles'] = []
        for start, word in fixtures:
            x = start
            cycle = []
            for bit in word:
                cycle.append(x)
                if not x % 2 == int(bit):
                    raise AssertionError('exact obligation failed')
                x = (3 * x - 1) // 2 if x % 2 else x // 2
                if not x > 0:
                    raise AssertionError('exact obligation failed')
            if not x == start:
                raise AssertionError('exact obligation failed')
            row['native_3x_minus_1_cycles'].append({'word': word, 'cycle': cycle})
    OUT.write_text(json.dumps(rows, indent=2) + '\n')
    for row in rows:
        print(json.dumps({k: v for k, v in row.items() if k != 'retained_examples'}))
if __name__ == '__main__':
    main()
