"""Exact signed collision, all-phase transport failure, and comparison maps."""

from fractions import Fraction as Q
from math import gcd

from common import primitive, require, rho, signed_rho, source, v2


def run():
    alpha = (3, 1, 3)
    beta = (3, 3, 1)
    require(signed_rho(alpha, {0}) == signed_rho(beta, {1}) == -31,
            'three-letter signed collision')
    require((rho(alpha), rho(beta)) == (49, 97), 'different positive sums')
    alpha = alpha * 3
    beta = beta + (3, 1, 3) * 2
    value = signed_rho(alpha, {0, 3, 6})
    require(value == signed_rho(beta, {1, 3, 6}) == -423367,
            'nine-letter signed collision')
    modulus = 2 ** 21 + 3 ** 9
    divisor = gcd(modulus, value)
    require(divisor == 423367 and divisor > 288, 'false signed arc inequality')
    require(2 ** 21 > 3 ** 9 and gcd(divisor, 6) == 1,
            'signed counterexample domain')
    require(sum(alpha[i] for i in (3, 4, 5, 6, 7, 8, 0)) == 17,
            'long arc total')

    old_alpha = [3, 3, 3, 1, 3, 1, 3, 1, 3, 1, 3, 1]
    new_alpha = [3, 3, 1, 3, 3, 1, 3, 1, 3, 1, 3, 1]
    old_rev = {2, 4, 6, 8, 10}
    new_rev = {1, 4, 6, 8, 10}
    word, _, xs, ys, D, M = source(old_alpha, old_rev, 2)
    new_word, _, xx, yy, new_D, new_M = source(new_alpha, new_rev, 2)
    forcing = 30262465
    old = [Q(forcing * n, D * M) for n in xs + ys]
    new = [Q(forcing * n, D * M) for n in xx + yy]
    require((D, M) == (new_D, new_M) and D == 66577423,
            'single exchange retains parameters')
    require(signed_rho(old_alpha, old_rev) ==
            signed_rho(new_alpha, new_rev) == -13528061,
            'single exchange retains full signed numerator')
    require(primitive(word) and primitive(new_word), 'primitive exchange controls')
    require(all(x.denominator == 1 and x > 0 and int(x) % 2 for x in old),
            'every old source phase is positive odd integral')
    require(all(x.denominator == 11 and x > 0 for x in new),
            'every new source phase loses integrality by eleven')
    require(max(old) == 104748173 and max(new) == Q(1120737103, 11),
            'exact single-exchange maxima')
    require(max(new) < max(old), 'real descent does not preserve integrality')

    cases = (
        (3, -1, 5, 2, 3), (3, -1, 17, 7, 11),
        (3, 1, -5, 2, 3), (3, 1, -17, 7, 11), (3, 1, -1, 1, 1),
        (5, 1, 13, 3, 7), (5, 1, 17, 3, 7),
    )
    for multiplier, forcing, start, period, total in cases:
        phase = start
        phases = []
        letters = []
        while phase not in phases and len(phases) <= period:
            phases.append(phase)
            value = multiplier * phase + forcing
            require(value != 0, 'nonzero comparison-map numerator')
            exponent = v2(value)
            letters.append(exponent)
            phase = value // 2 ** exponent
        require(phase == start and len(phases) == period and sum(letters) == total,
                f'exact comparison cycle {multiplier}x{forcing:+d} through {start}')
        copies = 1
        while copies * period % 2 or copies * total % 2:
            copies += 1
        repeated = phases * copies
        half = len(repeated) // 2
        require(repeated[:half] == repeated[half:], 'comparison even lift has height zero')
    print('signed arc counterexample, single exchange, and seven comparison cycles checked')
