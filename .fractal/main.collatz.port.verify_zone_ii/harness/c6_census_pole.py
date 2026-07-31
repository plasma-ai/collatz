#!/usr/bin/env python3
"""C6: census completeness and the exact 2^370 pole certificate."""

from __future__ import annotations

from c2_s1 import EXPECTED, inverse_reproduction
from common import conductor, format_result


def run() -> list[str]:
    d = conductor(3)
    route = inverse_reproduction()
    assert set(route) == set(EXPECTED) and len(route) == 14
    pole = pow(2, 370, d)
    assert pole == 13
    assert pow(2, 371, d) != 13
    assert route[1] == (370, 0, "I")
    assert route[35] == (963, 12, "I")
    return [
        format_result(
            "C6",
            "CORROBORATED",
            "base census completeness below 7153/64",
            "the inverse-doubling period closes after 1705 distinct values and "
            "contains exactly the card's 14 odd strict-threshold values",
            "an expected fifteenth value, a missing listed value, or replacing "
            "64*x<D by a mutated threshold fails the exact-set assertion",
        ),
        format_result(
            "C6",
            "CORROBORATED",
            "2^370 is congruent to 13 modulo 7153",
            f"exact modular exponentiation returns {pole}; the inverse stream "
            "places value 1 at doubling offset 370 and value 35 at distance 12",
            "exponent 371 returns a residue unequal to 13",
        ),
    ]


if __name__ == "__main__":
    for line in run():
        print(line)
