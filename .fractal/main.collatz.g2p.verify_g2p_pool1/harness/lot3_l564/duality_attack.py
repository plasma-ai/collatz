#!/usr/bin/env python3
"""Independent walk-side attack on L564 clauses (1) and (2).

This verifier leg deliberately does not import the frozen author modules.  It
enumerates residue classes first, applies the stated backward walk, and only
then compares the survivors with end classes rebuilt from the carry definition.
All arithmetic is exact Python integer arithmetic.
"""

from __future__ import annotations

import argparse
import itertools


CHECKS = 0


def require(condition: bool, message: object) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def gamma(word: tuple[int, ...], *, carry_delta: int = 0) -> int:
    """Least nonnegative residue of c_w 2^(-A) modulo 3^tau."""

    tau = len(word)
    modulus = 3**tau
    budget = 0
    carry = 0
    for index, letter in enumerate(word):
        carry += 3 ** (tau - 1 - index) * 2**budget
        budget += letter
    return (carry + carry_delta) * pow(2, -budget, modulus) % modulus


def walk(
    residue: int, depth: int, *, flip_letter_rule: bool = False
) -> tuple[int, ...] | None:
    """Return the orbit-order word read by the class, or None on death."""

    current = residue % (3**depth)
    read_order: list[int] = []
    for level in range(depth, 0, -1):
        digit = current % 3
        if digit == 0:
            return None
        if flip_letter_rule:
            letter = 1 if digit == 1 else 2
        else:
            letter = 2 if digit == 1 else 1
        numerator = 2**letter * current - 1
        if numerator % 3:
            return None
        current = (numerator // 3) % (3 ** (level - 1))
        read_order.append(letter)
    return tuple(reversed(read_order))


def run(depth_max: int) -> None:
    require(depth_max >= 2, ("depth must include a lift boundary", depth_max))
    residue_visits = 0
    word_visits = 0
    lift_visits = 0

    for tau in range(1, depth_max + 1):
        modulus = 3**tau
        survivors: dict[int, tuple[int, ...]] = {}
        for residue in range(modulus):
            word = walk(residue, tau)
            residue_visits += 1
            if word is not None:
                survivors[residue] = word

        words = list(itertools.product((1, 2), repeat=tau))
        image: dict[int, tuple[int, ...]] = {}
        for word in words:
            residue = gamma(word)
            word_visits += 1
            require(residue != 0, ("gamma unit", tau, word))
            require(residue not in image, ("gamma collision", tau, word, image.get(residue)))
            image[residue] = word
            require(walk(residue, tau) == word, ("reverse walk", tau, word, residue))

            if tau > 1:
                suffix = word[1:]
                suffix_modulus = 3 ** (tau - 1)
                suffix_rep = gamma(suffix)
                require(
                    residue % suffix_modulus == suffix_rep,
                    ("left-extension pin", word, residue, suffix_rep),
                )
                require(
                    residue >= suffix_rep,
                    ("representative monotonicity", word, residue, suffix_rep),
                )

        require(survivors == image, ("survivor/image mismatch", tau))
        require(len(survivors) == 2**tau, ("survivor count", tau, len(survivors)))

        if tau < depth_max:
            next_modulus = 3 ** (tau + 1)
            for residue, suffix in survivors.items():
                alive_lifts: dict[int, tuple[int, ...]] = {}
                for digit in range(3):
                    lift = residue + digit * modulus
                    lifted_word = walk(lift, tau + 1)
                    lift_visits += 1
                    if lifted_word is not None:
                        alive_lifts[lift] = lifted_word
                require(
                    len(alive_lifts) == 2,
                    ("three-lift death count", tau, residue, alive_lifts),
                )
                require(
                    set(alive_lifts.values()) == {(1,) + suffix, (2,) + suffix},
                    ("left extensions", tau, residue, suffix, alive_lifts),
                )
                require(
                    all(0 < lift < next_modulus for lift in alive_lifts),
                    ("lift representative range", tau, residue),
                )

    # Mutation controls: each intentionally wrong primitive must be observed.
    base_word = (2,)
    base_residue = gamma(base_word)
    flipped = walk(base_residue, 1, flip_letter_rule=True)
    require(flipped != base_word, ("mutation escaped: flipped e(z)", flipped))
    print(
        "mutation detected: flipped e(z) reads "
        f"{flipped} instead of {base_word} at residue {base_residue} mod 3"
    )

    corrupt = gamma((1, 2), carry_delta=1)
    require(
        walk(corrupt, 2) != (1, 2),
        ("mutation escaped: carry + 1", corrupt),
    )
    print(
        "mutation detected: adding one to c_w breaks gamma/walk at word 12 "
        f"(corrupt residue {corrupt} mod 9)"
    )

    print(
        f"[PASS] residue-first walk census through tau={depth_max}: "
        f"{residue_visits} residue visits"
    )
    print(
        f"[PASS] direct carry image through tau={depth_max}: "
        f"{word_visits} word visits; survivor sets identical"
    )
    print(
        f"[PASS] pin, representative monotonicity, and three-lift law: "
        f"{lift_visits} lifts inspected"
    )
    print(f"[PASS] {CHECKS} exact assertions")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth", type=int, required=True)
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args().depth)
