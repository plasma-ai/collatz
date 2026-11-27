"""Periodic rational controls for a full-language native-clock supplier.

These are NOT positive integer binary sources.  Their purpose is to identify
the ordinary-source input a universal symbolic potential would have to use.
"""

from fractions import Fraction as F

from .obligations import require


def S(z):
    require(z.denominator % 2, 'z.denominator % 2')
    result = 3 * z / 2 if z.numerator % 2 == 0 else (z + 1) / 2
    require(result.denominator % 2, 'result.denominator % 2')
    return result


def scan(bits):
    p, q, deposit = (243, 128, 0)
    for j, s in enumerate(bits):
        deposit = p * deposit + (172 - 36 * s) * q**j
    z = -F(deposit, p ** len(bits) - q ** len(bits))
    initial, source = (z, [])
    for s in bits:
        source.append(z)
        word = ''
        for _ in range(7):
            word += str(int(z.numerator % 2 == 0))
            z = S(z)
        require(word == ('1101110', '1110110')[s], "word == ('1101110', '1110110')[s]")
    require(z == initial, 'z == initial')
    remainder = 2 * source[0] - source[1]
    seen, orbit, word = ({}, [], [])
    z = remainder
    while z not in seen:
        require(len(orbit) < 20000, 'len(orbit) < 20000')
        seen[z] = len(orbit)
        orbit.append(z)
        word.append(int(z.numerator % 2 == 0))
        z = S(z)
    first = seen[z]
    period = len(orbit) - first
    odds = sum(word[first:])
    require(period == 1242 and odds == 642, 'period == 1242 and odds == 642')
    require(3**odds < 2**period, '3 ** odds < 2 ** period')
    require(all((v > 0 for v in orbit[first:])), 'all((v > 0 for v in orbit[first:]))')
    require(
        all((v.denominator == 42665 for v in orbit)),
        'all((v.denominator == 42665 for v in orbit))',
    )
    for a, b in zip(orbit[first:], orbit[first + 1 :] + [orbit[first]]):
        require(S(a) == b, 'S(a) == b')
    delay_rate = F(5 * period, odds) - 7
    require(delay_rate == F(286, 107), 'delay_rate == F(286, 107)')
    return dict(
        bits=bits,
        source=str(initial),
        remainder=str(remainder),
        transient=first,
        cycle_first=str(orbit[first]),
        period=period,
        odds=odds,
        delay_rate=str(delay_rate),
        denominator=42665,
        scope='rational formal source only',
    )
