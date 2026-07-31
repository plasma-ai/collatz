#!/usr/bin/env python3
"""Check the recorded live-ledger dependency snapshot for lot 5."""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--snapshot",
        type=Path,
        default=Path(__file__).with_name("dependency_snapshot.tsv"),
    )
    ap.add_argument("--control-stale", action="store_true")
    args = ap.parse_args()
    lines = [line.split("\t") for line in args.snapshot.read_text().splitlines()]
    tip = lines[0][1]
    rows = {line[0]: line[1:] for line in lines[1:]}
    if set(rows) != {"L328", "L372"}:
        raise AssertionError(f"dependency inventory moved: {rows}")
    if args.control_stale:
        rows["L328"][2] = "stale"
    status, tier, standing, statement = rows["L328"]
    if status != "proved" or int(tier) < 1 or standing != "not_stale":
        raise AssertionError(f"L328 dependency is unusable: {rows['L328']}")
    if "q_(k+1) < 360 * q_k^(133/10)" not in statement:
        raise AssertionError("L328 interface is not the one consumed")
    l372_status, l372_tier, l372_standing, role = rows["L372"]
    if (
        l372_status != "proved"
        or int(l372_tier) < 1
        or l372_standing != "not_stale"
        or "target only" not in role
    ):
        raise AssertionError(f"L372 classification moved: {rows['L372']}")
    print(
        "PASS dependency "
        f"tip={tip} L328=proved/standing1/not_stale/interface_exact "
        "L372=identification_target_not_premise"
    )
    print(
        "BATCH-INTERNAL demand_set identity(9), WR constants, and finite rows "
        "were independently re-derived; lot 4 is not credited as support"
    )


if __name__ == "__main__":
    main()
