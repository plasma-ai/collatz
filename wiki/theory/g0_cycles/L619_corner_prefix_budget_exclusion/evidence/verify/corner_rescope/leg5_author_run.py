#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Extract and grade the frozen L619 author evidence reproducibly."""

from __future__ import annotations

import argparse
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tarfile

# Not rerun; the text of that date is not retained.
PIN = "2026-07-30T13:18:49Z"
CLAIM = "math/g0_cycles/L619_corner_prefix_budget_exclusion"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()

    root = pathlib.Path(args.repo_root).resolve()
    out = pathlib.Path(args.out_dir).resolve()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    archive = subprocess.run(
        ["git", "archive", PIN, CLAIM, "math/lemmas.md"],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as tf:
        tf.extractall(out, filter="data")

    claim = out / CLAIM
    driver = claim / "evidence/main.py"
    run = subprocess.run(
        [sys.executable, str(driver)],
        cwd=out,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    print(run.stdout, end="")

    evidence_card = (claim / "evidence/_index.md").read_text()
    claim_card = (claim / "_index.md").read_text()
    ledger = (out / "math/lemmas.md").read_text()
    advertised_match = re.search(r"all ([0-9]+) pass", evidence_card)
    advertised = int(advertised_match.group(1)) if advertised_match else -1
    if args.control:
        advertised += 1

    pass_rows = len(re.findall(r"^PASS  ", run.stdout, flags=re.MULTILINE))
    fail_rows = len(re.findall(r"^FAIL  ", run.stdout, flags=re.MULTILINE))
    summary_match = re.search(r"^([0-9]+)/([0-9]+) checks passed$", run.stdout, re.M)
    result = json.loads((claim / "evidence/output/result.json").read_text())

    metadata_expected = {
        "words": "32764 words",
        "prefixes": "458748 prefixes, 130913 equality cases",
        "orbit identities": "163840 identity checks",
    }
    metadata_ok = all(text in run.stdout for text in metadata_expected.values())
    card_counts_ok = all(
        text in evidence_card
        for text in ("32,764 binary words", "458,748 prefixes", "130,913")
    )
    summary_ok = bool(
        summary_match
        and int(summary_match.group(1)) == 16
        and int(summary_match.group(2)) == 16
    )

    card_lines = claim_card.splitlines()
    statement_start = card_lines.index("statement: |") + 1
    statement_end = next(
        i
        for i in range(statement_start, len(card_lines))
        if card_lines[i].startswith("status:")
    )
    card_statement = " ".join(
        " ".join(line[2:].split())
        for line in card_lines[statement_start:statement_end]
    )
    ledger_line = next(
        line for line in ledger.splitlines() if line.startswith("| L619 |")
    )
    ledger_match = re.match(
        r"^\| L619 \| (.*) \| g0_cycles \| proved \| 0 \|  \| "
        r"\[L619_corner_prefix_budget_exclusion\]",
        ledger_line,
    )
    ledger_statement = " ".join(ledger_match.group(1).split()) if ledger_match else ""
    statement_match = card_statement == ledger_statement

    ok = (
        run.returncode == 0
        and advertised == pass_rows == len(result) == 16
        and fail_rows == 0
        and all(item["pass"] for item in result)
        and summary_ok
        and metadata_ok
        and card_counts_ok
        and statement_match
    )

    print(
        "L619 LEG5 author reproducibility:",
        f"advertised={advertised}, PASS={pass_rows}, FAIL={fail_rows},",
        f"json_rows={len(result)}, metadata_ok={metadata_ok},",
        f"card_counts_ok={card_counts_ok}, statement_match={statement_match}",
    )
    if ok:
        print("REAL LEG PASS")
        return 0
    if args.control:
        print("CONTROL FLIPPED: advertised PASS count shifted by +1")
    else:
        print("REAL LEG FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
