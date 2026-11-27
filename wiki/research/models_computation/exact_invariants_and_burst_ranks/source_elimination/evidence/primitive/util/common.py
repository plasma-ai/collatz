"""Optimization-safe predicates and exact integer/rational operations."""

from tools import Checker

checker = Checker(quiet=True)


def check(ok, reason="exact arithmetic obligation"):
    if not checker.check(str(reason), bool(ok)):
        raise RuntimeError(str(reason))


def T(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2


def val(x, p):
    check(x != 0, "valuation input is nonzero")
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def rank(x):
    check(x > 0, "canonical rank input is positive")
    while x % 2 == 0:
        x //= 2
    b = val(x + 1, 3)
    return (x + 1) // 3**b * 2**b


def fwd(x, word, a=3, c=1):
    for ch in word:
        check(ch in "EO", "forward word alphabet")
        check((x % 2 == 1) == (ch == "O"), "literal forward parity")
        x = T(x, a, c)
        check(x > 0, "positive forward value")
    return x


def inv(x, word):
    for ch in word:
        check(ch in "EO", "inverse word alphabet")
        if ch == "O":
            check(x % 3 == 2, "actual inverse odd guard")
            x = (2 * x - 1) // 3
            check(x > 0 and x % 2 == 1, "positive odd inverse value")
        else:
            x *= 2
            check(x > 0 and x % 2 == 0, "positive even inverse value")
    return x


def finv(x, word):
    for ch in word:
        x = (2 * x - 1) / 3 if ch == "O" else 2 * x
    return x
