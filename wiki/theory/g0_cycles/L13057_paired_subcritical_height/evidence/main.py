"""Verify the subcritical paired-cycle height bound's finite obligations.

Run with uv run --no-sync python -O followed by this file's path.
Both modes check the exact 18641-point rotation certificate and every
possible integer cycle minimum up to 548000000. Runtime is seconds;
arithmetic is exact integers and Fraction, with no optional packages.
Native odd-row and block implementations each reject every candidate.
Eight native cycles and one rational cycle supply controls. The uniform
mathematical reduction is in ../_proof.md; wider cycles remain open.
"""

import json
import sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser

TRANS = {0: {1: 1, 2: 3}, 1: {1: 2, 2: 3}, 2: {2: 3}, 3: {2: 0}}
RATIO = Q(5333, 2000)
GAMMA = Q(40001309, 40000000)
LIMIT = 548000000


def rotation_certificate():
    p, q = 26452, 18641
    step = pow(-p, -1, q)
    previous = previous_lift = 0
    seen = {0}
    counts = Counter()
    for j in range(1, q):
        index = step * j % q
        lift = (p * index + q - 1) // q
        counts[index - previous, lift - previous_lift] += 1
        seen.add(index)
        previous, previous_lift = index, lift
    counts[-previous, 1 - previous_lift] += 1
    expected = Counter({(14078, 19977): 4563, (-4563, -6475): 14078})
    if seen != set(range(q)) or counts != expected:
        raise ValueError('rotation permutation or complete gap list failed')
    if sum(dn * count for (dn, _), count in counts.items()) != 0:
        raise ValueError('rotation exponent does not telescope')
    if sum(dl * count for (_, dl), count in counts.items()) != 1:
        raise ValueError('circular lift does not telescope')
    for dn, dl in counts:
        gap = Q(9, 16) ** dn * Q(3, 2) ** dl
        if not 1 < gap < GAMMA:
            raise ValueError('exact rotation gap inequality failed')
    n = q - 1
    if not 9 * RATIO * GAMMA < 24:
        raise ValueError('height denominator is not positive')
    height = (21 * n + 23 * GAMMA - 24) / (24 - 9 * RATIO * GAMMA)
    if height >= LIMIT:
        raise ValueError('claimed height ceiling is too small')
    return {'p': p, 'q': q, 'step': step, 'gamma': str(GAMMA),
            'height_bound': str(height), 'height_floor': height.numerator // height.denominator,
            'gap_types': [{'dn': dn, 'dl': dl, 'count': count}
                          for (dn, dl), count in counts.items()]}


def native_exit(start, guard=512):
    value, phase = start, 0
    word = ''
    for step in range(guard):
        numerator = 3 * value + 1
        exponent = (numerator & -numerator).bit_length() - 1
        if exponent not in TRANS[phase]:
            return 'grammar', step, word
        phase = TRANS[phase][exponent]
        value = numerator >> exponent
        word += str(exponent)
        if value < start:
            return 'below', step + 1, word
        if value == start:
            raise ValueError(('ordinary nonbase return', start, word))
    raise ValueError(('unfinished native path', start, guard))


def block_exit(start, guard=128):
    z0 = (start - 1) // 18
    z = z0
    for step in range(guard):
        if z % 16 == 0:
            z = 9 * z // 16
        elif z % 32 == 13:
            z = (27 * z + 1) // 32
        elif z % 64 == 11:
            z = (81 * z + 5) // 64
        else:
            return 'grammar'
        if z < z0:
            return 'below'
        if z == z0:
            raise ValueError(('nonbase block return', start, step + 1))
    raise ValueError(('unfinished block path', start, guard))


def minimum_check():
    native_counts, block_counts = Counter(), Counter()
    longest = (0, 0, '')
    count = 0
    for start in range(199, LIMIT + 1, 1152):
        reason, steps, word = native_exit(start)
        native_counts[reason] += 1
        block_counts[block_exit(start)] += 1
        count += 1
        if steps > longest[0]:
            longest = steps, start, word
    expected = (LIMIT - 199) // 1152 + 1
    if count != expected or sum(block_counts.values()) != expected:
        raise ValueError('integer minimum coverage failed')
    return {'limit': LIMIT, 'tested_minima': count, 'native_reasons': dict(native_counts),
            'block_reasons': dict(block_counts),
            'longest_native': {'rows': longest[0], 'start': longest[1], 'word': longest[2]}}


