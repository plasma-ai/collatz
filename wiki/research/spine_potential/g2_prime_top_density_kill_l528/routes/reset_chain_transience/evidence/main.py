#!/usr/bin/env python3
"""Bounded exact probe of the pd reset identity; stdlib integers only."""

from __future__ import annotations

import argparse
import itertools
import json
import random
import sys


def v2(n: int) -> int:
    """Return the 2-adic valuation of positive integer ``n``."""
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    """Apply one shortcut Collatz step."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def d3_exact(x: int) -> tuple[int, int]:
    """Compute exact ``D3(x)`` and its certified finite horizon."""
    # 3^75 < 2^119 gives 3 log2(3/2)-2 < -6/25, so terms after
    # (25/2) bit_length(x+1) are negative while the k=0 term is >= 0.
    if 3**75 >= 2**119:
        raise AssertionError('3^75 < 2^119 certificate failed')
    horizon = 25 * (x + 1).bit_length() // 2 + 1
    best, y = 3 * v2(x + 1), x
    for k in range(1, horizon + 1):
        y = T(y)
        best = max(best, 3 * v2(y + 1) - 2 * k)
    return best, horizon


def classified_prefix(seed: int, steps: int) -> tuple[list[int], list[int], int]:
    """Simulate ``steps`` shortcut iterates and compute exact ``D3`` backward."""
    xs = [seed]
    for _ in range(steps):
        xs.append(T(xs[-1]))
    end, horizon = d3_exact(xs[-1])
    ds = [0] * steps + [end]
    for i in range(steps - 1, -1, -1):
        ds[i] = max(3 * v2(xs[i] + 1), ds[i + 1] - 2)
    return xs, ds, horizon


def main() -> int:
    """Probe the pd reset identity over random large odd seeds."""
    ap = argparse.ArgumentParser()
    ap.add_argument('--seeds', type=int, default=12)
    ap.add_argument('--steps', type=int, default=384)
    ap.add_argument('--bits', type=int, default=96)
    ap.add_argument('--rng-seed', type=int, default=20260729)
    a = ap.parse_args()
    rng = random.Random(a.rng_seed)
    gaps = failures = between_pd = 0
    unique = set()
    max_gap = max_h = 0
    max_value = 0
    first_failure = None
    for i in range(a.seeds):
        b = a.bits + i % 17
        seed = (1 << b) | rng.getrandbits(b) | 1
        xs, ds, h = classified_prefix(seed, a.steps)
        max_h = max(max_h, h)
        max_value = max(max_value, *xs)
        pd = [k for k in range(a.steps + 1) if ds[k] == 3 * v2(xs[k] + 1)]
        for s, sp in itertools.pairwise(pd):
            L = sp - s
            lhs = 3 * v2(xs[sp] + 1)
            rhs = ds[s + 1] + 2 * (L - 1)
            middle = sum(ds[k] == 3 * v2(xs[k] + 1) for k in range(s + 1, sp))
            gaps += 1
            between_pd += middle
            max_gap = max(max_gap, L)
            unique.add((xs[s], xs[sp], L))
            if lhs != rhs or middle:
                failures += 1
                if first_failure is None:
                    first_failure = [seed, s, sp, lhs, rhs, middle]
    out = {
        'seeds': a.seeds,
        'steps_per_seed': a.steps,
        'rng_seed': a.rng_seed,
        'starting_bits': a.bits,
        'gaps': gaps,
        'unique_gap_records': len(unique),
        'max_gap': max_gap,
        'max_value_bits': max_value.bit_length(),
        'max_terminal_horizon': max_h,
        'intervening_pd': between_pd,
        'failures': failures,
        'first_failure': first_failure,
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    if gaps < 500 or max_value.bit_length() <= 64 or failures:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
