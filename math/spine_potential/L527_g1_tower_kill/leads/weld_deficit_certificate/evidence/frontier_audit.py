#!/usr/bin/env python3
"""Audit the exact-search frontier from preserved shard manifests.

This fast audit does not replace the expensive sweeps.  It checks their
source hash, contiguous shard coverage, exact odd counts, zero-skip claims,
and absence of hit-cap saturation; then it independently replays every
reported hit with verify_witness.py's step-by-step Python implementation.

The expensive computations themselves are reproduced by full_frontier.sh,
which invokes run_parallel_search.py on the six pinned segments.

The C sweep stops at the first 1 and uses Q=0 as its terminal sentinel;
the omitted 1,2 tail gives that last anchor Q=1. Every production threshold
is at least 13, so both values fail strict compliance, and the terminal
anchor's score already dominates the omitted tail. Witness classification
and every earlier Q are therefore exact. The independent Python replay
normalizes the terminal value to 1.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from verify_witness import summary


SEARCHES = [
    ("search_v13_20m.json", 1, 20_000_001, 13),
    ("search_v13_5b.json", 20_000_001, 5_000_000_000, 13),
    ("search_v16_20b.json", 5_000_000_000, 20_000_000_000, 16),
    ("search_v19_60b.json", 20_000_000_000, 60_000_000_000, 19),
    ("search_v22_100b.json", 60_000_000_000, 100_000_000_000, 22),
    ("search_v22_200b.json", 100_000_000_000, 200_000_000_000, 22),
]

EXPECTED_BEST = {
    13: 173_715_739,
    14: 173_715_739,
    15: 504_856_617,
    16: 11_333_377_767,
    17: 11_333_377_767,
    18: 11_333_377_767,
    19: 41_308_974_939,
    20: 41_308_974_939,
    21: 41_308_974_939,
}


def odd_count(start: int, end: int) -> int:
    return end // 2 - start // 2


def main() -> None:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--search-dir", type=Path, default=here / "output",
    )
    parser.add_argument(
        "--source", type=Path, default=here / "search_witness.c",
    )
    parser.add_argument(
        "--output", type=Path, default=here / "output" / "frontier_audit.json",
    )
    args = parser.parse_args()

    source_hash = hashlib.sha256(args.source.read_bytes()).hexdigest()
    audited = []
    verified_hits: list[dict[str, object]] = []

    for name, start, end, threshold in SEARCHES:
        data = json.loads((args.search_dir / name).read_text())
        assert (data["start"], data["end"], data["threshold"]) == (
            start, end, threshold,
        )
        assert data["source_sha256"] == source_hash
        assert data["odd_checked"] == odd_count(start, end)
        assert data["skipped_bound"] == 0
        assert data["skipped_invariant"] == 0
        assert data["skipped_u128_overflow"] == 0

        shards = data["shard_results"]
        assert shards[0]["start"] == start and shards[-1]["end"] == end
        assert all(
            shards[i]["end"] == shards[i + 1]["start"]
            for i in range(len(shards) - 1)
        )
        assert sum(int(row["odd_checked"]) for row in shards) == odd_count(
            start, end
        )
        # A shard emits at most 256 hits in these runs.  Strict inequality
        # proves no output list was truncated at that cap.
        assert all(len(row["hits"]) < 256 for row in shards)

        for reported in data["hits"]:
            got = summary(int(reported["seed"]), threshold)
            assert got["bitlength"] == reported["bitlength"]
            assert got["compliant_prefix"] == reported["compliant_prefix"]
            assert got["post_tape_compliant"] == reported["post_tape_compliant"]
            assert got["post_tape_compliant"] >= 2
            post = got["post_tape_rows"]
            for actual, expected in zip(
                post[:2], (reported["first"], reported["second"])
            ):
                assert actual["clock"] == expected["clock"]
                assert actual["depth"] == expected["depth"]
                assert actual["Q"] == expected["Q"]
            verified_hits.append(got)

        audited.append({
            "file": name,
            "start": start,
            "end": end,
            "threshold": threshold,
            "odd_checked": data["odd_checked"],
            "hits": len(data["hits"]),
        })

    best: dict[str, int] = {}
    for V, expected in EXPECTED_BEST.items():
        candidates = [
            int(row["seed"])
            for row in verified_hits
            if int(row["max_two_anchor_threshold"]) >= V
        ]
        assert candidates and min(candidates) == expected
        best[str(V)] = expected

    assert all(
        int(row["max_two_anchor_threshold"]) < 22 for row in verified_hits
    )
    assert sum(row["odd_checked"] for row in audited if row["threshold"] == 22) == (
        70_000_000_000
    )
    assert sum(row["hits"] for row in audited if row["threshold"] == 22) == 0

    payload = {
        "status": "PASS",
        "source_sha256": source_hash,
        "searches": audited,
        "verified_hit_count": len(verified_hits),
        "least_seed_by_threshold": best,
        "threshold_22_dry_below": 200_000_000_000,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(
        "PASS: six contiguous sweep segments, every hit independently replayed; "
        "frontier through V=21 and V=22 dry below 200000000000"
    )
    print(f"WROTE {args.output}")


if __name__ == "__main__":
    main()
