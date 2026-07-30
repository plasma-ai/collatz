#!/usr/bin/env python3
"""Definition-only attack on L564 stems, cutoff constants, and witnesses."""

from __future__ import annotations

import argparse
import itertools


CHECKS = 0
OPTIMAL_WORD = "122112112112211112221211212211112122112121212212111122"


def require(condition: bool, message: object) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def carry(word: tuple[int, ...]) -> int:
    tau = len(word)
    budget = 0
    total = 0
    for index, letter in enumerate(word):
        total += 3 ** (tau - 1 - index) * 2**budget
        budget += letter
    return total


def gamma(word: tuple[int, ...]) -> int:
    budget = sum(word)
    modulus = 3 ** len(word)
    return carry(word) * pow(2, -budget, modulus) % modulus


def run(max_depth: int) -> None:
    require(max_depth >= 56, ("max depth", max_depth))
    for tau in range(1, max_depth + 1):
        stem_one = (2,) * tau
        stem_two = (2,) * (tau - 1) + (1,)
        closed_carry = 4**tau - 3**tau
        require(carry(stem_one) == closed_carry, ("carry stem one", tau))
        require(carry(stem_two) == closed_carry, ("carry stem two", tau))
        require(gamma(stem_one) == 1, ("gamma stem one", tau))
        require(gamma(stem_two) == 2, ("gamma stem two", tau))
        require(
            gamma((1,) + stem_one) == 1 + 3**tau,
            ("off-stem child one", tau),
        )
        require(
            gamma((1,) + stem_two) == 2 + 2 * 3**tau,
            ("off-stem child two", tau),
        )

    witness = tuple(map(int, OPTIMAL_WORD))
    require(len(witness) == 54, ("optimal witness length", len(witness)))
    require(set(witness) == {1, 2}, ("optimal witness alphabet", set(witness)))
    require(witness not in ((2,) * 54, (2,) * 53 + (1,)), "witness is a stem")
    witness_rep = gamma(witness)
    require(witness_rep == 971_546_410, ("optimal witness rep", witness_rep))
    require(witness_rep < 10**9, ("optimal witness threshold", witness_rep))

    threshold = 5_000_000_000
    least_depth = next(
        d
        for d in itertools.count()
        if 1 + 3**d > threshold and 2 + 2 * 3**d > threshold
    )
    require(least_depth == 21, ("least induction depth", least_depth))
    require(3**19 == 1_162_261_467, ("3^19 value", 3**19))
    require(3**19 < threshold, ("frozen proof inequality is false", 3**19))
    require(3**21 > threshold, ("corrected sufficient power", 3**21))

    mutated = gamma((1,) + (2,) * 3)
    require(mutated != 1 + 3**3 + 1, ("mutation escaped: closed form +1", mutated))
    print(
        "mutation detected: changing rep(1.2^3) from 28 to 29 disagrees "
        f"with direct gamma={mutated}"
    )
    flipped = (2,) + witness[1:]
    flipped_rep = gamma(flipped)
    require(
        flipped_rep != 971_546_410,
        ("mutation escaped: witness first letter", flipped_rep),
    )
    print(
        "mutation detected: flipping the tau=54 witness's first letter "
        f"changes its representative to {flipped_rep}"
    )

    print(
        f"[PASS] both stem carries/classes and both off-stem child forms "
        f"rebuilt from definitions for every 1<=tau<={max_depth}"
    )
    print(
        f"[PASS] tau=54 witness has rep={witness_rep}; "
        "length, alphabet, and off-stem status checked"
    )
    print(
        "[FINDING] frozen proof says 3^19=1162261467 > 5000000000; "
        "the inequality is reversed"
    )
    print(
        f"[PASS] the induction conclusion is repairable: the least d for "
        f"both off-stem formulas to exceed Y is {least_depth}, and d>=55"
    )
    print(f"[PASS] {CHECKS} exact assertions")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-depth", type=int, required=True)
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args().max_depth)
