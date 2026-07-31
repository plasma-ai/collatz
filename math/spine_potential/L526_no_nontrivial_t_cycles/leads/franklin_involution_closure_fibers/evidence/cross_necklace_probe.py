#!/usr/bin/env python3
"""Exact cross-necklace reflection probe for closure fibers."""

from __future__ import annotations

import argparse
import itertools
import json
import math


Word = tuple[int, ...]


def carry(word: Word) -> int:
    positions = [i for i, b in enumerate(word) if b]
    k = len(positions)
    return sum(3 ** (k - i - 1) * 2**q for i, q in enumerate(positions))


def rotate(word: Word, j: int = 1) -> Word:
    j %= len(word)
    return word[j:] + word[:j]


def canon(word: Word) -> Word:
    return min(rotate(word, j) for j in range(len(word)))


def words(a: int, k: int):
    for qs in itertools.combinations(range(a), k):
        w = [0] * a
        for q in qs:
            w[q] = 1
        yield tuple(w)


def analyze(k: int, a: int) -> dict[str, object]:
    delta = 2**a - 3**k
    if delta == 0:
        raise AssertionError("impossible 2^A=3^K")
    n = abs(delta)
    hits = {w for w in words(a, k) if carry(w) % n == 0}
    assert all(rotate(w) in hits for w in hits)
    necklaces = sorted({canon(w) for w in hits})
    reflection_images = {c: canon(tuple(reversed(c))) for c in necklaces}
    reflection_preserves_fiber = all(v in necklaces for v in reflection_images.values())
    fixed_necklaces = (
        [c for c, v in reflection_images.items() if c == v]
        if reflection_preserves_fiber
        else []
    )
    free_cross_pairing = (
        bool(necklaces)
        and reflection_preserves_fiber
        and not fixed_necklaces
        and all(reflection_images[reflection_images[c]] == c for c in necklaces)
    )
    return {
        "cell": {"K": k, "A": a, "signed_delta": delta},
        "words": math.comb(a, k),
        "hits": len(hits),
        "necklaces": len(necklaces),
        "necklace_sizes": sorted(sum(canon(w) == c for w in hits) for c in necklaces),
        "reflection_preserves_fiber": reflection_preserves_fiber,
        "fixed_reflection_necklaces": len(fixed_necklaces),
        "free_cross_necklace_pairing": free_cross_pairing,
        "first_escape": next(
            (
                {"source": c, "reflected_necklace": reflection_images[c]}
                for c in necklaces
                if reflection_images[c] not in necklaces
            ),
            None,
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", required=True, type=int)
    args = parser.parse_args()
    assert 11 <= args.max_A <= 18

    battery = [(5, 8), (8, 13), (13, 21), (2, 3), (7, 11)]
    battery += [(k, k) for k in range(1, min(10, args.max_A) + 1)]
    battery_rows = [analyze(k, a) for k, a in battery if a <= args.max_A]

    scan = []
    for a in range(1, args.max_A + 1):
        for k in range(1, a + 1):
            row = analyze(k, a)
            if row["necklaces"] >= 2:
                scan.append(row)

    output = {
        "battery": battery_rows,
        "all_cells_with_multiple_necklaces": scan,
        "scan_cell_count": args.max_A * (args.max_A + 1) // 2,
    }
    print(json.dumps(output, indent=2))
    assert any(r["hits"] for r in battery_rows if r["cell"]["signed_delta"] < 0)
    print("PROBE_OK")


if __name__ == "__main__":
    main()
