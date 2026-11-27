"""Second author implementation: rational lines and direct residue lifting."""

from fractions import Fraction


def is_factor(word):
    return '111' not in word and all(len(run) % 2 == 0 for run in word.strip('2').split('1'))


def residue_by_lifts(word):
    residue, modulus, endpoint, power = 1, 2, 1, 1
    for letter in word:
        exponent = int(letter)
        candidates = []
        for lift in range(1 << exponent):
            numerator = 3 * (endpoint + 2 * power * lift) + 1
            valuation = (numerator & -numerator).bit_length() - 1
            if valuation == exponent:
                candidates.append((residue + modulus * lift, numerator >> exponent))
        if len(candidates) != 1:
            raise ValueError('native lift is not unique')
        residue, endpoint = candidates[0]
        modulus <<= exponent
        power *= 3
    return residue, modulus


def interval(word, ratio):
    lines = [(Fraction(1), Fraction(0))]
    for letter in word:
        slope, intercept = lines[-1]
        divisor = 1 << int(letter)
        lines.append((3 * slope / divisor, (3 * intercept + 1) / divisor))
    lower, upper = 3, None
    for left_slope, left_intercept in lines:
        for right_slope, right_intercept in lines:
            slope = left_slope - ratio * right_slope
            intercept = left_intercept - ratio * right_intercept
            if slope > 0:
                crossing = -intercept / slope
                bound = crossing.numerator // crossing.denominator
                upper = bound if upper is None else min(upper, bound)
            elif slope < 0:
                crossing = -intercept / slope
                lower = max(lower, -((-crossing.numerator) // crossing.denominator))
            elif intercept > 0:
                return None
    if upper is not None and lower > upper:
        return None
    residue, modulus = residue_by_lifts(word)
    quotient, remainder = divmod(lower - residue, modulus)
    start = residue + (quotient + bool(remainder)) * modulus
    if upper is not None and start > upper:
        return None
    return lower, upper, residue, modulus


def fraction_cover(cap=41):
    words = ['']
    counts = []
    last = None
    for _ in range(cap):
        following = []
        for word in words:
            for letter in '12':
                child = word + letter
                if not is_factor(child):
                    continue
                bounds = interval(child, Fraction(5, 2))
                if bounds is not None:
                    following.append(child)
                    last = (child, bounds)
        words = following
        counts.append(len(words))
        if not words:
            break
    return counts, last
