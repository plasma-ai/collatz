#!/usr/bin/env python3
"""Exact finite H1/pd content checks for L687.

L687's universal iff is kernel-carried by
`Collatz.L601.l527_iff_tifStarMinimal`.  This program checks the arithmetic
and positional identities used to render its H1 hypothesis; it does not prove
the universal no-counterexample statement.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def shortcut_t(x: int) -> int:
    """Compute shortcut t."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def v2(n: int) -> int:
    """Compute v2."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    exponent = 0
    n = abs(n)
    while n % 2 == 0:
        exponent += 1
        n //= 2
    return exponent


def orbit(seed: int, length: int) -> list[int]:
    """Compute orbit."""
    values = [seed]
    for _ in range(length - 1):
        values.append(shortcut_t(values[-1]))
    return values


def odd_run_length(parities: list[int], start: int) -> int:
    """Compute odd run length."""
    length = 0
    while start + length < len(parities) and parities[start + length] == 1:
        length += 1
    return length


def pd_indices(values: list[int], inspected: int, horizon: int) -> list[int]:
    """Compute pd indices."""
    depths = [v2(value + 1) for value in values]
    result: list[int] = []
    for index in range(inspected):
        d3 = max(
            3 * depths[index + offset] - 2 * offset for offset in range(horizon + 1)
        )
        if d3 == 3 * depths[index]:
            result.append(index)
    return result


def parse_args() -> argparse.Namespace:
    """Compute parse args."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'output',
        nargs='?',
        type=Path,
        default=Path(__file__).with_name('output') / 'result.json',
        help='JSON result path (default: output/ beside this script)',
    )
    return parser.parse_args()


def main() -> int:
    """Run the evidence verification suite."""
    args = parse_args()

    depth_size_checks = 0
    for depth in range(200):
        for odd_multiplier in (1, 3, 5, 7, 9, 11, 1001, 2**61 - 1):
            x = 2**depth * odd_multiplier - 1
            if not (v2(x + 1) == depth):
                raise AssertionError('check failed: v2(x + 1) == depth')
            if not (x >= 2**depth - 1):
                raise AssertionError('check failed: x >= 2**depth - 1')
            depth_size_checks += 1

    seeds = (1, 2, 3, 7, 27, 703, 9663, 77031, 626331, 837799)
    inspected = 160
    horizon = 240
    summaries = []
    positional_checks = 0
    for seed in seeds:
        values = orbit(seed, inspected + horizon + 1)
        parities = [value % 2 for value in values]
        for index in range(inspected):
            run = odd_run_length(parities, index)
            if not (run < len(parities) - index):
                raise AssertionError('check failed: run < len(parities) - index')
            if not (v2(values[index] + 1) == run):
                raise AssertionError('check failed: v2(values[index] + 1) == run')
            positional_checks += 1
        pd = pd_indices(values, inspected, horizon)
        if not (pd):
            raise AssertionError('check failed: pd')
        depths = [v2(values[index] + 1) for index in pd]
        if not (all(values[index] >= 2 ** v2(values[index] + 1) - 1 for index in pd)):
            raise AssertionError(
                'check failed: all( values[index] >= 2 ** v2(values[index] + 1) - 1 for index in pd )'
            )
        summaries.append(
            {
                'seed': seed,
                'inspected_times': inspected,
                'pd_times_found': len(pd),
                'max_pd_depth': max(depths),
                'last_six_pd_depths': depths[-6:],
            }
        )

    result = {
        'arithmetic': 'exact Python integers',
        'scope': (
            'Finite sanity faces for the H1/pd rendering only; the universal '
            'L527 equivalence and recurrence theorem are kernel declarations.'
        ),
        'depth_size_checks': depth_size_checks,
        'depth_equals_odd_run_checks': positional_checks,
        'pd_horizon': horizon,
        'orbit_summaries': summaries,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(
        'PASS L687 H1/pd content:',
        depth_size_checks,
        'depth-size and',
        positional_checks,
        'positional-depth checks',
    )
    print('WROTE', args.output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
