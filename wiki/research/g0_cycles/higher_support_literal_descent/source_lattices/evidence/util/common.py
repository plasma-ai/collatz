"""Declared native sources and optimization-safe evidence checks."""

from tools import Checker

CHECK = Checker(quiet=True)


def need(condition, description):
    if not CHECK.check(description, bool(condition)):
        raise ArithmeticError(description)


CASES = {
    "eight": ((1, 1, 3, 1, 1, 2, 1, 3), 3, 1),
    "retained": ((1,) * 12 + (2, 3, 7), 3, 1),
    "minus5": ((1, 2), 3, -1),
    "minus17": ((1, 1, 1, 2, 1, 1, 4), 3, -1),
    "negative5": ((1, 2), 3, 1),
    "negative17": ((1, 1, 1, 2, 1, 1, 4), 3, 1),
    "five13": ((1, 1, 5), 5, 1),
    "five17": ((1, 3, 3), 5, 1),
    "five1": ((1, 4), 5, 1),
    "offset59": ((1, 2, 1, 2, 1, 3), 3, 59),
}


def prefix(w):
    ss = [0]
    for a in w:
        ss.append(ss[-1] + a)
    return lambda j: ss[j % len(w)] + j // len(w) * sum(w)


def period(w):
    return next(
        (
            k
            for k in range(1, len(w) + 1)
            if len(w) % k == 0 and w[:k] * (len(w) // k) == w
        )
    )
