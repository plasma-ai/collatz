"""Exact guarded shortcut operations used by the retained witnesses."""

from tools import Checker

CHECKER = Checker(quiet=True)


def check(condition, name):
    if not CHECKER.check(name, bool(condition)):
        raise ValueError(name)


def valuation(n, prime):
    check(n != 0, "valuation has a nonzero argument")
    order = 0
    while n % prime == 0:
        n //= prime
        order += 1
    return order


def shifted_affine(word, multiplier=3, sign=1):
    odds = constant = 0
    for j, letter in enumerate(word):
        check(letter in "EO", "binary word alphabet")
        if letter == "O":
            odds += 1
            constant *= multiplier
        else:
            constant += sign*2**j
    return odds, constant


def physical_affine(word):
    odds = constant = 0
    for j, letter in enumerate(word):
        check(letter in "EO", "physical word alphabet")
        if letter == "O":
            odds += 1
            constant = 3*constant+2**j
    return odds, constant


def formal_shifted_word(a, length, multiplier=3, sign=1):
    word = []
    for _ in range(length):
        letter = "O" if a % 2 == 0 else "E"
        word.append(letter)
        a = (multiplier*a if letter == "O" else a+sign)//2
    return "".join(word)


def exact_support(length, constant, multiplier=3, sign=1):
    check(length >= 0, "decoder length is nonnegative")
    modulus = 2**length
    inverse = pow(multiplier, -1, modulus)
    residue = (-constant) % modulus
    result = {}
    for wanted_odds in range(length+1):
        word = formal_shifted_word(residue, length, multiplier, sign)
        if shifted_affine(word, multiplier, sign) == (wanted_odds, constant):
            result[wanted_odds] = word
        residue = residue*inverse % modulus
    return result


def physical_step(n, multiplier=3, offset=1):
    check(n > 0, "positive native physical input")
    numerator = multiplier*n+offset if n % 2 else n
    check(numerator % 2 == 0, "native step is integral")
    value = numerator//2
    check(value > 0, "positive native physical output")
    return value


def replay(n, word, multiplier=3, offset=1):
    check(n > 0, "positive replay input")
    states = [n]
    for letter in word:
        check(letter in "EO", "replay word alphabet")
        check((n % 2 == 1) == (letter == "O"), "full native binary guard")
        n = physical_step(n, multiplier, offset)
        states.append(n)
    return states


def actual_word(n, length, multiplier=3, offset=1):
    word = []
    states = [n]
    for _ in range(length):
        word.append("O" if n % 2 else "E")
        n = physical_step(n, multiplier, offset)
        states.append(n)
    return "".join(word), states


def canonical_endpoint(rank):
    check(rank > 0 and rank % 2 == 0 and rank % 3 != 0,
          "positive canonical source rank")
    reserve = valuation(rank, 2)
    unit = rank//2**reserve
    endpoint = 3**reserve*unit
    check(replay(rank-1, "O"*reserve)[-1] == endpoint-1,
          "literal canonical source to endpoint")
    return endpoint


def incoming_fiber_rank(shift):
    check(shift > 1, "positive shifted physical state")
    if shift % 2 and shift % 3:
        return None
    reserve = valuation(shift, 3)
    rank = 2**reserve*shift//3**reserve
    check(rank % 2 == 0 and rank % 3 != 0, "incoming rank is canonical")
    check(replay(rank-1, "O"*reserve)[-1] == shift-1,
          "incoming canonical source meets the current state")
    return rank


def odd_head_rank(n):
    check(n > 0, "positive odd-head normalization input")
    halves = valuation(n, 2)
    head = n//2**halves
    shift = head+1
    reserve = valuation(shift, 3)
    rank = 2**reserve*shift//3**reserve
    check(replay(n, "E"*halves)[-1] == head,
          "normalizing halvings are literal")
    check(replay(rank-1, "O"*reserve)[-1] == head,
          "normalized canonical source meets its odd head")
    return rank, halves, head, reserve
