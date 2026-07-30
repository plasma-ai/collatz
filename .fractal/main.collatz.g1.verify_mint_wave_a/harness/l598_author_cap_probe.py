#!/usr/bin/env python3
"""Bounded direct probe for L598's frozen NBT-Q cap-exhaustion defect.

The probe runs the pinned author control at an explicitly small step cap,
independently counts streams that end without reaching the (d,m)=(1,1)
anchor, and goes RED exactly when the author control nevertheless reports
GREEN.  This is supplemental frozen-code attack evidence, not the disjoint
mathematical reproduction in l598_bank_trio.py.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def load_author(path: Path):
    spec = importlib.util.spec_from_file_location("l598_pinned_nbtq", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def author_seed_set(seed_max: int) -> set[int]:
    seeds = set(range(1, seed_max, 2))
    for N in range(3, 201):
        for offset in (1, 3, 5):
            seed = (1 << N) - offset
            if seed >= 1 and seed % 2:
                seeds.add(seed)
    return seeds


def parse_first_json(text: str) -> dict:
    start = text.find("{")
    if start < 0:
        raise ValueError("author output contains no JSON object")
    value, _ = json.JSONDecoder().raw_decode(text[start:])
    if not isinstance(value, dict):
        raise ValueError("author JSON payload is not an object")
    return value


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--author-file", type=Path, required=True)
    parser.add_argument("--step-cap", type=int, default=100)
    parser.add_argument("--seed-max", type=int, default=100_000)
    parser.add_argument("--m-max", type=int, default=2000)
    parser.add_argument("--g-max", type=int, default=64)
    parser.add_argument("--d-max", type=int, default=400)
    args = parser.parse_args()
    if min(
        args.step_cap,
        args.seed_max,
        args.m_max,
        args.g_max,
        args.d_max,
    ) < 1:
        raise SystemExit("all bounds must be positive")

    author = load_author(args.author_file)
    exhausted: list[int] = []
    for seed in sorted(author_seed_set(args.seed_max)):
        stream = list(author.anchor_stream(seed, args.step_cap))
        if not stream or stream[-1][1:] != (1, 1):
            exhausted.append(seed)

    with tempfile.TemporaryDirectory(prefix="l598_cap_probe_") as tmp:
        out_json = Path(tmp) / "author.json"
        command = [
            sys.executable,
            str(args.author_file),
            "--m-max",
            str(args.m_max),
            "--g-max",
            str(args.g_max),
            "--d-max",
            str(args.d_max),
            "--seed-max",
            str(args.seed_max),
            "--step-cap",
            str(args.step_cap),
            "--json",
            str(out_json),
        ]
        proc = subprocess.run(command, capture_output=True, text=True, check=False)
        payload = parse_first_json(proc.stdout)

    author_green = (
        proc.returncode == 0
        and "NBTQ CONTROL RESULT GREEN" in proc.stdout
        and payload.get("failure_count") == 0
    )
    defect = bool(exhausted) and author_green
    print("L598 PINNED AUTHOR CAP PROBE")
    print(f"step_cap={args.step_cap} seed_max={args.seed_max}")
    print(
        f"exhausted_streams={len(exhausted)} "
        f"first_exhausted={exhausted[:5]}"
    )
    print(
        "author_summary "
        f"exit={proc.returncode} green={author_green} "
        f"all_hops={payload.get('Q4_all_hops')} "
        f"frozen_hops={payload.get('Q4_frozen_hops')} "
        f"longest={payload.get('Q4_longest_nonincreasing_run')} "
        f"M1={payload.get('M1_nonfrozen_hops_violating_NBTF')}"
    )
    if defect:
        print(
            "FAIL author accepted cap-truncated streams as a complete GREEN census"
        )
    print("failure_count=" + ("1" if defect else "0"))
    print("L598 AUTHOR CAP PROBE RESULT " + ("RED" if defect else "GREEN"))
    return 1 if defect else 0


if __name__ == "__main__":
    raise SystemExit(main())
