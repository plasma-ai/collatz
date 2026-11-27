"""Source-sensitive bills on one literal resonance and twelve compressed placements."""

from fractions import Fraction as F

from .phases import cylinder, need, offset, replay


def literal_phase():
    s, n, prefix = 6, 4352, '111001'
    word = prefix + '0' * n + '0001111111110011'
    c, modulus = cylinder(word)
    source = c or modulus
    values = replay(source, word)
    h = values[s]
    ternary = 9**s
    need(h % 8 ** (n + 3) == 0, 'ordinary zero-run divisibility')
    need(h % ternary == (5 * 2 ** (n - 4)) % ternary, 'paid original prefix phase')
    multiplier = h // 8 ** (n + 3)
    need(
        (2 ** (2 * n + 13) * multiplier - 5) % ternary == 0,
        'joint congruence on the same source',
    )
    elementary = 2 ** (n - 4) * (ternary + 5)
    ancestry = 2 ** (n - 4) * (5 + 2 * F(9, 4) ** s)
    need(h >= elementary > ancestry, 'elementary phase bill dominates')
    a = F(offset(prefix), 9**s)
    debt = ((9**s + 5 * 4**s) * 2 ** (s + n - 4) - offset(prefix)) // 9**s
    floor = debt + 2 ** (s + n - 4)
    need(F(8, 9) ** s * ancestry - a == floor, 'signed ancestry pullback')
    need(source >= F(8, 9) ** s * elementary - a > floor, 'same source and correction')
    need(
        (len(word), source.bit_length(), floor.bit_length()) == (4374, 13122, 4356),
        'literal source, clock and floor sizes',
    )


def logarithm_bounds(z, terms=64):
    low = 2 * sum((z ** (2 * k + 1) / F(2 * k + 1) for k in range(terms)), F(0))
    high = low + 2 * z ** (2 * terms + 1) / (F(2 * terms + 1) * (1 - z * z))
    return low, high


def lift_resonance(exponent):
    n, modulus, order = 0, 3, 2
    for _ in range(1, exponent):
        modulus *= 3
        choices = [
            n + i * order
            for i in range(3)
            if (5 * pow(2, n + i * order, modulus) + 16) % modulus == 0
        ]
        need(len(choices) == 1, 'unique ternary resonance lift')
        n = choices[0]
        order *= 3
    return (n if n else order), order


def ceil(value):
    return (value.numerator + value.denominator - 1) // value.denominator


def placements():
    lr, ur = logarithm_bounds(F(1, 17))
    l2, u2 = logarithm_bounds(F(1, 3))
    alo, ahi = lr / u2, ur / l2
    need(F(1, 6) < alo < ahi < F(1, 5), 'exact logarithmic interval')
    end = 0
    for s in range(1, 13):
        n, period = lift_resonance(2 * s)
        while True:
            v, upper = ceil(F(n + 3) / ahi), ceil(F(n + 3) / alo)
            need(v == upper, 'exact compressed placement')
            if v - s >= end:
                break
            n += period
        need((5 * pow(2, n, 9**s) + 16) % 9**s == 0, 'original resonant prefix')
        need(alo * v >= n + 3 and ahi * (v - 1) < n + 3, 'certified ceiling')
        need(
            3 * (n + 3) - ahi * v >= 2 * (n + 3) - ahi,
            'ordinary root divisibility bill already diverges',
        )
        end = v + n + 16
    return 12
