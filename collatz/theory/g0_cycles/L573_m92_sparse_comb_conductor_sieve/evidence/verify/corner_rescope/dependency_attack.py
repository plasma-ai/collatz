#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Exhibit L573's strict report-contract part-(e) failure."""

from __future__ import annotations

import argparse
from hashlib import sha256
from pathlib import Path
import subprocess


EXTERNAL = ("L2", "L119", "L183", "L229", "L370")
# Exact verdict-time parent ledger recorded in corner_rescope_report.md.
# Not rerun; the text of that date is not retained.
PARENT_COMMIT = "2026-07-30T13:44:31Z"


def ledger_rows(markdown: str) -> dict[str, tuple[str, int]]:
    rows: dict[str, tuple[str, int]] = {}
    wanted = set(EXTERNAL) | {"L573", "L575"}
    for line in markdown.splitlines():
        if not line.startswith("| L"):
            continue
        cells = [
            cell.strip()
            for cell in line.strip().strip("|").rsplit("|", 5)
        ]
        if len(cells) != 6:
            continue
        claim_id = cells[0].split("|", 1)[0].strip()
        if claim_id not in wanted:
            continue
        status = cells[2]
        tier = int(cells[3])
        rows[claim_id] = (status, tier)
    missing = wanted - rows.keys()
    if missing:
        raise RuntimeError(f"missing ledger rows: {sorted(missing)}")
    return rows


def subject1_verdict(report: str) -> str:
    start = report.index("## Subject 1 — L575")
    stop = report.index("## Subject 2 — L573")
    section = report[start:stop]
    if "**Verdict: refuted-as-stated**" in section:
        return "refuted-as-stated"
    if "**Verdict: refutation-failed**" in section:
        return "refutation-failed"
    raise RuntimeError("subject-1 verdict not found in report")


def part_e_fails(l575_tier: int, batch_verdict: str) -> bool:
    current_reading_fails = l575_tier < 1
    batch_reading_fails = batch_verdict != "refutation-failed"
    return current_reading_fails and batch_reading_fails


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--parent-branch", default=PARENT_COMMIT)
    parser.add_argument(
        "--report",
        type=Path,
        default=Path(
            "collatz/theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope_report.md"
        ),
    )
    parser.add_argument("--controls", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.repo_root.resolve()
    tip = subprocess.run(
        ["git", "-C", str(root), "rev-parse", args.parent_branch],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        # Hang guard on the git helper, not on the mathematics.
        timeout=30,
    ).stdout.strip()
    ledger_bytes = subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "show",
            f"{args.parent_branch}:math/lemmas.md",
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        # Hang guard on the git helper, not on the mathematics.
        timeout=60,
    ).stdout
    rows = ledger_rows(ledger_bytes.decode())
    report_path = args.report
    if not report_path.is_absolute():
        report_path = root / report_path
    verdict = subject1_verdict(report_path.read_text())
    external_clear = all(
        rows[row][0] == "proved" and rows[row][1] >= 1 for row in EXTERNAL
    )
    failure = part_e_fails(rows["L575"][1], verdict)
    print(f"parent_tip={tip}")
    print(f"ledger_sha256={sha256(ledger_bytes).hexdigest()}")
    print(f"external_rows={{{', '.join(f'{r}:{rows[r]}' for r in EXTERNAL)}}}")
    print(f"L575={rows['L575']}; batch_subject1_verdict={verdict}")
    if not external_clear:
        print("ATTACK INCONCLUSIVE: an external dependency is not clear")
        return 1
    if not failure:
        print("ATTACK FAILURE: strict L575 dependency unexpectedly clears")
        return 1
    print(
        "REFUTATION EXHIBITED: part (e) fails in both readings "
        "(L575 is tier 0 live and subject 1 is refuted-as-stated)"
    )
    print(
        "scope=the L575 fence/caps survived and inform this result, but the "
        "batch rule forbids a failed row from supporting L573"
    )
    if args.controls:
        hypothetical_failure = part_e_fails(1, "refutation-failed")
        if hypothetical_failure:
            print("CONTROL FAILURE: promoted-and-passed L575 still triggers")
            return 1
        print(
            "CONTROL FLIPPED  tier-1, refutation-failed L575 clears the "
            "same dependency predicate"
        )
        print("ALL PLANTED CONTROLS FLIPPED")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, subprocess.SubprocessError, ValueError) as error:
        print(f"DEPENDENCY ATTACK FAILURE: {error}")
        raise SystemExit(1)
