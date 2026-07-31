#!/usr/bin/env python3
"""Fresh exact attack on the signed lift.

The third route starts from H_A = c(x-x_A) and transports backwards through
the parity word.  It does not use either forward formula as its constructor.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


def step(x: int, c: int) -> int:
    return (3 * x + c) // 2 if x & 1 else x // 2


def budget(bits: tuple[int, ...]) -> Fraction:
    out = Fraction(0)
    odds = 0
    for j, bit in enumerate(bits):
        if bit:
            odds += 1
        else:
            out += Fraction(1 << j, 3**odds)
    return out


def from_definition(x: int, c: int, word: tuple[int, ...], i: int) -> Fraction:
    a = len(word)
    k = sum(word)
    f = sum(word[:i])
    delta = Fraction((1 << a) - 3**k, 3**k)
    return Fraction(3**f, 1 << i) * (
        c * delta * (x + c) - budget(word[:i])
    )


def from_lift(
    x: int,
    c: int,
    word: tuple[int, ...],
    state: int,
    i: int,
    mutate: bool,
) -> Fraction:
    a = len(word)
    k = sum(word)
    f = sum(word[:i])
    ans = c * (
        Fraction((1 << (a - i)) * (x + c), 3 ** (k - f)) - (state + c)
    )
    return ans + (Fraction(1, 3) if mutate else 0)


def backward_values(
    x: int, c: int, word: tuple[int, ...], endpoint: int
) -> list[Fraction]:
    values = [Fraction(0)] * (len(word) + 1)
    values[-1] = Fraction(c * (x - endpoint))
    for i in range(len(word) - 1, -1, -1):
        values[i] = (
            Fraction(2, 3) * values[i + 1]
            if word[i]
            else 1 + 2 * values[i + 1]
        )
    return values


def starts() -> list[int]:
    values = [(1 << 220) + (i << 12) + i for i in range(256)]
    state = 0xD1B54A32D192ED03
    mask = (1 << 256) - 1
    for _ in range(256):
        state = (
            state * 0x5851F42D4C957F2D + 0x14057B7EF767814F
        ) & mask
        values.append((1 << 255) | state)
    return values


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-lift", action="store_true")
    parser.add_argument("--mutate-state", action="store_true")
    args = parser.parse_args()

    checked = 0
    odd = even = 0
    state_mutated = False
    for c in (-1, 1):
        for x0 in starts():
            states = [x0]
            bits: list[int] = []
            x = x0
            for _ in range(24):
                bits.append(x & 1)
                x = step(x, c)
                states.append(x)
            word = tuple(bits)
            observed_states = list(states)
            if args.mutate_state and not state_mutated:
                observed_states[7] += 1
                state_mutated = True
            reverse = backward_values(x0, c, word, states[-1])
            for i in range(25):
                definition = from_definition(x0, c, word, i)
                lifted = from_lift(
                    x0,
                    c,
                    word,
                    observed_states[i],
                    i,
                    args.mutate_lift,
                )
                if definition != lifted or lifted != reverse[i]:
                    raise AssertionError(
                        f"lift mismatch c={c} x={x0} i={i}: "
                        f"definition={definition}, lift={lifted}, reverse={reverse[i]}"
                    )
                checked += 1
            odd += sum(word)
            even += len(word) - sum(word)

    if not odd or not even:
        raise AssertionError("both branch signs were not exercised")
    print(
        "PASS exact_lift_third_route "
        f"{checked} states on 1024 fresh signed large-orbit words; "
        f"odd={odd}, even={even}"
    )
    print(
        "DISJOINT lift route: backwards from the exact endpoint, versus the "
        "author's two forward residual formulas"
    )


if __name__ == "__main__":
    main()
