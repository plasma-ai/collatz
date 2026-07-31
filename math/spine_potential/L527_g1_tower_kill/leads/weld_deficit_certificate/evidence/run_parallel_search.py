#!/usr/bin/env python3
"""Compile, shard, execute, and aggregate the exact C witness search."""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time


def run_shard(
    binary: Path,
    start: int,
    end: int,
    threshold: int,
    path: Path,
    max_hits: int,
) -> dict[str, object]:
    proc = subprocess.run(
        [
            str(binary),
            str(start),
            str(end),
            str(threshold),
            str(path),
            str(max_hits),
        ],
        check=False,
        text=True,
        capture_output=True,
    )
    if proc.returncode:
        raise RuntimeError(
            f"shard [{start},{end}) failed ({proc.returncode}):\n"
            f"{proc.stdout}\n{proc.stderr}"
        )
    data = json.loads(path.read_text())
    data["stdout"] = proc.stdout.strip()
    data["stderr"] = proc.stderr.strip()
    return data


def main() -> None:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--threshold", type=int, required=True)
    parser.add_argument("--shards", type=int, default=max(1, os.cpu_count() or 1))
    parser.add_argument("--max-hits-per-shard", type=int, default=128)
    parser.add_argument("--source", type=Path, default=here / "search_witness.c")
    parser.add_argument(
        "--output",
        type=Path,
        default=here / "output" / "parallel_search.json",
    )
    args = parser.parse_args()
    if not (1 <= args.start < args.end):
        raise SystemExit("require 1 <= --start < --end")
    if args.threshold < 1 or args.shards < 1 or args.max_hits_per_shard < 1:
        raise SystemExit("threshold, shards, and max hits must be positive")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    shard_dir = args.output.with_suffix("").with_name(args.output.stem + "_shards")
    shard_dir.mkdir(parents=True, exist_ok=True)
    binary = shard_dir / "search_witness.bin"
    compile_cmd = [
        "cc",
        "-O3",
        "-Wall",
        "-Wextra",
        "-Werror",
        "-o",
        str(binary),
        str(args.source),
    ]
    subprocess.run(compile_cmd, check=True)

    width = args.end - args.start
    ranges = []
    for i in range(args.shards):
        lo = args.start + width * i // args.shards
        hi = args.start + width * (i + 1) // args.shards
        ranges.append((lo, hi))

    begun = time.monotonic()
    results: list[dict[str, object]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.shards) as pool:
        futures = {
            pool.submit(
                run_shard,
                binary,
                lo,
                hi,
                args.threshold,
                shard_dir / f"shard_{i:02d}.json",
                args.max_hits_per_shard,
            ): i
            for i, (lo, hi) in enumerate(ranges)
        }
        indexed = []
        for future in concurrent.futures.as_completed(futures):
            indexed.append((futures[future], future.result()))
        results = [row for _, row in sorted(indexed)]
    elapsed = time.monotonic() - begun

    hits = [
        hit
        for result in results
        for hit in result["hits"]  # type: ignore[index]
    ]
    hits.sort(key=lambda row: row["seed"])
    payload = {
        "source": args.source.name,
        "source_sha256": hashlib.sha256(args.source.read_bytes()).hexdigest(),
        "compile_command": compile_cmd,
        "start": args.start,
        "end": args.end,
        "threshold": args.threshold,
        "shards": args.shards,
        "elapsed_seconds": elapsed,
        "odd_checked": sum(int(r["odd_checked"]) for r in results),
        "skipped_bound": sum(int(r["skipped_bound"]) for r in results),
        "skipped_invariant": sum(int(r["skipped_invariant"]) for r in results),
        "skipped_u128_overflow": sum(
            int(r["skipped_u128_overflow"]) for r in results
        ),
        "hits": hits,
        "shard_results": results,
    }
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(
        f"range=[{args.start},{args.end}) V={args.threshold} "
        f"odd_checked={payload['odd_checked']} shards={args.shards} "
        f"elapsed={elapsed:.3f}s hits={len(hits)}"
    )
    for hit in hits[:50]:
        print(
            f"HIT seed={hit['seed']} bits={hit['bitlength']} "
            f"post={hit['post_tape_compliant']} "
            f"first={hit['first']} second={hit['second']}"
        )
    if len(hits) > 50:
        print(f"... {len(hits) - 50} additional hits in JSON")
    print(f"WROTE {args.output}")


if __name__ == "__main__":
    main()
