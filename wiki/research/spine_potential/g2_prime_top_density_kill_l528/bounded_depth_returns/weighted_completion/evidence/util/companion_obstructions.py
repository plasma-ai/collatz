"""Exact finite-edit, repetition, narrow-radius and primitive-cost countertests."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd

from util.binary_carry_controls import literal
from util.common import need
from util.companion_rules import weight
from util.companion_transport import states

P, Q, D = 243, 128, 115


def run(minima):
    edits = 0
    for length in range(1, 10):
        for delta in product((-1, 0, 1), repeat=length):
            if delta[-1] == 0:
                continue
            numerator = D * weight(delta, P, Q)
            need(gcd(numerator, P**length) == 1, 'last changed digit is a 3-unit')
            edits += 1

    morphisms = []
    rho = Fraction(Q, P)
    for length in range(1, 5):
        words = list(product((0, 1), repeat=length))
        passed = 0
        count = 0
        for left in words:
            for right in words:
                if left == right:
                    continue
                change = weight(right, P, Q) - weight(left, P, Q)
                need(change != 0, 'distinct same-length blocks have distinct values')
                count += 1
                passed += change * rho**length == change * rho
        morphisms.append((length, count, passed))

    repeated_pairs = 0
    for row in minima:
        length, source = 2 * row['n'], row['source']
        path = states(source, length)
        word = [y % Q for y in path[:-1]]
        need(
            path[-1] % Q not in (0, 1), 'retained source has exactly its stated horizon'
        )
        for i in range(length):
            for j in range(i + 1, length):
                match = 0
                while j + match < length and word[i + match] == word[j + match]:
                    match += 1
                if not match:
                    continue
                gap = path[j] - path[i]
                need(gap > 0 and gap % Q**match == 0, 'nonzero original repetition')
                need(
                    (path[j + match] - path[i + match]) * Q**match == P**match * gap,
                    'identical original words cancel their complete affine constants',
                )
                need(
                    gap * Q**j < source * P**j,
                    'repetition retains original source price',
                )
                need(
                    Q ** (match + j) < source * P**j,
                    'no source-paid contradiction in this finite fixture',
                )
                repeated_pairs += 1

    # A deterministic order-six de Bruijn word, lifted in the original class.
    digits, cycle = [0] * 12, []

    def db(t, period):
        if t > 6:
            if 6 % period == 0:
                cycle.extend(digits[1 : period + 1])
        else:
            digits[t] = digits[t - period]
            db(t + 1, period)
            for digit in range(digits[t - period] + 1, 2):
                digits[t] = digit
                db(t + 1, t)

    db(1, 1)
    word = ''.join(map(str, cycle + cycle[:5]))
    modulus = Q ** len(word)
    low = D * weight(word, P, Q) * pow(P, -len(word), modulus) % modulus
    source = low + modulus * ((107 - low) * pow(modulus, -1, D) % D)
    need(
        len(word) == 69 and len({word[i : i + 6] for i in range(64)}) == 64,
        '64 distinct windows in the retained finite repetition countertest',
    )
    literal(source, word)

    truncations = []
    for length in (2, 4, 8, 16, 32, 64):
        modulus = Q**length
        low = D * pow(P, -1, modulus) % modulus
        y = low + modulus * ((107 - low) * pow(modulus, -1, D) % D)
        replay = literal(y, '1' + '0' * (length - 1))
        z = replay['x_source'] + 1
        value = 3105 * z + 4184
        need(value == 4 * (P * y - D) > 0, 'complete nonzero z pullback')
        need(
            gcd(3105, 4184) == 1 and value % 2 ** (7 * length + 2) == 0,
            'full primitive pair and same-index precision',
        )
        need(
            2 ** (7 * length + 2) <= z * (3105 + 4184),
            'the changing source pays the surplus',
        )
        truncations.append(length)

    literal(155983232, '011')
    need(
        Fraction(42665, 14348907) > Fraction(1, P + Q),
        'literal lower bound defeats the strong radius',
    )
    for length in range(1, 13):
        words = [''.join(w) for w in product('01', repeat=length)]
        need(
            sum('011' not in w and '100' not in w for w in words) == 2 * length,
            'finite forbidden-triple classification',
        )

    return dict(
        edits=edits,
        morphisms=morphisms,
        repeated_pairs=repeated_pairs,
        debruijn_source=source,
        truncations=truncations,
    )
