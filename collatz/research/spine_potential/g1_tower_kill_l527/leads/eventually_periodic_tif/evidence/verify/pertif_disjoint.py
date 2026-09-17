#!/usr/bin/env python3
"""Independent exact-rational reproduction of the pinned PERTIF package.

The author uses cylinder carries and 2-adic residue comparisons.  This leg
instead composes shortcut branches as affine maps over ``Fraction``, constructs
prefixes by inverse branches, and detects the -19/11 orbit with Brent's
algorithm.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path


def parity(value: Fraction) -> int:
    if value.denominator % 2 != 1:
        raise ArithmeticError("parity requested with an even denominator")
    return value.numerator & 1


def shortcut(value: Fraction) -> Fraction:
    if parity(value):
        return (3 * value + 1) / 2
    return value / 2


def affine_word(bits: tuple[int, ...]) -> tuple[Fraction, Fraction]:
    """Return (a,b) for the branch composition x |-> a*x+b."""
    a, b = Fraction(1), Fraction(0)
    for bit in bits:
        if bit == 0:
            a, b = a / 2, b / 2
        elif bit == 1:
            a, b = 3 * a / 2, (3 * b + 1) / 2
        else:
            raise ValueError("bits must be zero or one")
    return a, b


def brent_cycle(x0: Fraction, cap: int = 1000) -> tuple[int, int]:
    """Return (mu, lambda), raising rather than certifying on cap exhaustion."""
    power = lam = 1
    tortoise = x0
    hare = shortcut(x0)
    steps = 1
    while tortoise != hare:
        if steps >= cap:
            raise RuntimeError("Brent cap exhausted")
        if power == lam:
            tortoise = hare
            power *= 2
            lam = 0
        hare = shortcut(hare)
        lam += 1
        steps += 1

    tortoise = hare = x0
    for _ in range(lam):
        hare = shortcut(hare)
    mu = 0
    while tortoise != hare:
        if steps >= cap:
            raise RuntimeError("Brent cap exhausted while locating cycle")
        tortoise = shortcut(tortoise)
        hare = shortcut(hare)
        mu += 1
        steps += 1
    return mu, lam


def inverse_prefix(prefix: tuple[int, ...], tail: Fraction) -> Fraction:
    value = tail
    for bit in reversed(prefix):
        value = 2 * value if bit == 0 else (2 * value - 1) / 3
    return value


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=Path(__file__).resolve().parent / "output")
    parser.add_argument("--expect-period", type=int, default=4)
    args = parser.parse_args()

    failures: list[str] = []

    def check(label: str, condition: bool, detail: str) -> None:
        print(("PASS " if condition else "FAIL ") + label + " :: " + detail)
        if not condition:
            failures.append(label)

    word = (1, 1, 1, 0)
    multiplier, offset = affine_word(word)
    fixed = offset / (1 - multiplier)
    check(
        "B1 affine fixed-point derivation of the 1110 witness",
        (multiplier, offset, fixed)
        == (Fraction(27, 16), Fraction(19, 16), Fraction(-19, 11)),
        f"map(x)={multiplier}*x+{offset}; fixed={fixed}",
    )

    mu, period = brent_cycle(fixed)
    states: list[Fraction] = []
    bits: list[int] = []
    value = fixed
    for _ in range(period):
        states.append(value)
        bits.append(parity(value))
        value = shortcut(value)
    check(
        "B2 Brent detection and forward-orbit word",
        mu == 0 and period == args.expect_period and tuple(bits) == word and value == fixed,
        f"mu={mu}, period={period}, expected_period={args.expect_period}, bits={bits}",
    )
    check(
        "B3 exact witness states, divergent multiplier, and nontermination sign",
        states
        == [
            Fraction(-19, 11),
            Fraction(-23, 11),
            Fraction(-29, 11),
            Fraction(-38, 11),
        ]
        and multiplier > 1
        and fixed < 0,
        f"states={[str(x) for x in states]}, multiplier={multiplier}, fixed={fixed}<0",
    )

    # Exhaust all nonzero binary blocks through length eight.  This is finite
    # evidence for the general affine derivation, not a uniformity claim.
    total = divergent = contracting = bad = 0
    for p in range(1, 9):
        for mask in range(1, 1 << p):
            block = tuple((mask >> i) & 1 for i in range(p))
            a, b = affine_word(block)
            point = b / (1 - a)
            image = point
            observed: list[int] = []
            for _ in range(p):
                observed.append(parity(image))
                image = shortcut(image)
            total += 1
            divergent += a > 1
            contracting += a < 1
            if tuple(observed) != block or image != point:
                bad += 1
            if a > 1 and not point < 0:
                bad += 1
            if a < 1 and not point > 0:
                bad += 1
    check(
        "B4 finite affine-composition cross-check",
        total == 502 and divergent + contracting == total and bad == 0,
        f"blocks={total}, divergent={divergent}, contracting={contracting}, bad={bad}",
    )

    prefixes = (
        (),
        (0,),
        (1,),
        (1, 0, 1, 1),
        (0, 1, 0, 1, 1, 0, 1),
    )
    prefix_bad = 0
    values: list[str] = []
    for prefix in prefixes:
        seed = inverse_prefix(prefix, fixed)
        value = seed
        observed: list[int] = []
        for _ in prefix:
            observed.append(parity(value))
            value = shortcut(value)
        if tuple(observed) != prefix or value != fixed or not seed < 0:
            prefix_bad += 1
        values.append(str(seed))
    check(
        "B5 inverse-branch eventually-periodic construction",
        prefix_bad == 0,
        f"prefixes={len(prefixes)}, negative_seeds={values}, bad={prefix_bad}",
    )

    summary = (f"CHECKS=5 FAILURES={len(failures)}\n"
               + "RESULT " + ("PASS" if not failures else "FAIL") + "\n")
    print(summary, end="")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / "result.txt"
    target.write_text(summary)
    if target.read_text() != summary:
        print("FAIL output read-back")
        return 1
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
