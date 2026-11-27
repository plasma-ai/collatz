"""Exact shifted-word arithmetic and explicit author-evidence obligations."""

from fractions import Fraction

from tools import Checker

CHECKER = Checker(quiet=True)


def need(condition, label, detail=""):
    if not CHECKER.check(label, bool(condition), str(detail)):
        raise ValueError(f"{label}: {detail}")


def valuation(n, prime):
    need(isinstance(n, int) and n != 0, "nonzero integer valuation")
    n = abs(n)
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def affine(word, multiplier=3, sign=1):
    odds = constant = 0
    for j, letter in enumerate(word):
        need(letter in "EO", "word alphabet")
        if letter == "O":
            odds += 1
            constant *= multiplier
        else:
            constant += sign * 2**j
    return len(word), odds, constant


def gadget(evens, odds):
    return ("O" + "E" * evens + "O" * odds + "EE",
            "EO" + "E" * (evens - 1) + "O" * odds + "EO")


def canonical(shift, prime=3):
    reserve = valuation(shift, prime)
    return 2**reserve * (shift // prime**reserve)


def endpoint(rank):
    reserve = valuation(rank, 2)
    return 3**reserve * (rank // 2**reserve)


def replay(start, word, multiplier=3, sign=1, modulus=1, product_check=False):
    values = [start]
    value = start
    product = Fraction(1)
    odds = constant = 0
    for j, letter in enumerate(word):
        need(isinstance(value, int), "integral native word state")
        need((value % 2 == 0) == (letter == "O"), "native parity guard")
        if letter == "O":
            value = multiplier * value // 2
            odds += 1
            constant *= multiplier
        else:
            if product_check:
                product *= Fraction(value + 1, value)
            value = (value + sign) // 2
            constant += sign * 2**j
        need(value >= (0 if sign == -1 else 2), "native positive physical domain")
        need(modulus == 1 or value % modulus == 1, "native shifted residue lattice")
        if product_check:
            need(multiplier == 3 and sign == 1, "positive product system")
            need(product == 1 + Fraction(constant, 3**odds * start),
                 "exact positive offset product")
        values.append(value)
    return values


def native_word(start, length, multiplier=3, sign=1):
    value = start
    letters = []
    for _ in range(length):
        letter = "O" if value % 2 == 0 else "E"
        letters.append(letter)
        value = (multiplier * value if letter == "O" else value + sign) // 2
    return "".join(letters)


def capture(rank, actual, alternate):
    length, odds, constant = affine(actual)
    other_length, other_odds, other_constant = affine(alternate)
    need(length == other_length, "equal meeting clocks")
    numerator = 3**odds * endpoint(rank) + constant - other_constant
    denominator = 3**other_odds
    if numerator <= 0 or numerator % denominator:
        return None
    shift = numerator // denominator
    if shift % 2 == 0 or shift % 3:
        return None
    target = replay(endpoint(rank), actual)[-1]
    need(replay(shift, alternate)[-1] == target, "literal alternate merger")
    return canonical(shift), shift


def guarded_unit(reserve, word, lower=0):
    length, odds, constant = affine(word)
    modulus = 2**length
    unit = (-constant * pow(3**(reserve + odds), -1, modulus)) % modulus
    while unit <= 0 or unit % 3 == 0 or unit <= lower:
        unit += modulus
    return unit


def rational_entry(unit, reserve):
    numerator = unit
    value = Fraction(unit, 3**reserve)
    letters = []
    for k in range(reserve, 0, -1):
        power = 3**k
        evens = valuation(numerator - power, 2)
        for _ in range(evens):
            need(value.numerator % 2 == 1, "rational E guard")
            value = (value + 1) / 2
            letters.append("E")
        need(value.numerator % 2 == 0, "rational O guard")
        value = 3 * value / 2
        letters.append("O")
        numerator = (power + (numerator - power) // 2**evens) // 2
        need(value == Fraction(numerator, 3**(k - 1)), "denominator recurrence")
        need(numerator > 0 and numerator % 3 != 0, "positive reduced numerator")
    need(value.denominator == 1, "finite positive integer entry")
    return numerator, "".join(letters)
