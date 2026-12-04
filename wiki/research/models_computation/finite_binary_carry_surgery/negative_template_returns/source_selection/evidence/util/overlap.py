"""Literal first test of averaging overlapping source phases."""

from fractions import Fraction as F

from util.checks import require
from util.closed_core_test import fixed_cycle
from util.first_tests import affine


def check_overlap():
    source = fixed_cycle([1, 1, 1, 0, 0], 5)
    target = fixed_cycle([1, 1, 0, 1, 0], 5)
    require(source == [19, 31, 49, 76, 38], "native overlap source")
    require(target == [23, 37, 58, 29, 46], "native overlap output")
    require(max(target) < max(source), "full overlap height decrease")
    require(
        target[:3] == [(2 * source[i] + source[i + 1]) / 3 for i in range(3)],
        "overlap common prefix means",
    )
    require(target[4] == (source[3] + 2 * source[1]) / 3, "unequal-clock mean")
    for word, replacement in (([1], [1]), ([1, 0, 0], [0, 1, 0])):
        a, b, c = affine(word)
        ao, bo, co = affine(replacement)
        require(
            (a, b) == (ao, bo) and 7 * c + b == a + 6 * co,
            "negative-one chart identity H=(7x+q)/6",
        )
    boundary = fixed_cycle([1, 0, 0], 5)
    same = fixed_cycle([0, 1, 0], 5)
    require(max(boundary) == max(same) == 4, "overlap equality boundary x=q/5")
    rational_source = fixed_cycle([1, 1, 1, 0, 0])
    require(rational_source[0] == F(19, 5), "unit normalization remains rational")
