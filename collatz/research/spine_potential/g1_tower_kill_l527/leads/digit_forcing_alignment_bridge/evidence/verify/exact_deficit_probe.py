#!/usr/bin/env python3
"""Exact big-integer comparison with deficit_trend.py at a bounded block."""

from __future__ import annotations

import argparse


AUTHOR_L2_3 = 29_234_206_027_478_508_735


def geometry(block: int) -> tuple[int, int, int]:
    position = ones = 0
    for i in range(1, block + 1):
        length = 1 << (i + 4)
        u = 3 * length
        depths: list[int] = []
        while u > 25 * (i + 1):
            depth = (u - 3) // 5
            depths.append(depth)
            u = u - 2 * depth - 2
        span = 1 + sum(depths) + len(depths)
        t = position + span
        o_t = ones + sum(depths)
        position = t + length
        ones = o_t + length
    return t, length, o_t


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--block", type=int, default=20)
    args = parser.parse_args()
    if not 1 <= args.block <= 20:
        raise SystemExit("bounded scope is 1 <= block <= 20")
    t, length, o_t = geometry(args.block)
    author_floor = (o_t * AUTHOR_L2_3) >> 64
    exact_floor = (3**o_t).bit_length() - 1
    author_delta = author_floor - t - length
    exact_delta = exact_floor - t - length
    print(f"block={args.block} t={t} L={length} O_t={o_t}")
    print(f"author_delta_hat={author_delta}")
    print(f"exact_delta_hat={exact_delta}")
    print(f"difference={exact_delta-author_delta}")
    if args.block == 20 and (author_delta, exact_delta) != (22_465_548, 22_477_159):
        raise AssertionError("block-20 exact comparison changed")
    print("PASS exact big-integer deficit comparison")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
