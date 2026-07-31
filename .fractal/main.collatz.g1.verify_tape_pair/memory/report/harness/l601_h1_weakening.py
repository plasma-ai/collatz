#!/usr/bin/env python3
"""Exact witness that replacing H1 by mere unboundedness changes the class.

Write a parity word as anchor blocks 1**d_i followed by one zero.  Choose
repeated increasing ramps beginning at depth 2, with

    d_{i+1} = floor((5*d_i+2)/3),

until a requested peak is reached, then reset to depth 2 and repeat with a
larger peak.  For every adjacent pair,

    3*d_{i+1} <= 5*d_i+2,

which is exactly B_{i+1}<=B_i for gap one.  Thus every anchor is pd.  The
depths are unbounded, but depth 2 recurs after every ramp, so H1's
eventually-always demand fails.  Every block has d>=2 and multiplies P by
3**d/2**(d+1)>=9/8, hence P->infinity and DIV* holds.

Named failing input: the forbidden jump 2->5 violates the score monotonicity
checker and is explicitly rejected.
"""

from __future__ import annotations

import argparse


def ramp_to(target: int) -> list[int]:
    depths = [2]
    while depths[-1] < target:
        current = depths[-1]
        nxt = (5 * current + 2) // 3
        assert nxt > current
        assert 3 * nxt <= 5 * current + 2
        depths.append(nxt)
    return depths


def build_depths(max_peak: int) -> list[int]:
    depths: list[int] = []
    target = 4
    while target <= max_peak:
        depths.extend(ramp_to(target))
        target *= 2
    if not depths or max(depths) < max_peak:
        depths.extend(ramp_to(max_peak))
    return depths


def check_schedule(depths: list[int]) -> None:
    anchor_time = 0
    scores: list[int] = []
    p_num = 1
    p_den = 1
    for depth in depths:
        scores.append(3 * depth - 2 * anchor_time)
        p_num *= pow(3, depth)
        p_den <<= depth + 1
        assert p_num > p_den
        anchor_time += depth + 1
    assert all(right <= left for left, right in zip(scores, scores[1:]))
    assert max(depths) > 2
    assert depths.count(2) >= 2


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-peak", type=int, required=True)
    args = parser.parse_args()
    assert 8 <= args.max_peak <= 4096

    depths = build_depths(args.max_peak)
    check_schedule(depths)

    bad_pair_rejected = not (3 * 5 <= 5 * 2 + 2)
    assert bad_pair_rejected
    print("NEGATIVE CONTROL: forbidden depth jump 2->5 rejected")
    print(
        f"H1-WEAKENING WITNESS: anchors={len(depths)}, "
        f"sample_max_depth={max(depths)}, recurrent_depth_2={depths.count(2)}"
    )
    print(
        "All anchor scores are nonincreasing, so every anchor is pd; "
        "depths are unbounded in the infinite construction but do not tend "
        "to infinity; each block multiplies P by at least 9/8, so DIV* holds."
    )


if __name__ == "__main__":
    main()
