"""Integer maps, literal guards, ranks and optimization-safe obligations."""

from tools import Checker

checker = Checker(quiet=True)


def check(ok, reason):
    if not checker.check(reason, bool(ok)):
        raise RuntimeError(reason)


def val(x, prime=3):
    check(x > 0, "positive valuation input")
    result = 0
    while x % prime == 0:
        x //= prime
        result += 1
    return result


def T(x, multiplier=3, constant=1):
    return (multiplier * x + constant) // 2 if x % 2 else x // 2


def pi(x):
    check(x > 0, "positive quotient input")
    x >>= val(x, 2)
    a, b = val(x + 1, 2), val(x + 1)
    return a + b, (x + 1) // (2**a * 3**b)


def rank(x):
    j, v = pi(x)
    return 2**j * v


def Q(state):
    j, v = state
    return pi(3**j * v - 1)


def iterate_Q(state, count):
    for _ in range(count):
        state = Q(state)
    return state


def carry(word):
    result = 0
    for i, letter in enumerate(word):
        check(letter in "EO", "word alphabet")
        if letter == "O":
            result = 3 * result + 2**i
    return result


def path(start, word):
    values, counts = [start], [0]
    for letter in word:
        check((values[-1] % 2 == 1) == (letter == "O"), "literal parity guard")
        values.append(T(values[-1]))
        counts.append(counts[-1] + (letter == "O"))
    return values, counts


def macros(start, exponents):
    x = start
    for a in exponents:
        numerator = (x << a) - 1
        if numerator % 3:
            return None
        x = numerator // 3
        check(x > 0 and x % 2 == 1, "legal macro gives a positive odd head")
    return x


def inverse(start, word):
    x = start
    for letter in reversed(word):
        if letter == "E":
            x *= 2
        else:
            if (2 * x - 1) % 3:
                return None
            x = (2 * x - 1) // 3
    return x
