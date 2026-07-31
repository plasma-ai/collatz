#!/usr/bin/env python3
"""Classify the addendum's explicit L618(ii) premise in frozen/live ledgers."""

from __future__ import annotations

import argparse
from pathlib import Path


def row(ledger: Path, claim_id: str) -> tuple[str, str]:
    matches = [line for line in ledger.read_text().splitlines() if line.startswith(f"| {claim_id} ")]
    if len(matches) != 1:
        raise AssertionError(f"expected one {claim_id} row in {ledger}, found {len(matches)}")
    # Statements contain escaped Markdown vertical bars, so parse the stable
    # six-field table tail from the right rather than splitting the whole row.
    cells = [cell.strip() for cell in matches[0].rsplit("|", 6)]
    # statement-prefix, area, status, tier, kernel, link, empty
    return cells[2], cells[3]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--page", required=True, type=Path)
    parser.add_argument("--frozen-ledger", required=True, type=Path)
    parser.add_argument("--live-ledger", required=True, type=Path)
    args = parser.parse_args()
    page = args.page.read_text()
    if "By\nL618(ii)" not in page and "By L618(ii)" not in page:
        raise AssertionError("explicit L618(ii) consumption surface missing")
    frozen = row(args.frozen_ledger, "L618")
    live = row(args.live_ledger, "L618")
    if "stale" in live[0].lower():
        raise AssertionError(f"live L618 is stale: {live}")
    print(f"DEPENDENCY L618 frozen_status={frozen[0]!r} frozen_tier={frozen[1]!r}")
    print(f"DEPENDENCY L618 live_status={live[0]!r} live_tier={live[1]!r}")
    if live[1] in ("", "0"):
        print("DEPENDENCY_REFUTATION explicit L618(ii) premise is below tier 1 in the live ledger")
    else:
        print("DEPENDENCY_CLEARED live L618 is at tier >= 1; residual page refutation remains")


if __name__ == "__main__":
    main()