def native_controls():
    output = []
    for multiplier, forcing, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13),
                                       (5, 1, 17), (3, 1, 1), (3, 1, -1),
                                       (3, 1, -5), (3, 1, -17)]:
        states, word = [], []
        value, mass, numerator = start, 0, 0
        while value not in states:
            if len(states) >= 100:
                raise ValueError('unfinished native control')
            states.append(value)
            raw = multiplier * value + forcing
            if not raw:
                raise ValueError('zero control numerator')
            exponent = (abs(raw) & -abs(raw)).bit_length() - 1
            word.append(exponent)
            value = raw // (1 << exponent)
            numerator = multiplier * numerator + forcing * (1 << mass)
            mass += exponent
        if value != start or (1 << mass) * start != multiplier ** len(word) * start + numerator:
            raise ValueError('native control closure failed')
        modulus = 1 << (mass + 1)
        residue = (((1 << mass) - numerator)
                   * pow(multiplier ** len(word), -1, modulus)) % modulus
        if residue != start % modulus:
            raise ValueError('native control cylinder failed')
        cyclic = False
        for initial_phase in range(4):
            phase = initial_phase
            live = True
            for _ in range(4):
                for exponent in word:
                    if exponent not in TRANS[phase]:
                        live = False
                        break
                    phase = TRANS[phase][exponent]
                if not live:
                    break
                cyclic |= phase == initial_phase
        expected = (multiplier, forcing, start) == (3, 1, 1)
        if cyclic != expected:
            raise ValueError('native control grammar failed')
        output.append({'multiplier': multiplier, 'forcing': forcing, 'start': start,
                       'states': states, 'word': word, 'cyclic_paired': cyclic})
    return output


def rational_control():
    blocks = '212121121211'
    k = a = tau = 0
    for letter in blocks:
        label = int(letter)
        kk, aa, c = [(2, 4, 0), (3, 5, 1), (4, 6, 5)][label]
        tau = 3 ** kk * tau + (1 << a) * c
        k, a = k + kk, a + aa
    z = Q(tau, (1 << a) - 3 ** k)
    root = 18 * z + 1
    values = [root]
    for letter in blocks:
        for exponent in (1,) * int(letter) + (2, 2):
            raw = 3 * values[-1] + 1
            if raw.denominator % 2 != 1:
                raise ValueError('rational control lost its odd denominator')
            valuation = (raw.numerator & -raw.numerator).bit_length() - 1
            if valuation != exponent:
                raise ValueError('rational control is not literal')
            values.append(raw / (1 << exponent))
    minimum, maximum = min(values), max(values)
    if values[-1] != root or minimum != root or not 199 < minimum < LIMIT:
        raise ValueError('rational control closure or minimum failed')
    if root.denominator == 1 or maximum / minimum >= RATIO:
        raise ValueError('rational control did not test the integer distinction')
    if root != Q(321790111816279896203, 420491770248316829):
        raise ValueError('rational witness differs from the displayed value')
    return {'blocks': blocks, 'minimum': str(minimum), 'maximum': str(maximum),
            'ratio': str(maximum / minimum)}


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        rotation = rotation_certificate()
        minima = minimum_check()
        controls = native_controls()
        rational = rational_control()
    except (ValueError, ArithmeticError) as error:
        checker.check('exact finite obligations', False, str(error))
        return checker.finish()
    checker.check('all rotation gaps satisfy the exact certificate', rotation['q'] == 18641)
    checker.check('the uniform height bound is below the checked ceiling',
                  rotation['height_floor'] < LIMIT)
    checker.check('both native implementations reject every possible minimum',
                  minima['tested_minima'] == (LIMIT - 199) // 1152 + 1)
    checker.check('the eight controls use their native recurrences', len(controls) == 8)
    checker.check('the positive base remains cyclic paired',
                  [row['start'] for row in controls if row['cyclic_paired']] == [1])
    checker.check('a rational paired cycle survives inside the excluded band',
                  Q(rational['ratio']) < RATIO and Q(rational['minimum']).denominator != 1)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'checks.json').write_text(json.dumps(
        {'rotation': rotation, 'minima': minima, 'native_controls': controls,
         'rational_control': rational}, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
