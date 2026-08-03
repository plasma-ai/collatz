#!/usr/bin/env python3
"""Red-capable audit of the RECURRENCE nested-hit clause.

All computations use Python integers.  The default mode enumerates pairs of
merely forced all-odd windows and tests the pinned, as-stated equation
``H' = 3**(t'-t) * H``.  It exits nonzero after printing every counterexample.
The ``--coterminal`` mode instead imposes ``L' = L-(t'-t)`` and verifies the
exact-depth/co-terminal repair.
"""

from __future__ import annotations

import argparse


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int, steps: int) -> list[int]:
    out = [seed]
    for _ in range(steps):
        out.append(shortcut(out[-1]))
    return out


def all_odd(values: list[int], start: int, length: int) -> bool:
    return all(values[j] & 1 for j in range(start, start + length))


def enumerate_pairs(coterminal: bool) -> tuple[int, list[tuple[int, ...]]]:
    checked = 0
    failures: list[tuple[int, ...]] = []
    # Seed 7 is explicit and first, so the named witness is stable.
    seeds = [7] + [seed for seed in range(1, 65, 2) if seed != 7]
    for seed in seeds:
        values = orbit(seed, 12)
        for t in range(0, 6):
            for length in range(2, 6):
                if not all_odd(values, t, length):
                    continue
                H = (values[t] + 1) // (1 << length)
                # A "positive-term hit" requires exact divisibility by 2^L.
                if values[t] + 1 != (1 << length) * H or H <= 0:
                    continue
                for hop in range(1, length):
                    tp = t + hop
                    lengths_p = [length - hop] if coterminal else range(1, 6)
                    for length_p in lengths_p:
                        if not all_odd(values, tp, length_p):
                            continue
                        Hp = (values[tp] + 1) // (1 << length_p)
                        if values[tp] + 1 != (1 << length_p) * Hp or Hp <= 0:
                            continue
                        checked += 1
                        expected = 3**hop * H
                        if Hp != expected:
                            failures.append(
                                (seed, t, length, tp, length_p, H, Hp, expected)
                            )
    return checked, failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--coterminal", action="store_true")
    args = parser.parse_args()
    checked, failures = enumerate_pairs(args.coterminal)
    mode = "co-terminal" if args.coterminal else "as-stated merely-forced"
    print(f"mode={mode}; exact integer pairs checked={checked}")
    for seed, t, length, tp, length_p, H, Hp, expected in failures:
        print(
            "FAIL "
            f"seed={seed} (t,L)=({t},{length}) (t',L')=({tp},{length_p}) "
            f"H={H} H'={Hp} but 3^(t'-t)H={expected}"
        )
    if failures:
        print(f"RED: {len(failures)} counterexample(s) to {mode} clause")
        return 1
    print(f"GREEN: {mode} nested-hit clause survived enumeration")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
