"""Exact first test of stable carry profiles; author exploration only."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json

from locations import ASSETS, OUTPUT as HERE


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def source(word, multiplier=3, forcing=1):
    k, a = len(word), sum(word)
    d = 2**a - multiplier**k
    rho, power = 0, 1
    for exponent in word:
        rho = multiplier * rho + power
        power <<= exponent
    states = [Fraction(forcing * rho, d)]
    for exponent in word:
        states.append((multiplier * states[-1] + forcing) / 2**exponent)
    require(states[0] == states[-1], 'source seam')
    return d, states[:-1]


def rotate_min(word):
    d, xs = source(word)
    require(d > 0, 'positive determinant')
    pos = min(range(len(xs)), key=xs.__getitem__)
    return word[pos:] + word[:pos], xs[pos:] + xs[:pos], d


def profile(word, start):
    us = [start]
    charges = []
    for e in word:
        v = (3 * us[-1] + 2**e - 1) // 2**e
        charges.append(2**e * v - 3 * us[-1])
        us.append(v)
    if us[-1] != start:
        return None
    hs = []
    for c in charges:
        if (c + 1) & c:
            return {'start': start, 'charges': charges, 'bad_digit': True}
        hs.append((c + 1).bit_length() - 1)
    fs = [e + hs[(i + 1) % len(word)] - hs[i] for i, e in enumerate(word)]
    return {'start': start, 'u': us[:-1], 'charges': charges, 'height': hs,
            'target_word': fs, 'bad_digit': False, 'legal': min(fs) >= 1}


def test(name, word, limit=150000):
    word, xs, d = rotate_min(list(word))
    # Every stable zero-class script is <= M^{-1}(2^e-1)=1+2x.
    ceiling = (1 + 2 * xs[0]).numerator // (1 + 2 * xs[0]).denominator
    record = {'name': name, 'word': word, 'K': len(word), 'A': sum(word),
              'minimum': str(xs[0]), 'D': d, 'input_max': ceiling}
    if ceiling > limit:
        record['skipped'] = 'exact input domain exceeds exploratory cap'
        return record
    fixed = []
    successes = []
    for u in range(1, ceiling + 1):
        p = profile(word, u)
        if p is None:
            continue
        fixed.append(p)
        if not p['bad_digit'] and p['legal'] and p['height'][0] > 0 and u < (2**p['height'][0]-1)*xs[0]:
            ys = [(x + v) / 2**h for x, v, h in zip(xs, p['u'], p['height'])]
            require(ys[0] < xs[0], 'strict anchored minimum')
            for i, e in enumerate(p['target_word']):
                require(2**e * ys[(i+1) % len(ys)] == 3*ys[i] + 1,
                        'literal rational target')
            p['target_minimum'] = str(min(ys))
            successes.append(p)
    record.update(fixed_count=len(fixed), mersenne_count=sum(not x['bad_digit'] for x in fixed),
                  legal_count=sum(not x['bad_digit'] and x['legal'] for x in fixed),
                  success_count=len(successes), fixed=fixed)
    return record


def main():
    assets = json.loads((ASSETS / 'words.json').read_text())
    words = {'small122': [1,2,2], 'small11222': [1,1,2,2,2],
             'one7_two10': [1]*7+[2]*10,
             'bad40': [int(x) for x in '2222112211222122211122221112212221122121'],
             **assets}
    rows = []
    for name, word in words.items():
        row = test(name, word)
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('word','fixed','D')}), flush=True)
    (HERE/'stable_carries.json').write_text(json.dumps(rows, indent=2)+'\n')


if __name__ == '__main__':
    main()
