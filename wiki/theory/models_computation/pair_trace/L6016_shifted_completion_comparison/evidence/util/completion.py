"""Exact trajectory and finite progression certificates, with no import effects."""

from fractions import Fraction as F
from typing import NamedTuple


class Row(NamedTuple):
    time: int
    value: int
    clock: F
    completion: F
    shifted: F
    word: str


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def data(word):
    count, carry = 0, 0
    require(set(word) <= {"0", "1"}, "binary word")
    for time, bit in enumerate(word):
        if bit == "1":
            count += 1
            carry = 3 * carry + 2**time
    return len(word), count, carry


def realizer(word, lift=0):
    length, count, carry = data(word)
    modulus = 2**length
    return (-carry * pow(3**count, -1, modulus)) % modulus + modulus * lift


def trajectory(source, horizon, multiplier=3, sign=1):
    value, clock, word = source, F(1), ""
    result = [Row(0, value, clock, F(value), F(value + 1), word)]
    for time in range(1, horizon + 1):
        odd = value & 1
        word += str(odd)
        value = (multiplier * value + sign) // 2 if odd else value // 2
        clock *= F(multiplier if odd else 1, 2)
        result.append(Row(time, value, clock, F(value) / clock,
                          F(value + 1) / clock, word))
    return result


def endpoint_parameters(target, side, horizon):
    """All affine equations before a certified stopping event."""
    count, exceptions = 0, []
    for left in target:
        for right in side:
            if right.clock <= left.clock:
                continue
            parameter = F(left.value - right.value) / (
                2**horizon * (right.clock - left.clock)
            )
            count += 1
            if parameter >= 0 and parameter.denominator == 1:
                exceptions.append((left.time, right.time, int(parameter)))
    return count, exceptions


def progression(source, through, horizon):
    """Check the finite hypotheses of the proof's all-length reduction.

    Every candidate has a certified event by horizon or the routine fails.
    No source is rejected because a numerical search limit is exhausted.
    """
    require(horizon >= through, "binary horizon covers target")
    target = trajectory(source, through)
    require(all(row.clock >= 1 for row in target), "noncontracting target")
    last = target[-1]
    largest = (last.completion.numerator - 1) // last.completion.denominator
    events, equations = [], 0
    for candidate in range(source + 1, largest + 1):
        side = trajectory(candidate, horizon)
        event = next((row for row in side if row.clock < 1
                      or row.completion >= last.completion
                      or row.shifted >= last.shifted), None)
        require(event is not None, "unresolved candidate is not a certificate")
        count, exceptions = endpoint_parameters(target, side[:event.time], horizon)
        require(not exceptions, "no nonnegative integral endpoint parameter")
        equations += count
        events.append((candidate - source, event.time, event.clock,
                       event.completion - source, event.shifted - source))
    return events, equations
