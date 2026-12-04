"""Signed, coefficient-five, terminal, and opposite-height rational controls."""

from itertools import combinations

from .checks import require
from .exact import F, affine, compose, cycle, fixed, inverse, value, word


def run():
    fixtures = (
        (3, 1, "121232", F(1469, 1319), F(14444, 1319)),
        (3, 1, "111125", F(697, 1319), F(27980, 1319)),
        (3, 1, "1211152", F(4823, 6005), F(141728, 6005)),
        (3, 1, "1121125", F(2707, 6005), F(107492, 6005)),
        (3, -1, "12", F(5), F(20)),
        (3, -1, "1112114", F(17), F(272)),
        (5, 1, "115", F(13), F(416)),
        (5, 1, "151", F(33), F(416)),
        (5, 1, "133", F(17), F(216)),
    )
    for multiplier, constant, digits, start, maximum in fixtures:
        w = word(digits)
        require(
            fixed(w, multiplier, constant) == start,
            ("control cut", digits, multiplier, constant),
        )
        require(
            cycle(w, multiplier, constant)[1] == maximum,
            ("control complete height", digits, multiplier, constant),
        )
    for length in (1, 2, 3, 7):
        require(cycle((2,) * length)[1] == 4, "terminal repetition")
    h = (F(1, 2), F(1, 2))
    state = h
    states = [state]
    for e, t in zip(word("151"), word("133")):
        state = compose(affine((t,), 5), compose(state, inverse(affine((e,), 5))))
        states.append(state)
    require(
        states == [h, (F(1, 2), F(3, 2)), (F(2), F(1)), h],
        "coefficient-five closed state chain",
    )
    require(value(h, 33) == 17, "coefficient-five 33 to 17")
    allowed = set()
    for cuts in combinations(range(1, 7), 2):
        points = (0, *cuts, 7)
        w = tuple(points[j + 1] - points[j] for j in range(3))
        allowed.add(fixed(w, 5))
    for x in cycle(word("133"), 5)[0]:
        numerator = (x + 1).numerator
        exponent = (numerator & -numerator).bit_length() - 1
        require(
            (x + 1) / 2**exponent not in allowed,
            "least coefficient-five same-type neighbor fails",
        )
