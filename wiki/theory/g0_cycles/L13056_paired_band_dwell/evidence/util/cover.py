"""Exact integer intervals intersected with literal paired cylinders."""

from fractions import Fraction
from itertools import product

TRANS = {0: {1: 1, 2: 3}, 1: {1: 2, 2: 3}, 2: {2: 3}, 3: {2: 0}}


def advance(mask, exponent):
    return sum(1 << target for target in {
        TRANS[state][exponent] for state in range(4)
        if mask >> state & 1 and exponent in TRANS[state]
    })


def native(start, word, multiplier=3, forcing=1):
    values = [start]
    for exponent in word:
        numerator = multiplier * values[-1] + forcing
        if not numerator:
            raise ValueError('zero native numerator')
        valuation = (abs(numerator) & -abs(numerator)).bit_length() - 1
        if valuation != exponent:
            raise ValueError('wrong literal exponent')
        values.append(numerator // (1 << exponent))
    return values


def grammar_check():
    """Compare the phase automaton with the whole-fragment run predicate."""
    tested = 0
    for length in range(1, 11):
        for word in product((1, 2), repeat=length):
            mask = 15
            for exponent in word:
                mask = advance(mask, exponent)
            text = ''.join(map(str, word))
            # Runs of ones have length <=2. Only an internal run of twos
            # must be even; an initial or terminal run may be truncated.
            internal = text.strip('2').split('1')
            direct = '111' not in text and all(len(run) % 2 == 0 for run in internal)
            if bool(mask) != direct:
                raise ValueError(('grammar disagreement', text))
            tested += 1
    return tested


def least_member(residue, modulus, lower):
    return residue + modulus * (-((residue - lower) // modulus))


def cover(ratio_numerator, ratio_denominator, cap, minimum_start=3):
    """Keep every positive integer in every surviving interval/cylinder.

    A row is (word, phase mask, mass, numerator, affine prefixes, low, high).
    high=None denotes an unbounded interval. No size cutoff is used.
    """
    rows = [((), 15, 0, 0, [(1, 0, 0)], minimum_start, None)]
    layers = []
    witnesses = []
    R, S = ratio_numerator, ratio_denominator
    for length in range(1, cap + 1):
        following = []
        power = 3**length
        for word, mask, mass, numerator, states, low, high in rows:
            for exponent in (1, 2):
                next_mask = advance(mask, exponent)
                if not next_mask:
                    continue
                new_mass = mass + exponent
                new_numerator = 3 * numerator + (1 << mass)
                lower, upper = low, high
                empty = False
                for old_power, old_numerator, old_mass in states:
                    inequalities = [
                        (S * (power << old_mass) - R * (old_power << new_mass),
                         R * (old_numerator << new_mass) - S * (new_numerator << old_mass)),
                        (S * (old_power << new_mass) - R * (power << old_mass),
                         R * (new_numerator << old_mass) - S * (old_numerator << new_mass))]
                    for coefficient, bound in inequalities:
                        if coefficient > 0:
                            ceiling = bound // coefficient
                            upper = ceiling if upper is None else min(upper, ceiling)
                        elif coefficient < 0:
                            lower = max(lower, -((-bound) // coefficient))
                        elif bound < 0:
                            empty = True
                    if empty or (upper is not None and lower > upper):
                        empty = True
                        break
                if empty:
                    continue
                modulus = 1 << (new_mass + 1)
                residue = (((1 << new_mass) - new_numerator)
                           * pow(power, -1, modulus)) % modulus
                start = least_member(residue, modulus, lower)
                if upper is not None and start > upper:
                    continue
                new_word = word + (exponent,)
                values = native(start, new_word)
                if S * max(values) > R * min(values):
                    raise ValueError('retained integer violates the band')
                following.append((new_word, next_mask, new_mass, new_numerator,
                                  states + [(power, new_numerator, new_mass)], lower, upper))
        rows = following
        layers.append({'length': length, 'cylinders': len(rows),
                       'unbounded': sum(row[-1] is None for row in rows)})
        if rows:
            word, mask, mass, numerator, states, low, high = rows[0]
            modulus = 1 << (mass + 1)
            residue = (((1 << mass) - numerator) * pow(3**length, -1, modulus)) % modulus
            witnesses.append({'length': length, 'word': ''.join(map(str, word)),
                              'mass': mass, 'numerator': numerator, 'lower': low,
                              'upper': high, 'residue': residue, 'modulus': modulus,
                              'start': least_member(residue, modulus, low)})
        if not rows:
            break
    return {'ratio': [R, S], 'closed': not rows, 'layers': layers,
            'last_witness': witnesses[-1] if witnesses else None}


def critical_window(length):
    """Construct one exact minimum-rooted ordinary 8/3-band window."""
    word = []
    boundary_power = Fraction(1)
    while len(word) < length:
        block = (1, 1, 2, 2) if boundary_power < Fraction(32, 27) else (1, 2, 2)
        word.extend(block)
        boundary_power *= Fraction(3**len(block), 1 << sum(block))
        if not Fraction(1) <= boundary_power < Fraction(3, 2):
            raise ValueError('homogeneous boundary left its invariant interval')
    word = tuple(word[:length])
    mass = numerator = 0
    lower = 3
    for index, exponent in enumerate(word, 1):
        numerator = 3 * numerator + (1 << mass)
        mass += exponent
        power = 3**index
        denominator = 8 * (1 << mass) - 3 * power
        if denominator <= 0 or power < (1 << mass):
            raise ValueError('homogeneous prefix outside [1,8/3)')
        lower = max(lower, -((-3 * numerator) // denominator))
    modulus = 1 << (mass + 1)
    residue = (((1 << mass) - numerator) * pow(3**length, -1, modulus)) % modulus
    start = least_member(residue, modulus, lower)
    values = native(start, word)
    if min(values) != start or 3 * max(values) > 8 * start:
        raise ValueError('critical-band witness failed')
    mask = 15
    for exponent in word:
        mask = advance(mask, exponent)
    if not mask:
        raise ValueError('constructed word is not paired')
    return {'length': length, 'mass': mass, 'start': start, 'maximum': max(values),
            'endpoint': values[-1], 'word': ''.join(map(str, word)),
            'lower': lower, 'modulus': modulus, 'residue': residue}


def control_cycles():
    result = []
    for multiplier, forcing, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13),
                                        (5, 1, 17), (3, 1, 1), (3, 1, -1),
                                        (3, 1, -5), (3, 1, -17)]:
        states, word = [], []
        value, mass, numerator = start, 0, 0
        while value not in states:
            if len(states) > 100:
                raise ValueError('unfinished native control')
            states.append(value)
            next_numerator = multiplier * value + forcing
            exponent = (abs(next_numerator) & -abs(next_numerator)).bit_length() - 1
            word.append(exponent)
            value = next_numerator // (1 << exponent)
            numerator = multiplier * numerator + forcing * (1 << mass)
            mass += exponent
        if value != start or native(start, word, multiplier, forcing)[-1] != start:
            raise ValueError('native control has not closed')
        modulus = 1 << (mass + 1)
        residue = (((1 << mass) - numerator)
                   * pow(multiplier**len(word), -1, modulus)) % modulus
        if start % modulus != residue:
            raise ValueError('native control cylinder failed')
        cyclic = False
        for state in range(4):
            mask = 1 << state
            for _ in range(4):
                for exponent in word:
                    mask = advance(mask, exponent)
                cyclic |= bool(mask >> state & 1)
        expected = multiplier == 3 and forcing == 1 and start == 1
        if cyclic != expected:
            raise ValueError('native control grammar failed')
        result.append({'multiplier': multiplier, 'forcing': forcing, 'start': start,
                       'word': word, 'states': states, 'cyclic_paired': cyclic})
    return result
