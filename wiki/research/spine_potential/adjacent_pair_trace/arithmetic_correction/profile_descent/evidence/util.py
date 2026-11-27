"""Exact finite arithmetic used by the profile and filter evidence."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations


def require(ok, message):
    """Fail an obligation even when Python assertions are disabled."""
    if not ok:
        raise ValueError(message)


def affine(word):
    odds = carry = 0
    for time, bit in enumerate(word):
        if bit == "1":
            odds += 1
            carry = 3 * carry + 2**time
        else:
            require(bit == "0", "nonbinary word")
    return len(word), odds, carry


def walk(source, word):
    value = source
    for bit in word:
        require(value > 0 and value % 2 == int(bit), "literal positive parity")
        value = (3 * value + 1) // 2 if value % 2 else value // 2
    return value


def cylinder(word):
    length, odds, carry = affine(word)
    modulus = 2**length
    return (-carry * pow(3**odds, -1, modulus)) % modulus, modulus


@lru_cache(None)
def deposits(length, odds):
    require(0 <= odds <= length, "word counts")
    result = {}
    for positions in combinations(range(length), odds):
        word = ["0"] * length
        for position in positions:
            word[position] = "1"
        word = "".join(word)
        carry = affine(word)[2]
        require(carry not in result, "distinct equal-count deposits")
        result[carry] = word
    return result


def evaluate(coefficients, value):
    result = Q(0)
    for coefficient in reversed(coefficients):
        result = value * result + coefficient
    return result
