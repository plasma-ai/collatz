"""Checks that stay active under optimized Python."""

from fractions import Fraction

CHECK_COUNT = 0


def require(ok, label):
    global CHECK_COUNT
    CHECK_COUNT += 1
    if not ok:
        raise RuntimeError(label)


def v2(x):
    x = Fraction(x)
    require(x != 0 and x.denominator % 2 == 1, "nonzero odd denominator")
    n = abs(x.numerator)
    return (n & -n).bit_length() - 1
