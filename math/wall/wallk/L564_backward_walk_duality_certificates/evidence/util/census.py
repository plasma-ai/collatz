#!/usr/bin/env python3
"""Exact backward-walk census over binary exponent words.

The end class is rebuilt from its stated rule, the walk bijection is verified
by brute force over every residue, and a depth-first threshold-pruned census
then runs deep enough to settle:

* off the two stems, does ``rep_{3^tau}(gamma_w) > 10^9`` hold for every
  ``tau >= 55``, and what is the exact least depth from which it holds;
* the exact per-depth minima -- parity-blind, least-positive-odd, and
  least-positive-odd restricted to prefix-drift-subcritical ``c_0 = 2``
  words -- with printed word witnesses.

Every arithmetic step is exact integer arithmetic.  A minimum is reported as
CERTIFIED only when its value is at or below the pruning threshold, because a
pruned subtree can only hold larger representatives.

Usage::

    census.py --threshold 1000000000 --depth 62
"""

from __future__ import annotations

import argparse
import itertools
import sys
from typing import Iterator

CHECKS = 0


def require(condition: bool, message: object = "") -> None:
    """Count an exact assertion; abort loudly on failure."""

    global CHECKS
    if not condition:
        raise SystemExit(f"CHECK FAILED: {message!r}")
    CHECKS += 1


def carry_and_budget(word: tuple[int, ...]) -> tuple[int, int]:
    """Return ``(c_w, A)`` from the stated rule, summand by summand."""

    tau = len(word)
    budget = 0
    prefix_budgets = []
    for letter in word:
        prefix_budgets.append(budget)
        budget += letter
    carry = sum(3 ** (tau - i) * (1 << prefix_budgets[i - 1]) for i in range(1, tau + 1))
    return carry, budget


def gamma_direct(word: tuple[int, ...]) -> int:
    """``rep_{3^tau}(c_w 2^{-A})`` straight from the definition."""

    carry, budget = carry_and_budget(word)
    modulus = 3 ** len(word)
    return carry * pow(2, -budget, modulus) % modulus


