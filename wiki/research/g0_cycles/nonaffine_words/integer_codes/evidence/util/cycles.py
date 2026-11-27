"""Exact literal cycles and complete finite functional graphs."""
from fractions import Fraction as Q


def require(condition, message):
    if not condition:
        raise ValueError(message)


def valuation(n):
    return (abs(n) & -abs(n)).bit_length() - 1 if n else float("inf")


def edge(x, m=3, d=1):
    z = Q(m * x + d)
    require(z != 0 and z.denominator % 2 == 1, "undefined odd edge")
    e = valuation(z.numerator)
    require(e >= 1, "input is not 2-adically odd")
    return z / 2**e, e


def fixed(word, m=3, d=1):
    carry, total = 0, 0
    for e in word:
        require(e >= 1, "nonpositive exponent")
        carry = m * carry + 2**total
        total += e
    x = Q(d * carry, 2**total - m ** len(word))
    values = []
    for e in word:
        values.append(x)
        x, actual = edge(x, m, d)
        require(actual == e, "word has wrong literal exponent")
    require(x == values[0], "word does not close")
    return values


def integer_cycle(seed, m, d):
    values, exponents, seen = [], [], set()
    x = Q(seed)
    while x not in seen:
        require(len(values) < 10000, "control did not close within declared limit")
        require(x.denominator == 1, "control not integer")
        seen.add(x)
        values.append(int(x))
        x, e = edge(x, m, d)
        exponents.append(e)
    require(x == seed, "control seed is transient")
    return values, exponents


def bounded_cycles(m, d, bound):
    """All cycles wholly in the positive odd integers strictly below bound."""
    done, result = set(), []
    for seed in range(1, bound, 2):
        if seed in done:
            continue
        path, positions, x = [], {}, seed
        while 0 < x < bound and x not in done and x not in positions:
            positions[x] = len(path)
            path.append(x)
            z = m * x + d
            require(z != 0, "graph has undefined edge")
            x = z // 2 ** valuation(z)
        done.update(path)
        if x in positions:
            cycle = path[positions[x]:]
            i = cycle.index(min(cycle))
            result.append(cycle[i:] + cycle[:i])
    return sorted(result, key=lambda c: (len(c), max(c)))
