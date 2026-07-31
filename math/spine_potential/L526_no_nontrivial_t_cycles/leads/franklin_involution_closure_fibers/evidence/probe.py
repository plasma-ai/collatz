#!/usr/bin/env python3
"""Bounded exact probe of rotation necklaces in closure fibers."""

from __future__ import annotations

import argparse
import itertools
import math


def carry(word: tuple[int, ...]) -> int:
    positions = [i for i, bit in enumerate(word) if bit]
    k = len(positions)
    return sum(3 ** (k - i - 1) * 2**q for i, q in enumerate(positions))


def rotate(word: tuple[int, ...], j: int = 1) -> tuple[int, ...]:
    j %= len(word)
    return word[j:] + word[:j]


def words(a: int, k: int):
    for qs in itertools.combinations(range(a), k):
        w = [0] * a
        for q in qs:
            w[q] = 1
        yield tuple(w)


def orbit(word: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    out = []
    cur = word
    while cur not in out:
        out.append(cur)
        cur = rotate(cur)
    assert cur == word
    return tuple(out)


def analyze(k: int, a: int, sign: str) -> dict[str, object]:
    assert 0 < k <= a
    delta_signed = 2**a - 3**k
    if sign == "forward":
        assert delta_signed > 0
    else:
        assert delta_signed < 0
    modulus = abs(delta_signed)
    hits = {w for w in words(a, k) if carry(w) % modulus == 0}
    # Rotation must preserve the actual fiber, not merely word weight.
    assert all(rotate(w) in hits for w in hits)
    remaining = set(hits)
    sizes = []
    while remaining:
        w = min(remaining)
        orb = set(orbit(w))
        assert orb <= hits
        remaining -= orb
        sizes.append(len(orb))
    sizes.sort()
    assert sum(sizes) == len(hits)
    assert all(a % s == 0 for s in sizes)
    return {
        "sign": sign,
        "K": k,
        "A": a,
        "modulus": modulus,
        "words": math.comb(a, k),
        "hits": len(hits),
        "necklace_sizes": sizes,
        "all_necklaces_odd": all(s % 2 for s in sizes),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", type=int, required=True)
    args = parser.parse_args()
    assert 1 <= args.max_A <= 21, "breadth probe is explicitly capped at A<=21"

    cells: list[tuple[int, int, str]] = [
        (5, 8, "forward"),
        (8, 13, "forward"),
        (13, 21, "forward"),
        (2, 3, "twin"),
        (7, 11, "twin"),
    ]
    cells += [(k, k, "twin") for k in range(1, min(10, args.max_A) + 1)]
    for k, a, sign in cells:
        if a <= args.max_A:
            print(analyze(k, a, sign))

    corner_a = 325_919_355_854_421_968_365
    print(
        {
            "corner_A": corner_a,
            "corner_A_odd": corner_a % 2 == 1,
            "deduction": "every rotation-orbit size divides odd A and is odd",
        }
    )
    print("PROBE_OK")


if __name__ == "__main__":
    main()
