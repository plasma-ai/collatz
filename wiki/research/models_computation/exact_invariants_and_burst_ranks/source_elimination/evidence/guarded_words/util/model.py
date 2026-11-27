"""Exact rank grammar and an independent literal inverse implementation."""

from fractions import Fraction
from functools import lru_cache

from tools import Checker

CHECKER = Checker(quiet=True)


def need(condition, label, detail=""):
    """A theorem check that remains active with Python optimization enabled."""
    if not CHECKER.check(label, bool(condition), str(detail)):
        raise ValueError(f"{label}: {detail}")


def valuation(n, prime):
    need(isinstance(n, int) and n > 0, "valuation has positive integer input", n)
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def canonical(n):
    exponent = valuation(n, 3)
    return (n // 3**exponent) * 2**exponent


def coordinates(rank):
    need(rank > 0 and rank % 2 == 0 and rank % 3 != 0,
         "canonical rank domain", rank)
    exponent = valuation(rank, 2)
    return exponent, rank // 2**exponent


def endpoint(rank):
    exponent, unit = coordinates(rank)
    return 3**exponent * unit - 1


def step(n, multiplier=3, sign=1):
    need(isinstance(n, int) and n > 0, "positive integer orbit state", n)
    return n // 2 if n % 2 == 0 else (multiplier*n + sign) // 2


def literal(n, word, multiplier=3, sign=1):
    values = [n]
    for letter in word:
        need(letter in "EO", "literal alphabet", letter)
        need((n % 2 == 0) == (letter == "E"), "literal parity guard",
             (n, letter, word))
        n = step(n, multiplier, sign)
        values.append(n)
    return values


def parent(rank):
    exponent, unit = coordinates(rank)
    z = 3**exponent * unit
    if z % 4 == 3:
        return (z+1)//2, 1, 1
    if exponent >= 2:
        return (3**(exponent-1)*unit+1)//2, 2, 2
    return canonical((rank+2)//4), 2, 3


def children(rank):
    exponent, unit = coordinates(rank)
    result = []
    if rank % 3 == 2:
        reserve = valuation(2*rank-1, 3)
        result.append((canonical(2*rank-1), 1, ("B", reserve)))
    for index in range(exponent):
        value = canonical(2**(exponent-index+2)*3**index*unit-2)
        result.append((value, 2, ("S", index)))
    return result


@lru_cache(maxsize=200000)
def minimum(rank, budget):
    need(budget >= 0, "nonnegative inverse budget", budget)
    best = rank
    for child, cost, _ in children(rank):
        if cost <= budget:
            best = min(best, minimum(child, budget-cost))
    return best


@lru_cache(maxsize=200000)
def literal_minimum(value, budget):
    """Raw-T inverse recursion, independent of the rank-child formulas."""
    need(value > 0 and budget >= 0, "literal inverse domain", (value, budget))
    chain = [value]
    while (2*chain[-1]-1) % 3 == 0:
        predecessor = (2*chain[-1]-1)//3
        need(0 < predecessor < chain[-1], "odd inverse strictly contracts")
        chain.append(predecessor)
    candidates = [n+1 for n in chain if n % 2]
    if budget:
        for n in chain:
            candidate = literal_minimum(2*n, budget-1)
            if candidate is not None:
                candidates.append(candidate)
    return min(candidates) if candidates else None


def replay(rank, labels):
    values, total = [rank], 0
    for label in labels:
        matches = [(child, cost) for child, cost, name in children(rank)
                   if name == tuple(label)]
        need(len(matches) == 1, "unique specified complete-grammar child", label)
        child, cost = matches[0]
        need(parent(child)[:2] == (rank, cost), "child decodes to actual parent")
        rank = child
        values.append(rank)
        total += cost
    return values, total


def edge_word(rank):
    ancestor, cost, kind = parent(rank)
    if kind == 1:
        word = "E" + "O"*coordinates(ancestor)[0]
    elif kind == 2:
        word = "EE" + "O"*(coordinates(ancestor)[0]-1)
    else:
        word = "EE" + "O"*(valuation((rank+2)//4, 2)-1)
    need(word.count("E") == cost, "edge word has claimed even cost")
    need(literal(endpoint(rank), word)[-1] == endpoint(ancestor),
         "edge word reaches the full ancestor endpoint")
    return ancestor, cost, word


def parent_trace(rank, limit=10000):
    trace = [rank]
    while trace[-1] != 2:
        need(len(trace) < limit, "parent trace reached its checked stopping state",
             (rank, limit))
        trace.append(parent(trace[-1])[0])
    return trace


def orbit_to_repeat(n, multiplier=3, sign=1, limit=10000):
    values, seen = [], {}
    while n not in seen:
        need(len(values) < limit, "raw orbit closes before explicit limit",
             (values[:1], multiplier, sign, limit))
        seen[n] = len(values)
        values.append(n)
        n = step(n, multiplier, sign)
    return values, values[seen[n]:]


def path_to_two(n, limit=10000):
    values = [n]
    while values[-1] != 2:
        need(len(values) < limit, "finite phase witness reaches 2", (n, limit))
        values.append(step(values[-1]))
    return values


def affine(word, multiplier=3):
    odd, constant = 0, 0
    for position, letter in enumerate(word):
        need(letter in "EO", "affine alphabet", letter)
        if letter == "E":
            constant += 2**position
        else:
            constant *= multiplier
            odd += 1
    return odd, constant


def fiber(constant, length, state_limit=250000):
    """Backward recurrence with proved zero-input bounds and full support."""
    states = 0

    @lru_cache(None)
    def solve(value, remaining):
        nonlocal states
        states += 1
        need(states <= state_limit, "constant-fiber state limit not exhausted",
             (constant, length, state_limit))
        if remaining == 0:
            return ((0, ""),) if value == 0 else ()
        if value == 0:
            return ((remaining, "O"*remaining),)
        if value < 0:
            return ()
        first_even = (value & -value).bit_length()-1
        if first_even:
            if first_even >= remaining:
                return ()
            return tuple((odd+first_even, "O"*first_even+word)
                         for odd, word in solve(value//2**first_even,
                                                remaining-first_even))
        if not 2**remaining-1 <= value <= 3**(remaining-1):
            return ()
        options = {}
        if value >= 2**(remaining-1):
            for odd, word in solve(value-2**(remaining-1), remaining-1):
                options[odd] = word+"E"
        if value % 3 == 0:
            for odd, word in solve(value//3, remaining-1):
                need(odd+1 not in options, "constant/length/count word uniqueness")
                options[odd+1] = word+"O"
        return tuple(sorted(options.items()))

    options = dict(solve(constant, length))
    for odd, word in options.items():
        need(len(word) == length and affine(word) == (odd, constant),
             "constant-fiber word decodes", (constant, length, odd))
    return options


def clear_minima():
    minimum.cache_clear()
    literal_minimum.cache_clear()
