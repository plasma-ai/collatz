"""Decreasing-count word recursion; every failed budget is an error."""

from functools import lru_cache


def data(word):
    positions = [time for time, bit in enumerate(word) if bit == "1"]
    carry = sum(2**time * 3**(len(positions) - index - 1)
                for index, time in enumerate(positions))
    return len(word), len(positions), carry


def find_gain(word, state_limit=300000):
    length, count, carry = data(word)
    target = carry * pow(2**length, -1, 3**count) % 3**count
    states = 0

    @lru_cache(None)
    def visit(odd, residue, zeros):
        nonlocal states
        states += 1
        if states > state_limit:
            raise RuntimeError("short-count state limit exhausted")
        if odd == 0:
            return ""
        if residue % 3 == 0:
            return None
        for trailing in range(zeros + 1):
            numerator = (2**(trailing + 1) * residue - 1) % 3**odd
            if numerator % 3:
                continue
            prefix = visit(odd - 1, numerator // 3, zeros - trailing)
            if prefix is not None:
                return prefix + "1" + "0" * trailing
        return None

    for odd in range(1, count + 1):
        maximum_length = odd - 1
        while 3**odd * 2**length > 3**count * 2**(maximum_length + 1):
            maximum_length += 1
        if maximum_length < odd:
            continue
        result = visit(odd, target % 3**odd, maximum_length - odd)
        if result is not None:
            return result, states
    return None, states


def equal_words(word, state_limit=300000):
    """Count exact equal-clock words starting with one and maximize their carry."""
    length, count, carry = data(word)
    target = carry * pow(2**length, -1, 3**count) % 3**count
    states = 0

    @lru_cache(None)
    def visit(odd, residue, zeros):
        nonlocal states
        states += 1
        if states > state_limit:
            raise RuntimeError("equal-clock state limit exhausted")
        if odd == 0:
            return (0, "", 1) if zeros == 0 else None
        if residue % 3 == 0:
            return None
        best, ways = None, 0
        for trailing in range(zeros + 1):
            numerator = (2**(trailing + 1) * residue - 1) % 3**odd
            if numerator % 3:
                continue
            previous = visit(odd - 1, numerator // 3, zeros - trailing)
            if previous is None:
                continue
            old_carry, prefix, count_ways = previous
            new_carry = 3 * old_carry + 2**len(prefix)
            candidate = prefix + "1" + "0" * trailing
            ways += count_ways
            if best is None or new_carry > best[0]:
                best = new_carry, candidate
        return None if best is None else (best[0], best[1], ways)

    return visit(count, target, length - count), states
