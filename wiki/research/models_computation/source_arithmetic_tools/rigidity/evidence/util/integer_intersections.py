"""Exact source prices for CRT cylinders, backward histories and Newton carries.

Exhaust binary cylinders at four fixed splits for each native ratio and 3/2.
The cylinders have moving realizers, but every checked path and endpoint uses
one frozen positive ordinary source. Newton samples are deterministic finite
9/8 paths, with the negative-difference witness retained explicitly below.
No asymptotic distribution estimate or survivor exclusion is tested.
"""

import itertools
import json
import math
import random
from fractions import Fraction
from pathlib import Path

from .checks import require


NATIVE = ((9, 8, 0), (243, 128, 106), (2187, 2048, 0))
CHARTS = {9: (1, 5, 2), 243: (115, 251, 36), 2187: (139, 2363, 128)}
NEGATIVE_SOURCE = 891711488
NEGATIVE_WORD = '0000100010010101'


def bank(word, p, q):
    value = 0
    for i, digit in enumerate(word):
        value = p * value + digit * q**i
    return value


def path(source, word, p, q):
    states = [source]
    for digit in word:
        numerator = p * states[-1] + (p - q) * digit
        require(numerator % q == 0, 'one source: integral forward endpoint')
        states.append(numerator // q)
    return states


def backward_lifetime(source, p, q):
    length = 0
    while source > 0:
        residue = source % p
        if residue == 0:
            digit = 0
        elif residue == p - 1:
            digit = 1
        else:
            break
        numerator = q * source - (p - q) * digit
        require(numerator % p == 0, 'unique backward branch is integral')
        predecessor = numerator // p
        if predecessor <= 0:
            break
        require(predecessor < source, 'positive backward branch contracts')
        source = predecessor
        length += 1
    return length


def cylinders():
    records = []
    total = 0
    for p, q, c0 in (*NATIVE, (3, 2, 0)):
        c = p - q
        for m, n in ((1, 1), (2, 3), (4, 4), (6, 6)):
            length = m + n
            past_modulus, future_modulus = p**m, q**n
            original_modulus = q**length
            for word in itertools.product(range(2), repeat=length):
                past = bank(word[:m], p, q)
                future = bank(word[m:], p, q)
                residue_p = c * past * pow(q, -m, past_modulus) % past_modulus
                residue_q = -c * future * pow(p, -n, future_modulus) % future_modulus
                midpoint = residue_p + past_modulus * (
                    (residue_q - residue_p)
                    * pow(past_modulus, -1, future_modulus)
                    % future_modulus
                )
                numerator = q**m * midpoint - c * past
                require(numerator % past_modulus == 0, 'CRT original is integral')
                original = numerator // past_modulus
                require(0 <= original < original_modulus, 'least original interval')
                combined = p**n * past + q**m * future
                require(combined == bank(word, p, q), 'entire concatenated carry')
                direct = (
                    -c * combined * pow(p, -length, original_modulus) % original_modulus
                )
                require(original == direct, 'CRT equals full forward cylinder')
                require(
                    (q**m * (midpoint + past_modulus * future_modulus) - c * past)
                    // past_modulus
                    == original + original_modulus,
                    'one midpoint period equals one original period',
                )
                u0 = (original - c0) * pow(c, -1, original_modulus) % original_modulus
                if u0 == 0:
                    u0 = original_modulus
                y0 = c * u0 + c0
                states = path(y0, word, p, q)
                require(
                    states[m] % (past_modulus * future_modulus) == midpoint,
                    'same native original gives the CRT midpoint',
                )
                require(
                    backward_lifetime(states[m], p, q)
                    == m + backward_lifetime(y0, p, q),
                    'backward lifetime retains the entire original history',
                )
                require(
                    past_modulus * y0 <= q**m * states[m] < past_modulus * (y0 + 1),
                    'complete endpoint bounds',
                )
                require(all(y % c == c0 % c for y in states), 'native class persists')
                if p in CHARTS:
                    a, b, denominator = CHARTS[p]
                    physical_numerator = denominator * y0 - b
                    require(physical_numerator % a == 0, 'physical chart integral')
                    require(physical_numerator // a > 0, 'physical original positive')
                reflected = path(-1 - y0, [1 - e for e in word], p, q)
                require(reflected == [-1 - y for y in states], 'signed complement path')
                total += 1
            records.append({'p': p, 'q': q, 'split': [m, n], 'words': 2**length})
    require(total == 17552, 'complete CRT and backward finite domain')
    return records


def newton_path(y0, word):
    states = path(y0, word, 9, 8)
    differences = states[:]
    carry = y0
    result = []
    for order in range(len(word)):
        digit_difference = sum(
            (-1) ** (order - i) * math.comb(order, i) * word[i]
            for i in range(order + 1)
        )
        require(carry == differences[0], 'Newton carry is the actual state difference')
        require((carry + digit_difference) % 8 == 0, 'Newton carry integrality')
        carry = (carry + digit_difference) // 8
        differences = [
            right - left for left, right in zip(differences, differences[1:])
        ]
        require(carry == differences[0], 'Newton recurrence at the same original')
        exponent = order + 1
        bound = Fraction(y0, 8**exponent) + Fraction(
            2**exponent * 8**exponent - 1, 15 * 8**exponent
        )
        require(abs(carry) <= bound, 'full binomial coefficient bound')
        result.append(carry)
    return states, result


def newton():
    length, modulus = 16, 8**16
    inverse = pow(9, -length, modulus)
    realizers = []
    for mask in range(2**length):
        word = [mask >> i & 1 for i in range(length)]
        source = -bank(word, 9, 8) * inverse % modulus
        realizers.append((source or modulus, mask))
    realizers.sort()
    samples = realizers[:128] + random.Random(11292).sample(realizers, 128)
    for source, mask in samples:
        newton_path(source, [mask >> i & 1 for i in range(length)])
    require(len(samples) * length == 4096, 'deterministic Newton identity coverage')
    word = list(map(int, NEGATIVE_WORD))
    states, differences = newton_path(NEGATIVE_SOURCE, word)
    require(all(y > 0 for y in states), 'positive counterexample states')
    require(differences[9] == -15, 'tenth difference disproves Newton positivity')
    require(2 * NEGATIVE_SOURCE - 5 == 1783422971, 'unchanged physical original')
    return {
        'sample_identities': 4096,
        'witness': {
            'source': NEGATIVE_SOURCE,
            'physical_original': 1783422971,
            'word': NEGATIVE_WORD,
            'states': states,
            'order': 10,
            'difference': differences[9],
        },
    }


def main():
    result = {'cylinders': cylinders(), 'newton': newton()}
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    (output / 'integer_intersections.json').write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print(
        'Integer intersections: 17552 full CRT/backward cylinders, '
        '4096 sampled Newton identities and the explicit positivity counterexample'
    )


if __name__ == '__main__':
    main()
