#!/usr/bin/env python3
"""Expose the factor-pair cap behind the page's all-pairs statement."""

from __future__ import annotations

import argparse
from pathlib import Path


def step(z: int, q: int) -> int:
    return (3 * z + q) // 2 if z & 1 else z // 2


def canonical(cycle: list[int]) -> tuple[int, ...]:
    i = cycle.index(min(cycle))
    return tuple(cycle[i:] + cycle[:i])


def independent_cycles(q: int) -> set[tuple[int, ...]]:
    """No global-seen pruning: follow every bounded start and canonicalize."""
    out: set[tuple[int, ...]] = set()
    for start in range(1, 401):
        path: list[int] = []
        index: dict[int, int] = {}
        z = start
        for _ in range(2000):
            if z in index:
                cyc = path[index[z] :]
                if len(cyc) >= 2 and all(v > 0 for v in cyc):
                    out.add(canonical(cyc))
                break
            if z <= 0 or z > 10**12:
                break
            index[z] = len(path)
            path.append(z)
            z = step(z, q)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", type=Path, required=True)
    ap.add_argument("--source", type=Path, required=True)
    args = ap.parse_args()
    page = args.page.read_text()
    source = args.source.read_text()
    if "all ordered factor pairs" not in " ".join(page.split()):
        print("COVERAGE_FAIL page all-pairs statement absent")
        return 1
    if "][:900]" not in source:
        print("COVERAGE_FAIL frozen 900-factor cap absent (surface repaired/mutated)")
        return 1

    qs = (1, 5, 7, 11, 13, 17, 19, 23, 25, 29)
    cycles = [(q, cyc) for q in qs for cyc in independent_cycles(q)]
    lengths = [len(cyc) for _, cyc in cycles]
    factors = sum(n * n for n in lengths)
    full_pairs = sum(n**4 for n in lengths)
    checked_pairs = sum(min(n * n, 900) ** 2 for n in lengths)
    omitted = full_pairs - checked_pairs
    capped = sorted((q, len(cyc), min(cyc)) for q, cyc in cycles if len(cyc) ** 2 > 900)
    expected = (40, 6568, 5_980_768, 3_258_446, 2_722_322)
    got = (len(cycles), factors, full_pairs, checked_pairs, omitted)
    if got != expected or capped != [(17, 31, 23), (23, 43, 41)]:
        print("COVERAGE_FAIL independent inventory", got, capped)
        return 1
    print(
        "REFUTATION factor_pair_coverage: "
        f"cycles={len(cycles)} factors={factors} full_ordered_pairs={full_pairs} "
        f"engine_pairs={checked_pairs} omitted={omitted} capped_cycles={capped}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
