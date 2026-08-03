#!/usr/bin/env python3
"""Exact boundary probe on the required saturation skeletons.

This is not evidence for an eventual classification.  It independently checks
the finite cylinder identity and every complete-block local telescope used by
L602 on the explicit large-N seeds 2^N-1, 2^N-3, and 2^N-5.
"""

from __future__ import annotations

from fractions import Fraction


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_prefix(seed: int, steps: int) -> tuple[list[int], list[int]]:
    x = seed
    parity: list[int] = []
    values = [x]
    for _ in range(steps):
        parity.append(x & 1)
        x = shortcut(x)
        values.append(x)
    return parity, values


def complete_blocks(parity: list[int]) -> list[tuple[int, int, int]]:
    """Return (start,d,g) blocks wholly contained in the prefix."""

    out: list[tuple[int, int, int]] = []
    i = 0
    while i < len(parity):
        while i < len(parity) and parity[i] == 0:
            i += 1
        if i == len(parity):
            break
        start = i
        while i < len(parity) and parity[i] == 1:
            i += 1
        d = i - start
        gap_start = i
        while i < len(parity) and parity[i] == 0:
            i += 1
        if i == len(parity):
            break
        out.append((start, d, i - gap_start))
    return out


def check_seed(seed: int, steps: int) -> tuple[int, int]:
    parity, values = parity_prefix(seed, steps)

    # Cylinder identity, recomputed from its recurrence at every prefix.
    carry = 0
    ones = 0
    for k, bit in enumerate(parity):
        assert (1 << k) * values[k] == 3**ones * seed + carry
        carry = 3**bit * carry + bit * (1 << k)
        ones += bit
    assert (1 << steps) * values[steps] == 3**ones * seed + carry

    blocks = complete_blocks(parity)
    wrong_formula_fired = 0
    prefix_ones = [0]
    for bit in parity:
        prefix_ones.append(prefix_ones[-1] + bit)

    for start, d, _g in blocks:
        w_before = prefix_ones[start]
        zeros_before = start - w_before
        w_after = w_before + d
        local_series = sum(
            (Fraction(2**k, 3 ** prefix_ones[k + 1])
             for k in range(start, start + d)),
            Fraction(0),
        )
        y = Fraction(2 ** (w_before + zeros_before), 3**w_before)
        x = Fraction(2 ** (w_after + zeros_before), 3**w_after)
        assert local_series == y - x

        wrong = sum(
            (Fraction(2**k, 3 ** prefix_ones[k])
             for k in range(start, start + d)),
            Fraction(0),
        )
        if wrong != y - x:
            wrong_formula_fired += 1

    assert blocks and wrong_formula_fired == len(blocks)
    return len(blocks), wrong_formula_fired


def main() -> int:
    exponent = 64
    steps = 512
    seeds = [2**exponent - delta for delta in (1, 3, 5)]
    print(f"exact integer/Fraction probe: N={exponent}, steps={steps}")
    for delta, seed in zip((1, 3, 5), seeds):
        blocks, fired = check_seed(seed, steps)
        print(
            f"seed=2^{exponent}-{delta}: cylinder prefixes={steps + 1}, "
            f"complete_blocks={blocks}, wrong-exponent controls={fired}/{blocks}"
        )
    print("SATURATION_SKELETON_PROBE=GREEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
