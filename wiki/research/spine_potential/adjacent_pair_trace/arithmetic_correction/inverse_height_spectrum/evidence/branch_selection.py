# evidence: entry
"""Exact finite inverse-branch and budget checks; no infinite gain supplier.

Run from the repository root with the repository environment:
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/branch_selection.py

All modes run every declared check, using exact integers and fractions and
only the standard library plus tools.Checker. The run normally takes seconds.
All inputs are the explicit sources, words, and congruence formulas below.
No cached output or private file is read. Optional disposable JSON is written
only to the ignored output directory. The all-length maximum certificates
use the proved source cutoff and complete finite forward orbits; the modular
samples do not replace L1552's proof for every modulus. Bounded inverse search
proves no absence beyond its declared depth.
"""

import json
from collections import deque
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise ValueError(message)


def step(x, multiplier=3, sign=1):
    return (multiplier * x + sign) // 2 if x % 2 else x // 2


def follow(source, word, multiplier=3, sign=1, noncontracting=False):
    x = source
    p = 0
    for t, bit in enumerate(word, 1):
        require(x % 2 == int(bit), 'literal word parity')
        p += int(bit)
        x = step(x, multiplier, sign)
        require(x > 0, 'positive ordinary value')
        if noncontracting:
            require(multiplier ** p >= 2 ** t, 'noncontracting prefix')
    return x


def prefix(source, length):
    x = source
    word = ''
    for _ in range(length):
        word += str(x % 2)
        x = step(x)
    return x, word


def source_maxima():
    endpoints = (5, 31, 511, 767, 769, 2247, 3371, 8989)
    best = {x: (Fraction(1), x, 0, 0) for x in endpoints}
    total_steps = 0
    for n in range(1, max(endpoints) + 1):
        x, p, t = n, 0, 0
        seen = set()
        while x not in seen:
            if x in best:
                clock = Fraction(3 ** p, 2 ** t)
                if clock > best[x][0]:
                    best[x] = (clock, n, t, p)
            seen.add(x)
            if x == 1:
                break
            p += x % 2
            x = step(x)
            t += 1
            total_steps += 1
            require(t <= 2000, 'finite source closure limit exhausted')
        require(x == 1, 'all sources must enter the displayed cycle')
    expected = {
        5: (Fraction(3, 2), 3, 1, 1),
        31: (Fraction(9, 8), 27, 3, 2),
        511: (Fraction(1), 511, 0, 0),
        767: (Fraction(3 ** 15, 2 ** 23), 447, 23, 15),
        769: (Fraction(81, 32), 303, 5, 4),
        2247: (Fraction(1), 2247, 0, 0),
        3371: (Fraction(3 ** 34, 2 ** 53), 1819, 53, 34),
        8989: (Fraction(1), 8989, 0, 0),
    }
    require(best == expected, 'all-length maximum witnesses')
    require(Fraction(3, 2) * best[511][0] < best[767][0],
            'shortest unit branch failure')
    require(max(Fraction(1), Fraction(3, 2) * best[2247][0],
                Fraction(3, 8) * best[8989][0]) < best[3371][0],
            'two shortest branches failure')
    word = '11111101110010111100100'
    require(follow(447, word, noncontracting=True) == 767,
            'first branch witness endpoint')
    x, second_word = prefix(1819, 53)
    require(x == 3371 and second_word.count('1') == 34,
            'second branch witness counts')
    require(second_word.endswith('10000'), 'third last-odd branch')
    require(follow(1819, second_word, noncontracting=True) == 3371,
            'second branch noncontracting prefixes')
    return {'source_ceiling': max(endpoints), 'steps': total_steps,
            'maxima': {str(x): [str(k), n, t, p]
                       for x, (k, n, t, p) in best.items()},
            'second_word': second_word}


def modular_fixtures():
    rows = []
    for modulus in (1, 2, 3, 9, 16, 72, 1000, 2 ** 8 * 3 ** 6 * 5):
        v, m0 = 0, modulus
        while m0 % 3 == 0:
            v += 1
            m0 //= 3
        degree = max(2, v)
        q = 3 ** degree
        r = next(r for r in range(1, 2 * 3 ** (degree - 1) + 1)
                 if (5 * 2 ** r + 1) % q == 0)
        p = 4 * r + degree + 8
        modulus_a = 2 ** r * m0
        a = ((1 + 5 * 2 ** r)
             * pow(pow(3, p, modulus_a), -1, modulus_a)) % modulus_a
        require(a > 0 and a % 2 == 1, 'positive odd coefficient')
        m = 2 ** p * a - 1
        y = (3 ** p * a - 1) // 2 ** r
        require(follow(m, '1' * p + '0' * r, noncontracting=True) == y,
                'complete modular word')
        require(y % modulus == 5 % modulus and y % 9 == 5,
                'binary and ternary residue guard')
        require(2 * 3 ** p > 3 * 2 ** (p + r), 'clock above odd branch cap')
        z = (2 * y - 1) // 3
        require(z > 0 and z % 3 == 0, 'odd predecessor is a multiple of three')
        rows.append({'modulus': modulus, 'K': degree, 'r': r, 'p': p,
                     'a': str(a), 'source': str(m), 'endpoint': str(y)})
    return rows


