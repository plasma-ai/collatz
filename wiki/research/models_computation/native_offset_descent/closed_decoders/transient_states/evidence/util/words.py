"""Exact affine words and signed-tail decisions for the retained certificates."""

from fractions import Fraction as F

A = (1, 2)
B = (1, 2, 4)


def word(source):
    if set(source) - {"A", "B"}:
        raise ValueError("unknown source macro")
    return sum((A if c == "A" else B for c in source), ())


def affine(exponents):
    total, numerator = 0, 0
    for exponent in exponents:
        numerator = 3 * numerator + 2**total
        total += exponent
    return F(3 ** len(exponents), 2**total), F(numerator, 2**total)


def compose(left, right):
    return left[0] * right[0], left[0] * right[1] + left[1]


def state(a, b):
    return F(a, 48), F(5 * a, 48) + b


def peel(numerator, length, total):
    exponents = []
    for remaining in range(length - 1, 0, -1):
        difference = numerator - 3**remaining
        if difference <= 0:
            return None
        exponent = (difference & -difference).bit_length() - 1
        if exponent == 0:
            return None
        exponents.append(exponent)
        numerator = difference >> exponent
    if numerator != 1 or sum(exponents) >= total:
        return None
    return tuple(exponents + [total - sum(exponents)])


def decode(source, a, b, c=None, d=None):
    if c is None:
        c, d = a, b
    slope, offset = affine(word(source))
    target_slope = F(c, a) * slope
    length = 0
    numerator, denominator = target_slope.numerator, target_slope.denominator
    while numerator % 3 == 0:
        numerator //= 3
        length += 1
    if numerator != 1 or denominator & (denominator - 1) or not length:
        return None
    total = denominator.bit_length() - 1
    if total < length:
        return None
    target_numerator = (
        c * (offset + 5 - 5 * slope) / 48 + d - target_slope * b
    ) * 2**total
    if target_numerator.denominator != 1:
        return None
    return peel(int(target_numerator), length, total)


def productions(exponents, p, q):
    rows = []
    for exponent in exponents:
        p, q = 3 * p, 3 * q + 1
        rows.append((p, q))
        p, q = p / 2**exponent, q / 2**exponent
    return rows


def envelope(rows, bound, floor):
    """Check the entire half-line by slopes and the endpoint."""
    p_max, q_max = bound
    return all(
        p <= p_max and p * floor + q <= p_max * floor + q_max for p, q in rows
    )


def full_envelope(rows, source, floor):
    """Strict piecewise-affine envelope, at all breakpoints and infinity."""
    points = {F(floor)}
    for p, q in source:
        for r, s in source:
            if p != r:
                x = F(s - q, p - r)
                if x >= floor:
                    points.add(x)
    if max(p for p, q in rows) >= max(p for p, q in source):
        return False
    return all(
        max(p * x + q for p, q in rows) < max(p * x + q for p, q in source)
        for x in points
    )


def signed_path(value, target, cap=10000):
    exponents, seen, total = [], {}, 0
    for step in range(cap):
        if value == target:
            return "arrived", tuple(exponents), None
        if value in seen:
            return "other cycle", tuple(exponents), (value, seen[value], step, total)
        seen[value] = step
        raw = 3 * value - 1
        if raw <= 0:
            return "nonpositive", tuple(exponents), value
        exponent = (raw.numerator & -raw.numerator).bit_length() - 1
        if exponent <= 0:
            return "non-native", tuple(exponents), value
        exponents.append(exponent)
        total += exponent
        value = raw / 2**exponent
    raise ValueError("signed path exhausted its cap; decision unresolved")


def all_tail(source, a, b):
    exponents = word(source)
    length, total = len(exponents), sum(exponents)
    slope, offset = affine(exponents)
    cut_numerator = (offset + 5 - 5 * slope) * 2**total / 48
    if cut_numerator.denominator != 1:
        raise ValueError("nonintegral macro cut numerator")
    initial = -b + F(a * int(cut_numerator), 3**length)
    reason, target, data = signed_path(initial, -b)
    if reason == "arrived":
        tail = F(len(target) - length, 2)
        if tail.denominator == 1 and sum(target) - total == 3 * tail:
            tail = max(0, int(tail))
            decoded = decode(source + "A" * tail, a, b)
            if decoded is None:
                raise ValueError("signed criterion disagrees with positive peeling")
            return "success", tail, decoded
        return "count mismatch", len(target) - length, sum(target) - total
    return reason, len(target), data


def recurrent_path(minimum, offset=101, cap=100000):
    value, seen, labels, exponents = minimum, {}, [], []
    for step in range(cap):
        if value in seen:
            return "repeat", labels, exponents, seen[value]
        if value < minimum:
            return "below", labels + [value], exponents, None
        seen[value] = step
        labels.append(value)
        raw = 3 * value + offset
        if raw <= 0:
            raise ValueError("nonpositive recurrence production")
        exponent = (raw & -raw).bit_length() - 1
        if exponent <= 0:
            raise ValueError("non-native recurrence edge")
        exponents.append(exponent)
        value = raw >> exponent
    raise ValueError("recurrence exhausted its cap; decision unresolved")
