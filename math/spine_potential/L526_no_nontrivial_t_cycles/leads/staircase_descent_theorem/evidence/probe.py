#!/usr/bin/env python3
"""Exact toy census of zero-subsum decompositions of staircase lifts."""

from __future__ import annotations

import argparse
import functools
import itertools
import json
import math


def carry_terms(qs: tuple[int, ...], k: int) -> tuple[int, ...]:
    return tuple(3 ** (k - i - 1) * 2**q for i, q in enumerate(qs))


def bit_terms(x: int, multiplier: int) -> tuple[int, ...]:
    return tuple(multiplier * 2**b for b in range(x.bit_length()) if (x >> b) & 1)


def subset_sums(values: tuple[int, ...]) -> dict[int, list[int]]:
    out: dict[int, list[int]] = {}
    for mask in range(1 << len(values)):
        total = sum(values[i] for i in range(len(values)) if (mask >> i) & 1)
        out.setdefault(total, []).append(mask)
    return out


def decompose(positive: tuple[int, ...], negative: tuple[int, ...], bound: int) -> dict[str, object]:
    assert sum(positive) == sum(negative)
    ps, ns = subset_sums(positive), subset_sums(negative)
    p_len = len(positive)
    blocks: set[int] = set()
    for value in ps.keys() & ns.keys():
        if value == 0:
            continue
        for pmask in ps[value]:
            for nmask in ns[value]:
                blocks.add(pmask | (nmask << p_len))
    full = (1 << (len(positive) + len(negative))) - 1
    assert full in blocks

    containing: dict[int, list[int]] = {}
    for block in blocks:
        for bit in range(full.bit_length()):
            if (block >> bit) & 1:
                containing.setdefault(bit, []).append(block)

    @functools.lru_cache(maxsize=None)
    def minimax(remaining: int) -> int:
        if remaining == 0:
            return 0
        first = (remaining & -remaining).bit_length() - 1
        answer = full.bit_count() + 1
        for block in containing[first]:
            if block & remaining != block:
                continue
            answer = min(answer, max(block.bit_count(), minimax(remaining ^ block)))
        return answer

    mm = minimax(full)
    return {
        "term_count": full.bit_count(),
        "zero_blocks": len(blocks),
        "proper_zero_blocks": len(blocks - {full}),
        "whole_relation_minimal": blocks == {full},
        "minimum_possible_max_block_length": mm,
        "decomposes_with_bound": mm <= bound,
    }


def analyze(k: int, a: int, bound: int) -> dict[str, object]:
    delta = 2**a - 3**k
    n = abs(delta)
    rows = []
    for qs in itertools.combinations(range(a), k):
        cterms = carry_terms(qs, k)
        s = sum(cterms)
        if s % n:
            continue
        x = s // n
        high2 = bit_terms(x, 2**a)
        high3 = bit_terms(x, 3**k)
        if delta > 0:
            positive = cterms + high3
            negative = high2
        else:
            positive = cterms + high2
            negative = high3
        assert sum(positive) == sum(negative)
        row = {
            "positions": qs,
            "x": x,
            "x_popcount": x.bit_count(),
            **decompose(positive, negative, bound),
        }
        rows.append(row)
    return {
        "cell": {"K": k, "A": a, "signed_delta": delta},
        "words": math.comb(a, k),
        "closures": len(rows),
        "rows": rows,
        "max_minimum_block_length": max((r["minimum_possible_max_block_length"] for r in rows), default=None),
        "all_decompose_with_bound": all(r["decomposes_with_bound"] for r in rows),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", required=True, type=int)
    parser.add_argument("--binary-witness-max-k", required=True, type=int)
    parser.add_argument("--bounded-length", required=True, type=int)
    args = parser.parse_args()
    assert 11 <= args.max_A <= 21
    assert 5 <= args.binary_witness_max_k <= 24
    assert 3 <= args.bounded_length <= 12
    cells = [(1, 2), (2, 4), (5, 8), (8, 13), (13, 21), (2, 3), (7, 11)]
    results = [analyze(k, a, args.bounded_length) for k, a in cells if a <= args.max_A]
    witnesses = [
        {
            "k": k,
            "popcount_3^k": (3**k).bit_count(),
            "minimal_relation_length": 1 + (3**k).bit_count(),
        }
        for k in range(1, args.binary_witness_max_k + 1)
    ]
    print(
        json.dumps(
            {
                "bounded_length": args.bounded_length,
                "cells": results,
                "binary_expansion_witnesses": witnesses,
            },
            indent=2,
        )
    )
    assert any(r["closures"] for r in results if r["cell"]["signed_delta"] < 0)
    print("PROBE_OK")


if __name__ == "__main__":
    main()
