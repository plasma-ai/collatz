"""Exact reconstruction and arithmetic shared by the retained certificates."""

from math import gcd


def require(ok, message):
    """Keep every mathematical guard active under python -O."""
    if not ok:
        raise ValueError(message)


def core(value):
    """Remove every factor two and three from a nonzero integer."""
    require(value != 0, "zero has no core")
    value = abs(value)
    value >>= (value & -value).bit_length() - 1
    while value % 3 == 0:
        value //= 3
    return value


def cycle(word):
    """Reconstruct an odd rational cycle and check every literal unit row."""
    require(
        bool(word) and all(type(e) is int and e >= 1 for e in word),
        "invalid exponent word",
    )
    value, total = 0, 0
    for exponent in word:
        value = 3 * value + (1 << total)
        total += exponent
    denominator = (1 << total) - 3 ** len(word)
    require(
        denominator > 0 and gcd(denominator, 6) == 1,
        "nonpositive or nonunit denominator",
    )
    values = []
    for exponent in word:
        values.append(value)
        value, remainder = divmod(3 * value + denominator, 1 << exponent)
        require(remainder == 0, "row division has a remainder")
    require(value == values[0], "cyclic closure failed")
    require(
        all(n > 0 and n % 2 and n % 3 for n in values),
        "positivity or exact odd branch failed",
    )
    return values, denominator


def affine(word, count):
    """Return the slope numerator, forcing numerator and exponent prefixes."""
    a, b, s = [1], [0], [0]
    for exponent in word[: count - 1]:
        a.append(3 * a[-1])
        b.append(3 * b[-1] + 2 ** s[-1])
        s.append(s[-1] + exponent)
    require(len(a) == count, "prefix too short")
    return a, b, s


def zero_equation(word, coefficients):
    """Compute the exact equation U*y_0+V for a signed prefix sum."""
    a, b, s = affine(word, len(coefficients))
    scale = s[-1]
    u = sum(c * x * 2 ** (scale - t) for c, x, t in zip(coefficients, a, s))
    v = sum(c * x * 2 ** (scale - t) for c, x, t in zip(coefficients, b, s))
    require(u != 0, "signed slope cancellation contradicts the claimed premise")
    return u, v