def one_run_sources():
    rows = []
    for p in range(8, 65, 4):
        m = 2 ** p - 1
        n = (3 ** p - 9) // 24
        y = (3 ** p - 1) // 16
        require(n % 2 == 1 and n % 3 == 0 and step(n) == y,
                'original odd source')
        require(0 < m < n, 'smaller original source')
        require(follow(m, '1' * p + '0000', noncontracting=True) == y,
                'one-run actual join')
        require(2 * 3 ** p > 3 * 2 ** (p + 4), 'strict first-edge gain')
        rows.append([p, m, n, y])
    return rows


def budget_search(y, threshold, depth):
    queue = deque([(y, 0, 0, '')])
    visited, pruned = 0, 0
    while queue:
        z, p, t, reverse = queue.popleft()
        visited += 1
        k = Fraction(3 ** p, 2 ** t)
        budget = k * (z + 1)
        if k > threshold:
            word = reverse[::-1]
            require(follow(z, word) == y, 'searched word is actual')
            require(z < Fraction(y, 1) / threshold, 'eventual source bound')
            return {'source': z, 'length': t, 'odd': p, 'word': word,
                    'visited': visited, 'pruned': pruned}
        if budget / 2 <= threshold:
            pruned += 1
            continue
        if t == depth:
            continue
        require((k / 2) * (2 * z + 1) == budget - k / 2, 'even budget payment')
        queue.append((2 * z, p, t + 1, reverse + '0'))
        if z % 3 == 2:
            zo = (2 * z - 1) // 3
            require(zo > 0 and zo % 2 == 1, 'odd inverse guard')
            require((3 * k / 2) * (zo + 1) == budget, 'odd budget conservation')
            queue.append((zo, p + 1, t + 1, reverse + '1'))
    return {'source': None, 'depth': depth, 'visited': visited, 'pruned': pruned}


def controls():
    require(follow(5, '110', sign=-1) == 5, 'minus cycle')
    require(Fraction(9, 8) > 1, 'minus incoming maximum fails')
    require(follow(85, '1' * 8 + '0000', multiplier=5) == 8138,
            'quinary ordinary long word')
    require((2 * 8138 - 1) // 5 == 3255 and 3255 % 5 == 0,
            'quinary odd branch cap')
    require(Fraction(5 ** 8, 2 ** 12) > Fraction(5, 2), 'quinary strict gain')
    require(follow(1, '11000', multiplier=5) == 1, 'quinary bounded control')
    require(step(5, multiplier=5) == 13, 'quinary base odd edge')
    # Shifted-variable budget in the quinary control, along both legal inverses.
    x = 13
    k = Fraction(7, 11)
    require((k / 2) * (3 * (2 * x) + 1) == k * (3 * x + 1) - k / 2,
            'quinary even budget payment')
    require((5 * k / 2) * (3 * 5 + 1) == k * (3 * x + 1),
            'quinary odd budget conservation')
    return {'minus_cycle': [5, 7, 10], 'quinary_source': 85, 'quinary_endpoint': 8138}


def main():
    evidence_parser('Exact inverse-branch witnesses.').parse_args()
    checker = Checker()
    result = {}
    jobs = [('finite source maxima and both greedy repairs', source_maxima),
            ('eight full modular constructions', modular_fixtures),
            ('fifteen smaller-source one-run joins', one_run_sources),
            ('literal signed and quinary controls', controls)]
    for name, function in jobs:
        try:
            result[name] = function()
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, str(error))
    try:
        positive = budget_search(767, Fraction(3, 2), 24)
        negative = budget_search(31, Fraction(9, 8), 28)
        require((positive['source'], positive['length'], positive['odd']) == (447, 23, 15),
                'adaptive positive fixture')
        require(negative['source'] is None, 'bounded negative fixture')
        require(positive['pruned'] == negative['pruned'] == 0, 'reported pruning scope')
        result['adaptive_budget'] = [positive, negative]
        checker.check('adaptive inverse budget with exact finite horizons', True)
    except Exception as error:
        checker.check('adaptive inverse budget with exact finite horizons', False, str(error))
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'branch_selection.json').write_text(json.dumps(result, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
