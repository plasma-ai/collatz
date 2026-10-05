#!/usr/bin/env python3
"""Bounded search for a dihedral upgrade of rotation quantization."""

from __future__ import annotations

import argparse
import itertools
import json
import math


def carry(word: tuple[int, ...]) -> int:
    qs = [q for q, bit in enumerate(word) if bit]
    k = len(qs)
    return sum(3 ** (k - i - 1) * 2**q for i, q in enumerate(qs))


def rotate(word: tuple[int, ...]) -> tuple[int, ...]:
    return word[1:] + word[:1]


def fiber(k: int, a: int, n: int) -> set[tuple[int, ...]]:
    out = set()
    for qs in itertools.combinations(range(a), k):
        w = [0] * a
        for q in qs:
            w[q] = 1
        w = tuple(w)
        if carry(w) % n == 0:
            out.add(w)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", type=int, required=True)
    args = parser.parse_args()
    assert 2 <= args.max_A <= 18
    hit_cells = []
    failures = []
    cells = 0
    words = 0
    for a in range(2, args.max_A + 1):
        for k in range(1, a + 1):
            if math.gcd(k, a) != 1:
                continue
            signed = 2**a - 3**k
            n = abs(signed)
            if n <= 1:
                continue
            cells += 1
            words += math.comb(a, k)
            hits = fiber(k, a, n)
            if not hits:
                continue
            assert all(rotate(w) in hits for w in hits)
            bad = [w for w in hits if tuple(reversed(w)) not in hits]
            row = {
                "K": k,
                "A": a,
                "orientation": "forward" if signed > 0 else "twin",
                "N": n,
                "hits": len(hits),
                "reflection_preserves_entire_fiber": not bad,
            }
            hit_cells.append(row)
            if bad:
                w = min(bad)
                rw = tuple(reversed(w))
                failures.append(
                    row
                    | {
                        "w": "".join(map(str, w)),
                        "carry_w": carry(w),
                        "carry_w_mod_N": carry(w) % n,
                        "reversed_w": "".join(map(str, rw)),
                        "carry_reversed": carry(rw),
                        "carry_reversed_mod_N": carry(rw) % n,
                    }
                )
    assert any(r["K"] == 7 and r["A"] == 11 for r in failures)
    print(
        json.dumps(
            {
                "bound": {"A": [2, args.max_A], "coprime_K_A_only": True},
                "cells_tested": cells,
                "binary_words_tested": words,
                "inhabited_cells": hit_cells,
                "reflection_failures": failures,
                "deduction": (
                    "A reflection followed by any rotation fails whenever raw "
                    "reversal fails, because the fiber is rotation-invariant. "
                    "Thus the natural dihedral upgrade of the A-quantum is false."
                ),
                "scope": (
                    "This rejects only reversal/dihedral symmetry on raw words; "
                    "it does not classify all possible enriched symmetries."
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )
    print("DEEPENING_OK")


if __name__ == "__main__":
    main()
