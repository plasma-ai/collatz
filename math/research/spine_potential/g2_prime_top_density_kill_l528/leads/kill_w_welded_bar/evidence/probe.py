#!/usr/bin/env python3
"""Exact bounded capacity/no-false-fire probe for kill_w_welded_bar."""

from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def word_of(x: int, n: int) -> list[int]:
    out = []
    for _ in range(n):
        out.append(x & 1)
        x = T(x)
    return out


def terras_class(word: list[int]) -> int:
    """Least residue modulo 2^N having the prescribed T parity word."""
    if not word or word[0] != 1:
        raise ValueError("word must be nonempty and start odd")
    r = 1
    a = 1
    c = 0
    for j, wanted in enumerate(word):
        parity = ((a * r + c) >> j) & 1
        if parity != wanted:
            # At j=0 this cannot happen because r=1. For j>0, changing the
            # jth input bit toggles the current parity since a is odd.
            if j == 0:
                raise AssertionError("bad initial parity")
            r += 1 << j
            parity = ((a * r + c) >> j) & 1
            assert parity == wanted
        if wanted:
            c = 3 * c + (1 << j)
            a *= 3
    return r


def build_tower_word(V: int, slope_num: int, slope_den: int, K: int):
    word: list[int] = []
    anchors: list[tuple[int, int]] = []
    while len(word) < K:
        m = len(word)
        d = V + (slope_num * m) // slope_den
        anchors.append((m, d))
        word.extend([1] * d)
        word.append(0)
    return word, anchors


def orbit_to_one(seed: int, cap: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1 and len(xs) - 1 < cap:
        xs.append(T(xs[-1]))
    if xs[-1] != 1:
        raise RuntimeError(f"step cap {cap} hit for seed {seed}")
    return xs


def exact_product(points: list[int]) -> tuple[int, int]:
    num = den = 1
    for x in points:
        assert x & 1 and x > 0
        num *= 3 * x + 1
        den *= 3 * x
    return num, den


def at_most_one_sixth(points: list[int]) -> bool:
    num, den = exact_product(points)
    return pow(num, 6) <= 2 * pow(den, 6)


def block_profile(xs: list[int]):
    blocks: dict[int, list[int]] = defaultdict(list)
    for x in xs:
        if x & 1 and x > 1:  # omit the terminal fixed-cycle entry
            blocks[x.bit_length() - 1].append(x)
    assert len({x for pts in blocks.values() for x in pts}) == sum(
        len(pts) for pts in blocks.values()
    )
    rows = []
    for j in sorted(blocks):
        pts = blocks[j]
        assert at_most_one_sixth(pts)
        rows.append(
            {
                "j": j,
                "visits": len(pts),
                "funding_bits": sum(
                    math.log2(1.0 + 1.0 / (3.0 * x)) for x in pts
                ),
                "exact_sixth_power_cap": True,
            }
        )
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-steps", type=int, default=1_000_000)
    ap.add_argument("--tower-length", type=int, default=200)
    ap.add_argument("--capacity-j-max", type=int, default=16)
    args = ap.parse_args()
    if not (1 <= args.max_steps <= 10_000_000):
        raise SystemExit("--max-steps must lie in [1,10000000]")
    if not (20 <= args.tower_length <= 1000):
        raise SystemExit("--tower-length must lie in [20,1000]")
    if not (1 <= args.capacity_j_max <= 18):
        raise SystemExit("--capacity-j-max must lie in [1,18]")

    word, anchors = build_tower_word(2, 3, 5, args.tower_length)
    realizer = terras_class(word)
    assert word_of(realizer, len(word)) == word
    assert all(3 * d <= 6 + 2 * m for m, d in anchors)

    seeds = [27, 703, 26623, realizer]
    profiles = []
    for seed in seeds:
        xs = orbit_to_one(seed, args.max_steps)
        rows = block_profile(xs)
        profiles.append(
            {
                "seed": str(seed),
                "seed_bits": seed.bit_length(),
                "steps_to_one": len(xs) - 1,
                "odd_points_before_one": sum(x & 1 for x in xs[:-1]),
                "occupied_blocks": len(rows),
                "total_funding_bits": sum(r["funding_bits"] for r in rows),
                "max_block_funding_bits": max(
                    (r["funding_bits"] for r in rows), default=0.0
                ),
                "blocks": rows,
            }
        )

    full_capacity = []
    for j in range(1, args.capacity_j_max + 1):
        pts = list(range((1 << j) + 1, 1 << (j + 1), 2))
        ok = at_most_one_sixth(pts)
        assert ok
        full_capacity.append(
            {
                "j": j,
                "odd_points": len(pts),
                "funding_bits": sum(
                    math.log2(1.0 + 1.0 / (3.0 * x)) for x in pts
                ),
                "exact_sixth_power_cap": ok,
            }
        )

    # Removing distinctness by repeating every member of one whole block
    # twice must exceed the one-sixth capacity.
    control_j = min(8, args.capacity_j_max)
    control_pts = list(range((1 << control_j) + 1, 1 << (control_j + 1), 2))
    repeated = control_pts + control_pts
    repeated_breaks = not at_most_one_sixth(repeated)
    assert repeated_breaks

    print(
        json.dumps(
            {
                "bounds": {
                    "max_steps_per_seed": args.max_steps,
                    "tower_requested_length": args.tower_length,
                    "tower_actual_length": len(word),
                    "full_capacity_j": [1, args.capacity_j_max],
                },
                "tower": {
                    "realizer": str(realizer),
                    "bits": realizer.bit_length(),
                    "anchors": len(anchors),
                    "word_verified": True,
                    "budget_verified": True,
                },
                "profiles": profiles,
                "full_distinct_block_capacity": full_capacity,
                "controls": {
                    "duplicate_block_j": control_j,
                    "duplicated_points": len(repeated),
                    "drop_distinctness_fired": repeated_breaks,
                },
                "scope": (
                    "capacity/no-false-fire only; no Div+CT+H2 orbit was "
                    "tested"
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
