#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Evaluate L574 report-contract part (e) from the sanctioned live ledger."""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from common import CheckFailure, frozen_claim, require


def git_text(repo_root: Path, *arguments: str) -> str:
    completed = subprocess.run(
        ["git", *arguments],
        cwd=repo_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
        # Hang guard on the git helper, not on the mathematics.
        timeout=120,
    )
    require(
        completed.returncode == 0,
        "git command failed: " + completed.stderr.strip(),
    )
    return completed.stdout


def ledger_row(ledger: str, claim_id: str) -> str:
    prefix = f"| {claim_id} |"
    rows = [line for line in ledger.splitlines() if line.startswith(prefix)]
    require(len(rows) == 1, f"expected one live-ledger row for {claim_id}")
    return rows[0]


def tier_and_stale(row: str) -> tuple[int, bool]:
    match = re.search(
        r"\| g0_cycles \| (?P<status>[^|]+) \| (?P<tier>[^|]+) \|",
        row,
    )
    require(match is not None, "could not parse g0_cycles ledger suffix")
    tier_text = match.group("tier").strip()
    require(tier_text.isdigit(), f"non-numeric tier {tier_text!r}")
    return int(tier_text), "stale" in row.lower()


def subject_one_verdict(report: str) -> str:
    require("## Subject 1 — L575" in report, "subject-1 report section missing")
    start = report.index("## Subject 1 — L575")
    end = report.index("## Subject 2 — L573", start)
    section = report[start:end]
    match = re.search(
        r"\*\*Verdict:\s*(refutation-failed|refuted-as-stated)",
        section,
    )
    require(match is not None, "full subject-1 verdict word not found")
    return match.group(1)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--parent-branch", required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    report = args.report.resolve().read_text()

    parent_tip = git_text(repo_root, "rev-parse", args.parent_branch).strip()
    ledger = git_text(
        repo_root,
        "show",
        f"{args.parent_branch}:math/lemmas.md",
    )
    ledger_digest = hashlib.sha256(ledger.encode()).hexdigest()

    with tempfile.TemporaryDirectory(prefix="l574_dependency_") as temporary:
        claim, _ = frozen_claim(repo_root, Path(temporary) / "archive")
        card = (claim / "_index.md").read_text()
        match = re.search(r"^depends_on:\s*\[([^\]]*)\]$", card, re.MULTILINE)
        require(match is not None, "frozen depends_on row not found")
        dependencies = tuple(
            item.strip() for item in match.group(1).split(",") if item.strip()
        )
        require(
            dependencies == ("L2", "L229", "L370", "L575"),
            f"unexpected frozen dependencies {dependencies}",
        )

    states: dict[str, tuple[int, bool]] = {}
    for claim_id in dependencies:
        states[claim_id] = tier_and_stale(ledger_row(ledger, claim_id))
    require(
        all(
            tier >= 1 and not stale
            for claim_id, (tier, stale) in states.items()
            if claim_id != "L575"
        ),
        f"an external non-L575 dependency fails part (e): {states}",
    )

    l575_tier, l575_stale = states["L575"]
    batch_verdict = subject_one_verdict(report)
    if args.controls:
        l575_tier, l575_stale = 1, False
        batch_verdict = "refutation-failed"

    current_clear = l575_tier >= 1 and not l575_stale
    batch_clear = batch_verdict == "refutation-failed"

    if args.controls:
        require(current_clear and batch_clear, "hypothetical passing input did not clear")
        print(
            "CONTROL FLIPPED: tier-1 unstaled L575 plus a "
            "refutation-failed subject-1 verdict clears both readings"
        )
    else:
        require(
            not current_clear and not batch_clear,
            "the expected two part-(e) failures were not both exhibited",
        )
        print("DEPENDENCY REFUTATION EXHIBITED: L574 fails part (e) in both readings")
        print(
            f"current-ledger: L575 tier={l575_tier}, stale={l575_stale}; "
            "tier >= 1 required"
        )
        print(
            f"batch-internal: subject-1 verdict={batch_verdict}; "
            "the cited row itself did not pass"
        )

    print(f"parent_tip={parent_tip}")
    print(f"live_ledger_sha256={ledger_digest}")
    print(
        "external_dependencies="
        + ", ".join(
            f"{claim_id}:tier{tier}{'/stale' if stale else ''}"
            for claim_id, (tier, stale) in states.items()
            if claim_id != "L575"
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CheckFailure as error:
        print(f"FAIL  {error}", file=sys.stderr)
        raise SystemExit(1)
