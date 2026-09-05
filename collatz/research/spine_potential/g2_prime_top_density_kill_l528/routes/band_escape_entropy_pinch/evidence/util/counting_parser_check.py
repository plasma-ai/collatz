"""Finite exact audit of the 10/110 block-code boundary bookkeeping.

This is evidence for Lemma 4 of AUDIT.md, not a proof of its asymptotic
statement.  It exhausts every {1,2}-depth word at a bounded anchor length,
every contained T-factor up to a bounded length, and checks the maximal
complete-block decomposition.  A deliberately too-small boundary allowance
of three letters must fail; the correct sharp allowance is four.
"""

from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path


def encode(depths: tuple[int, ...]) -> tuple[str, list[tuple[int, int]]]:
    pieces: list[str] = []
    intervals: list[tuple[int, int]] = []
    pos = 0
    for d in depths:
        block = "1" * d + "0"
        pieces.append(block)
        intervals.append((pos, pos + len(block)))
        pos += len(block)
    return "".join(pieces), intervals


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--anchors", type=int, default=12)
    parser.add_argument("--max-factor", type=int, default=24)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert 3 <= args.anchors <= 20
    assert 5 <= args.max_factor <= 3 * args.anchors

    occurrences = 0
    max_boundary = -1
    sharp_witness = None
    mutation_fired = False
    unique_factors: dict[int, set[str]] = {}

    for depths in product((1, 2), repeat=args.anchors):
        word, intervals = encode(depths)
        for n in range(5, min(args.max_factor, len(word)) + 1):
            factors_n = unique_factors.setdefault(n, set())
            for s in range(0, len(word) - n + 1):
                e = s + n
                full = [
                    i
                    for i, (a, b) in enumerate(intervals)
                    if s <= a and b <= e
                ]
                assert full, (depths, n, s)
                assert full == list(range(full[0], full[-1] + 1))

                q, q_last = full[0], full[-1]
                a, b = intervals[q][0], intervals[q_last][1]
                left = word[s:a]
                right = word[b:e]
                internal_depths = depths[q : q_last + 1]
                internal = "".join("1" * d + "0" for d in internal_depths)
                factor = word[s:e]
                assert left + internal + right == factor

                ell = len(internal_depths)
                k = sum(d == 2 for d in internal_depths)
                assert len(internal) == 2 * ell + k
                boundary = len(left) + len(right)
                assert boundary == n - (2 * ell + k)
                assert 0 <= boundary <= 4

                occurrences += 1
                factors_n.add(factor)
                if boundary > max_boundary:
                    max_boundary = boundary
                if boundary == 4 and sharp_witness is None:
                    sharp_witness = {
                        "depths": "".join(map(str, depths)),
                        "N": n,
                        "start": s,
                        "factor": factor,
                        "left": left,
                        "internal_depths": "".join(map(str, internal_depths)),
                        "right": right,
                    }
                if boundary > 3:
                    mutation_fired = True

    assert max_boundary == 4
    assert sharp_witness is not None
    assert mutation_fired
    result = {
        "verdict": "PASS",
        "arithmetic": "exact finite strings and integers; stdlib only",
        "scope": {
            "anchor_words": 2**args.anchors,
            "anchor_length": args.anchors,
            "factor_lengths": [5, args.max_factor],
            "factor_occurrences_checked": occurrences,
        },
        "max_boundary_letters": max_boundary,
        "boundary_four_sharpness_witness": sharp_witness,
        "mutation_boundary_allowance_three_fired": mutation_fired,
        "unique_factor_counts_over_exhaustive_finite_words": {
            str(n): len(fs) for n, fs in sorted(unique_factors.items())
        },
        "limitation": (
            "This checks the parser and sharp boundary constant only; "
            "the entropy estimate is the analytic argument in AUDIT.md."
        ),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
