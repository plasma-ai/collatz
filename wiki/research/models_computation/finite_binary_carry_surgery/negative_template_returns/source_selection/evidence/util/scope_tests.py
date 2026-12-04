"""Exact guard failures inside the negative-core range and winding scope."""

import itertools
import json
from fractions import Fraction

from util.checks import require, save
from util.commuting_odd_test import check
from util.paired_word_test import parse


def cycle(start, q=1, base=3):
    x = Fraction(start)
    values, word = ([], [])
    for _ in range(1000):
        require(x.denominator % 2, "x.denominator % 2")
        bit = x.numerator % 2
        values.append(x)
        word.append(bit)
        x = (base * x + q) / 2 if bit else x / 2
        if x == start:
            return (word, values)
    raise AssertionError("control did not close")


def fits(word, copies, j):
    w = word * copies
    n = len(w)
    if n <= 2 * j or (n - 2 * j) % 2:
        return False
    p = (n - 2 * j) // 2
    return parse(w[:p], w[p : 2 * p], j) is not None


def main():
    j2 = check([1] * 6, j=2)
    five = check([1, 0, 1], base=5)
    require(
        j2["negative_cores"] and j2["remaining_divisor"] == 5,
        "j2['negative_cores'] and j2['remaining_divisor'] == 5",
    )
    require(
        five["negative_cores"] and five["remaining_divisor"] == 3,
        "five['negative_cores'] and five['remaining_divisor'] == 3",
    )
    tested = 0
    for n in range(1, 11):
        for bits in itertools.product((0, 1), repeat=n):
            word = list(bits)
            for copies in (2, 4):
                for j in (1, 3):
                    require(not fits(word, copies, j), "not fits(word, copies, j)")
                    tested += 1
    native = []
    for start, q, base in (
        (5, -1, 3),
        (17, -1, 3),
        (13, 1, 5),
        (17, 1, 5),
        (Fraction(19, 5), 1, 3),
        (Fraction(5, 7), 1, 3),
        (1, 1, 3),
    ):
        word, values = cycle(start, q, base)
        candidates = []
        for copies in range(1, 9):
            for j in (1, 3):
                for phase in range(len(word)):
                    rotated = word[phase:] + word[:phase]
                    if fits(rotated, copies, j):
                        candidates.append((copies, j, phase))
        native.append(
            {
                "start": str(start),
                "offset": q,
                "base": base,
                "primitive_period": len(word),
                "word": "".join(map(str, word)),
                "grammar_matches_before_multiplier_and_suffix_guards": candidates,
            }
        )
    out = {
        "negative_j2_guard_failure": j2,
        "negative_base5_guard_failure": five,
        "even_winding_binary_checks": tested,
        "native_and_rational_controls": native,
    }
    save("scope_tests.json", json.dumps(out, indent=2) + "\n")
