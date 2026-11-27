"""Finite numeral simulation with cyclic controls; no divergence inference."""

import json


def encode(n):
    return bin(n)[3:].translate(str.maketrans('01', 'ft'))


def decode(word, multiplier):
    n = 1
    for digit in word:
        if digit in 'ft':
            n = 2 * n + (digit == 't')
        else:
            n = multiplier * n + int(digit)
    return n


def step(n, multiplier, offset):
    return n // 2 if n % 2 == 0 else (multiplier * n + offset) // 2


def literal(n, multiplier, offset):
    if not n >= 2:
        raise ValueError('Exact obligation failed: n >= 2')
    word = encode(n)
    if word[-1] == 'f':
        return word[:-1]
    carry = (multiplier + offset) // 2
    out = []
    for digit in reversed(word[:-1]):
        carry, bit = divmod(multiplier * int(digit == 't') + carry, 2)
        out.append('t' if bit else 'f')
    return encode(multiplier + carry) + ''.join(reversed(out))


def checks():
    checked = 0
    for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
        for n in range(2, 2001):
            target = step(n, multiplier, offset)
            word = literal(n, multiplier, offset)
            if not word == encode(target):
                raise ValueError('Exact obligation failed: word == encode(target)')
            if not decode(word, multiplier) == target:
                raise ValueError(
                    'Exact obligation failed: decode(word, multiplier) == target'
                )
            checked += 1
        for bit in (0, 1):
            for digit in range(multiplier):
                next_digit, next_bit = divmod(multiplier * bit + digit, 2)
                for prefix in range(1, 20):
                    if (
                        not multiplier * (2 * prefix + bit) + digit
                        == 2 * (multiplier * prefix + next_digit) + next_bit
                    ):
                        raise ValueError(
                            'Exact obligation failed: multiplier * (2 * prefix + bit) + digit == 2 * (multiplier * prefix + next_digit) + next_bit'
                        )
    minus_cycle = [5, 7, 10, 5]
    five_cycle = [1, 3, 8, 4, 2, 1]
    for source, target in zip(minus_cycle, minus_cycle[1:]):
        if not step(source, 3, -1) == target:
            raise ValueError('Exact obligation failed: step(source, 3, -1) == target')
        if not literal(source, 3, -1) == encode(target):
            raise ValueError(
                'Exact obligation failed: literal(source, 3, -1) == encode(target)'
            )
    for source, target in zip(five_cycle, five_cycle[1:]):
        if not step(source, 5, 1) == target:
            raise ValueError('Exact obligation failed: step(source, 5, 1) == target')
        if source != 1:
            if not literal(source, 5, 1) == encode(target):
                raise ValueError(
                    'Exact obligation failed: literal(source, 5, 1) == encode(target)'
                )
    if not literal(3, 5, -1) != encode(step(3, 5, 1)):
        raise ValueError(
            'Exact obligation failed: literal(3, 5, -1) != encode(step(3, 5, 1))'
        )
    if not decode('f0ftt', 3) == decode('0fftt', 3) == 51:
        raise ValueError(
            "Exact obligation failed: decode('f0ftt', 3) == decode('0fftt', 3) == 51"
        )
    return {
        'literal_steps_checked': checked,
        'minus_three_cycle': minus_cycle,
        'plus_five_cycle': five_cycle,
        'wrong_odd_digit_detected': True,
        'quartic_failure_numeral': 51,
        'divergence_claim': False,
    }