def walk_letters(residue: int, depth: int) -> tuple[int, ...] | None:
    """Read the backward walk from ``residue`` modulo ``3^depth``.

    Returns the orbit-order word when the walk survives ``depth`` steps, and
    ``None`` when it hits a multiple of three first.  This is the inverse
    direction of ``gamma_direct`` and is implemented from (21) alone.
    """

    current = residue % 3**depth
    read: list[int] = []
    for level in range(depth, 0, -1):
        digit = current % 3
        if digit == 0:
            return None
        letter = 2 if digit == 1 else 1
        numerator = (1 << letter) * current - 1
        require(numerator % 3 == 0, ("walk divisibility", level, current, letter))
        current = (numerator // 3) % 3 ** (level - 1)
        read.append(letter)
    return tuple(reversed(read))


def check_definitional_layer(depth_max: int) -> None:
    """Cross-check the fast census recursion and the walk bijection."""

    modulus_cap = 3 ** (depth_max + 1)
    inverse_two = pow(2, -1, modulus_cap)

    # The census recursion, stated and checked against the direct definition:
    #   g_{as} = g_s + 3^{|s|} * 2^{-A_{as}}   (mod 3^{depth_max+1}),
    # where g_w is the full-precision lift of c_w 2^{-A}.
    for tau in range(1, depth_max + 1):
        for word in itertools.product((1, 2), repeat=tau):
            lift = 0
            budget = 0
            for position, letter in enumerate(reversed(word)):
                budget += letter
                lift = (lift + 3**position * pow(inverse_two, budget, modulus_cap)) % modulus_cap
            require(
                lift % 3**tau == gamma_direct(word),
                ("recursion vs definition", word, lift % 3**tau, gamma_direct(word)),
            )

    # The bijection: alive classes modulo 3^tau are exactly the gamma_w.
    for tau in range(1, depth_max + 1):
        alive = 0
        for residue in range(3**tau):
            read = walk_letters(residue, tau)
            if read is None:
                continue
            alive += 1
            require(
                gamma_direct(read) == residue,
                ("walk inverse", tau, residue, read),
            )
        require(alive == 1 << tau, ("alive count", tau, alive, 1 << tau))
    print(
        f"definitional layer: census recursion equals the direct rule and the "
        f"walk bijection is exhaustive on all residues for tau <= {depth_max}"
    )


def stem_masks(depth: int) -> tuple[int, int]:
    """Bit masks of the two stems ``2^depth`` and ``2^(depth-1)1``."""

    return (1 << depth) - 1, (1 << (depth - 1)) - 1


def word_from_mask(mask: int, depth: int) -> tuple[int, ...]:
    """Decode the orbit-order word; bit ``i`` holds ``a_(i+1) - 1``."""

    return tuple(((mask >> i) & 1) + 1 for i in range(depth))


def word_display(mask: int, depth: int) -> str:
    """Compact display, contracting a run of leading twos."""

    word = word_from_mask(mask, depth)
    if all(letter == 2 for letter in word):
        return f"2^{depth}"
    twos = 0
    while twos < depth and word[twos] == 2:
        twos += 1
    tail = "".join(str(letter) for letter in word[twos:])
    return f"2^{twos}.{tail}" if twos > 1 else "".join(str(letter) for letter in word)


def is_subcritical(mask: int, depth: int, constant: int = 2) -> bool:
    """Decide ``A_i <= i log2(3) + c_0`` exactly, as ``2^A_i <= 2^c_0 3^i``."""

    budget = 0
    for index in range(1, depth + 1):
        budget += ((mask >> (index - 1)) & 1) + 1
        if (1 << budget) > (1 << constant) * 3**index:
            return False
    return True


def census(threshold: int, depth_max: int) -> None:
    """Depth-first threshold-pruned census with exact running minima."""

    powers_three = [3**d for d in range(depth_max + 2)]
    modulus = powers_three[depth_max + 1]
    inverse_two = pow(2, -1, modulus)
    inverse_powers = [1] * (2 * depth_max + 2)
    for index in range(1, len(inverse_powers)):
        inverse_powers[index] = inverse_powers[index - 1] * inverse_two % modulus

    Record = tuple[int, int] | None
    retained = [0] * (depth_max + 1)
    best_all: list[Record] = [None] * (depth_max + 1)
    best_off: list[Record] = [None] * (depth_max + 1)
    best_odd: list[Record] = [None] * (depth_max + 1)
    best_sub: list[Record] = [None] * (depth_max + 1)

    stack: list[tuple[int, int, int, int]] = [(0, 0, 0, 0)]
    while stack:
        depth, lift, budget, mask = stack.pop()
        if depth == depth_max:
            continue
        parent_rep = lift % powers_three[depth]
        for letter in (1, 2):
            child_budget = budget + letter
            child_lift = (
                lift + powers_three[depth] * inverse_powers[child_budget]
            ) % modulus
            child_depth = depth + 1
            rep = child_lift % powers_three[child_depth]
            require(rep % 3 != 0, ("end class is a unit", child_depth, rep))
            require(
                rep % powers_three[depth] == parent_rep,
                ("suffix pin", child_depth, rep, parent_rep),
            )
            require(rep >= parent_rep, ("left-extension monotonicity", child_depth))
            if rep > threshold:
                continue
            child_mask = (mask << 1) | (letter - 1)
            retained[child_depth] += 1
            if best_all[child_depth] is None or rep < best_all[child_depth][0]:
                best_all[child_depth] = (rep, child_mask)
            all_twos, twos_then_one = stem_masks(child_depth)
            on_stem = child_mask in (all_twos, twos_then_one)
            if on_stem:
                expected = 1 if child_mask == all_twos else 2
                require(
                    rep == expected,
                    ("stem representative", child_depth, child_mask, rep, expected),
                )
            else:
                if best_off[child_depth] is None or rep < best_off[child_depth][0]:
                    best_off[child_depth] = (rep, child_mask)
                odd_rep = rep if rep % 2 else rep + powers_three[child_depth]
                if best_odd[child_depth] is None or odd_rep < best_odd[child_depth][0]:
                    best_odd[child_depth] = (odd_rep, child_mask)
                if (
                    best_sub[child_depth] is None or odd_rep < best_sub[child_depth][0]
                ) and is_subcritical(child_mask, child_depth):
                    best_sub[child_depth] = (odd_rep, child_mask)
            stack.append((child_depth, child_lift, child_budget, child_mask))

    def render(entry: tuple[int, int] | None, depth: int) -> str:
        if entry is None:
            return f">{threshold}"
        value, mask = entry
        if value > threshold:
            return f">{threshold}"
        return f"{value} [{word_display(mask, depth)}]"

    print(
        f"\ncensus: Y={threshold}, depth<={depth_max}; retained counts, exact "
        "minima, and word witnesses"
    )
    print(
        f"{'tau':>4} {'retained':>10} {'min(all)':>9}  "
        f"{'min off-stem':<26} {'min odd off-stem':<28} "
        f"{'min odd off-stem subcrit c0=2':<30}"
    )
    last_off = 0
    for depth in range(1, depth_max + 1):
        if best_off[depth] is not None:
            last_off = depth
        minimum_all = best_all[depth][0] if best_all[depth] else None
        print(
            f"{depth:>4} {retained[depth]:>10} "
            f"{minimum_all if minimum_all is not None else '-':>9}  "
            f"{render(best_off[depth], depth):<26} "
            f"{render(best_odd[depth], depth):<28} "
            f"{render(best_sub[depth], depth):<30}"
        )

    print(
        f"\nleast depth from which every off-stem class exceeds Y={threshold}: "
        f"{last_off + 1}"
    )
    print(
        "  (equivalently: the deepest off-stem word with representative <= Y "
        f"sits at tau={last_off})"
    )
    for depth in (55, depth_max):
        if depth <= depth_max:
            off = best_off[depth]
            verdict = "only the two stems" if off is None else f"off-stem survivor {off}"
            print(f"  tau={depth}: retained={retained[depth]}, {verdict}")
    certified = [d for d in range(1, depth_max + 1)
                 if best_odd[d] is not None and best_odd[d][0] <= threshold]
    print(
        f"  least-positive-odd off-stem minima CERTIFIED (value <= Y) for "
        f"tau in 1..{max(certified) if certified else 0}"
        + (" with no gaps" if certified == list(range(min(certified), max(certified) + 1))
           else f"; certified set {certified}")
    )
    print(f"\n[PASS] {CHECKS} exact assertions")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threshold", type=int, default=10**9)
    parser.add_argument("--depth", type=int, default=62)
    parser.add_argument("--cross-check-depth", type=int, default=9)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    check_definitional_layer(args.cross_check_depth)
    census(args.threshold, args.depth)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
