"""Run-window and exact streamed-carry checks, with explicit finite scope."""

from collections import defaultdict
from fractions import Fraction

from .cylinders import (
    direct_future,
    direct_past,
    forward_state,
    require,
    targets,
    valuation,
)


def run_points(seed):
    z, length, odds = seed, 0, 0
    points = [(z, length, odds)]
    for _ in range(10000):
        depth = valuation(z)
        if depth not in (2, 3):
            return points
        z = (3**depth * z + 2**depth) // 2 ** (depth + 1)
        length, odds = length + depth + 1, odds + depth
        if valuation(z) not in (2, 3):
            return points
        points.append((z, length, odds))
    raise RuntimeError('finite seed replay exhausted its explicit cap')


def chains(rows):
    require(
        len(rows) == 72 and len({r['y'] for r in rows}) == 59, 'retained seed coverage'
    )
    counts = dict(points=0, past=0, future=0, both=0, half=0, quarter=0)
    for row in rows:
        seed = row['y']
        points = run_points(seed)
        total = points[-1][1]
        require(
            total == row['run_bits'] and total >= row['R_target'],
            'literal full run and input target',
        )
        for z, length, odds in points:
            band = z.bit_length() - 1
            if band < 3:
                continue
            future, past = targets(band)
            past_ok = 2**length >= 2 * (seed + 4)
            future_ok = 2**total >= 2 * (seed + 4) * 3**odds
            counts['points'] += 1
            counts['past'] += past_ok
            counts['future'] += future_ok
            counts['both'] += past_ok and future_ok
            if past_ok:
                require(odds >= past and direct_past(z, past), 'past implication')
            if future_ok:
                require(
                    total - length >= future and direct_future(z, future),
                    'future implication including terminal guard',
                )
            if past_ok and future_ok:
                require(2**total > 4 * z * (seed + 4), 'band upper bound')
            require(
                not any(
                    direct_future(z, future) and direct_past(z, past + k)
                    for k in (0, 1, 2)
                ),
                'tested full and extended hits',
            )
            for divisor, label in ((2, 'half'), (4, 'quarter')):
                counts[label] += direct_future(
                    z, (future + divisor - 1) // divisor
                ) and direct_past(z, (past + divisor - 1) // divisor)
    require(
        counts == dict(points=987, past=218, future=200, both=0, half=203, quarter=569),
        'exact occurrence coverage',
    )
    return counts


def seed_state(word):
    length, odds, deposit = forward_state(word)
    modulus = 2**length
    residue = -deposit * pow(3**odds, -1, modulus) % modulus
    carry = (3**odds * residue + deposit) // modulus
    require(3**odds * residue + deposit == modulus * carry, 'carry equation')
    return length, odds, residue, carry


def carries(maximum):
    states = defaultdict(lambda: [0, set()])
    stack = [()]
    while stack:
        word = stack.pop()
        length, odds, residue, carry = seed_state(word)
        response = Fraction(-carry - 4, 3**odds)
        states[length][0] += 1
        states[length][1].add(response)
        for count in (1, 2, 4):
            _, _, extension, _ = seed_state(word + (2,) * count)
            tail = (extension - residue) >> length
            modulus = 2 ** (3 * count)
            expected = (
                response.numerator * pow(response.denominator, -1, modulus) % modulus
            )
            require(tail == expected, 'common all-two tail response')
        for depth in (2, 3):
            if length + depth + 1 <= maximum:
                new_word = word + (depth,)
                _, new_odds, new_residue, new_carry = seed_state(new_word)
                digit = (new_residue - residue) // 2**length
                require(
                    digit
                    == (2**depth - carry)
                    * pow(3**odds, -1, 2 ** (depth + 1))
                    % 2 ** (depth + 1),
                    'exact streamed digit',
                )
                correction = Fraction(1, 12 * 3**odds) if depth == 3 else 0
                require(
                    Fraction(-new_carry - 4, 3**new_odds)
                    == (response - digit) / 2 ** (depth + 1) + correction,
                    'unbounded residual response recurrence',
                )
                stack.append(new_word)
    for length, (count, responses) in states.items():
        require(count == len(responses), 'distinct responses at each exact cost')
    for length, expected in ((12, 2), (24, 37), (36, 377), (48, 4175)):
        if length <= maximum:
            require(states[length][0] == expected, 'complete word count')
    for count in range(1, 13):
        _, odds, _, carry = seed_state((3,) * count)
        response = Fraction(-carry - 4, 3**odds)
        require(response.denominator == 3 ** (3 * count - 2), 'pure-three denominator')
    require((9 * 4 - 4) // 8 == 4, 'positive signed fixed anchor')
    require((25 * 28 + 4) // 8 == 88 and 88 % 3 == 1, 'quinary band skip and lattice')
    return {length: count for length, (count, _) in sorted(states.items())}
