#!/usr/bin/env python3
"""Independent finite-seed census with exact algebraic stopping bounds."""

from __future__ import annotations

import argparse
from collections import Counter


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def strip(odd: int, depth: int) -> bool:
    return 3 ** (41 * odd) < (1 << (55 * depth))


def conductor(odd: int, depth: int) -> bool:
    return (1 << depth) > 3**odd


def outer_strip_window(seed: int) -> int:
    """Largest O allowed by the exact combined strip/free-zone inequality."""
    def possible(odd: int) -> bool:
        return (1 << (55 * odd)) < 3 ** (14 * odd) * (seed + 1) ** 55

    hi = 1
    while possible(hi):
        hi *= 2
    lo = 0
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if possible(mid):
            lo = mid
        else:
            hi = mid
    return lo


def scan(lo: int, hi: int, max_steps: int, all_odd: bool):
    strip_hits = []
    conductor_hits = []
    per_seed = Counter()
    max_seen_steps = 0
    for seed in range(lo, hi + 1):
        bound = outer_strip_window(seed)
        x, odd, previous_even = seed, 0, True
        for time in range(max_steps):
            max_seen_steps = max(max_seen_steps, time + 1)
            if x & 1:
                depth = v2(x + 1)
                is_anchor = all_odd or previous_even
                if is_anchor and time >= seed.bit_length() and odd:
                    if strip(odd, depth):
                        strip_hits.append((seed, time, odd, depth))
                        per_seed[seed] += 1
                    if conductor(odd, depth):
                        conductor_hits.append((seed, time, odd, depth))
                odd += 1
                previous_even = False
            else:
                previous_even = True
            x = shortcut(x)
            if odd > bound:
                break
        else:
            raise RuntimeError(
                f"step cap exhausted for seed {seed}; cap artifact refused"
            )
    return strip_hits, conductor_hits, per_seed, max_seen_steps


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-steps", type=int, default=5000)
    ap.add_argument("--all-odd-control", action="store_true")
    args = ap.parse_args()
    if args.max_steps < 1:
        raise ValueError("max-steps must be positive")

    small, small_floor, small_per, small_steps = scan(
        1, 6000, args.max_steps, args.all_odd_control
    )
    large, large_floor, large_per, large_steps = scan(
        200001, 240000, args.max_steps, args.all_odd_control
    )
    small_ok = (
        max((hit[2] for hit in small), default=0) <= 8
        and max((hit[1] for hit in small), default=0) <= 14
    )
    large_ok = (
        len(large) == 123
        and max((hit[2] for hit in large), default=0) <= 11
        and max(large_per.values(), default=0) <= 1
    )
    floor_ok = not small_floor and not large_floor
    overall = small_ok and large_ok and floor_ok

    print(f"ALL_ODD_CONTROL={args.all_odd_control}")
    print(
        "SMALL_STRIP_HITS=" + str(len(small))
        + " MAX_O=" + str(max((hit[2] for hit in small), default=0))
        + " MAX_TIME=" + str(max((hit[1] for hit in small), default=0))
        + " MAX_STEPS_USED=" + str(small_steps)
    )
    print(
        "LARGE_STRIP_HITS=" + str(len(large))
        + " SEEDS=" + str(len(large_per))
        + " MAX_O=" + str(max((hit[2] for hit in large), default=0))
        + " MAX_PER_SEED=" + str(max(large_per.values(), default=0))
        + " MAX_STEPS_USED=" + str(large_steps)
    )
    print(f"CONDUCTOR_FLOOR_HITS={len(small_floor) + len(large_floor)}")
    print(f"PAGE_CENSUS_CLAIMS_MATCH={overall}")
    return 0 if overall else 1


if __name__ == "__main__":
    raise SystemExit(main())
