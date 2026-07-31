#!/usr/bin/env python3
"""Dual-ledger check for the load-bearing rows named by lot 6."""

from __future__ import annotations

import argparse
from pathlib import Path


def row(ledger: str, claim: str) -> list[str]:
    prefix = f"| {claim} |"
    hits = [line for line in ledger.splitlines() if line.startswith(prefix)]
    if len(hits) != 1:
        raise AssertionError((claim, len(hits)))
    return [cell.strip() for cell in hits[0].strip().strip("|").split("|")]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--frozen-ledger", type=Path, required=True)
    ap.add_argument("--live-ledger", type=Path, required=True)
    args = ap.parse_args()
    frozen = args.frozen_ledger.read_text()
    live = args.live_ledger.read_text()
    for claim, minimum in (("L2", 2), ("L229", 1)):
        states = []
        for label, text in (("frozen", frozen), ("live", live)):
            cells = row(text, claim)
            status, tier = cells[3], int(cells[4])
            if status != "proved" or tier < minimum or "stale" in " ".join(cells).lower():
                print("DEPENDENCY_FAIL", label, claim, status, tier)
                return 1
            states.append(f"{label}=proved/{tier}")
        print(f"DEPENDENCY_PASS {claim} {' '.join(states)}")
    l526 = row(live, "L526")
    print(f"DEPENDENCY_TARGET L526 status={l526[3]} tier={l526[4] or 'none'} (target, not premise)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
