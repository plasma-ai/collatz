#!/usr/bin/env python3
"""Finite exact model and universal combinatorial check for Lemma C."""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cell-cap", type=int, default=2)
    parser.add_argument("--mutate-floor", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.cell_cap <= 3:
        raise SystemExit("cell-cap outside bounded control range")

    # Cells [4j,4(j+1)); permitted lattice points 4j+2.  Enumerate closed
    # rational intervals with half-integer endpoints.  Every lattice-free one
    # must have length<4 and can meet at most two cells.
    endpoints = [Fraction(i, 2) for i in range(0, 41)]
    checked = two_cell_witnesses = 0
    masks: set[int] = set()
    for left, right in itertools.combinations_with_replacement(endpoints, 2):
        if any(left <= 4 * j + 2 <= right for j in range(5)):
            continue
        if not right - left < 4:
            raise AssertionError(f"lattice-free interval too long: [{left},{right}]")
        met = {
            j
            for j in range(5)
            if right >= 4 * j and left < 4 * (j + 1)
        }
        if len(met) > args.cell_cap:
            raise AssertionError(
                f"lattice-free interval [{left},{right}] meets {len(met)} cells"
            )
        if len(met) == 2:
            two_cell_witnesses += 1
        mask = sum(1 << j for j in met)
        masks.add(mask)
        checked += 1

    # A union of u pieces covers at most 2u occupied cells.  Exhaust all
    # occupied subsets of five cells and compute the exact set-cover optimum.
    for occupied in range(1, 1 << 5):
        n = occupied.bit_count()
        optimum = 6
        useful = [mask & occupied for mask in masks if mask & occupied]
        for u in range(1, 6):
            if any(
                (lambda union: union == occupied)(
                    __import__("functools").reduce(int.__or__, combo, 0)
                )
                for combo in itertools.combinations_with_replacement(useful, u)
            ):
                optimum = u
                break
        claimed = (n + (2 if args.mutate_floor else 1)) // 2
        if optimum < claimed:
            raise AssertionError(
                f"floor too strong for occupied mask {occupied:b}: "
                f"optimum={optimum}, claimed={claimed}"
            )
        if optimum < (n + 1) // 2:
            raise AssertionError("ceil(N_occ/2) failed in the finite model")
    print(
        "PASS certificate_floor "
        f"intervals={checked} two_cell_witnesses={two_cell_witnesses} "
        "all_31_occupied_subsets_checked"
    )


if __name__ == "__main__":
    main()
