#!/usr/bin/env python3
"""Validate the preserved derivative of the sole live-ledger read."""

from __future__ import annotations

import argparse
from pathlib import Path


TIP = "019f03137a4d3ed1b31b8a8a7550edd2dd9689b9"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--snapshot",
        type=Path,
        default=Path(__file__).resolve().parent / "dependency_snapshot.tsv",
    )
    parser.add_argument("--mutate-status", action="store_true")
    args = parser.parse_args()
    lines = args.snapshot.read_text().splitlines()
    if lines[0] != f"parent_tip\t{TIP}":
        raise AssertionError("dependency parent tip changed")
    header = lines[1].split("\t")
    rows = [dict(zip(header, line.split("\t"))) for line in lines[2:]]
    by_id = {row["claim"]: row for row in rows}
    if args.mutate_status:
        by_id["L370"]["status"] = "open"
    for claim in ("L119", "L183", "L229", "L230", "L370", "L371"):
        row = by_id[claim]
        if row["status"] != "proved" or row["tier"] != "1" or row["stale"] != "no":
            raise AssertionError(f"load-bearing dependency failed: {row}")
    if by_id["L118"]["role"].startswith("historical") is False:
        raise AssertionError("L118 non-premise classification missing")
    if by_id["L526"]["status"] != "open" or "target" not in by_id["L526"]["role"]:
        raise AssertionError("L526 target classification missing")
    print(
        "PASS dependency_inventory parent tip "
        f"{TIP}; L119/L183/L229/L230/L370/L371 proved, recorded standing 1, "
        "no stale mark; L118 historical non-premise; L526 open target"
    )


if __name__ == "__main__":
    main()
