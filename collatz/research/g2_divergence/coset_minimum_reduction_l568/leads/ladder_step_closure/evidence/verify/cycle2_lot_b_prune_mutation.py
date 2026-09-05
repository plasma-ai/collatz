#!/usr/bin/env python3
"""Mutation audit for STEPCL's claimed full PRUNE census carrier.

The frozen census driver computes and prints data but has no read-back gate for
the claimed 38-row census or its six deep C1 rows.  This leg deletes every deep
row in a scratch copy.  The mutated driver still exits zero and writes ``done``;
that is the evidence-gating finding.  ``--control add_gate`` inserts the missing
row-count gate and must make this expected-finding leg fail.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


REL = Path("math/g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", type=Path, required=True)
    parser.add_argument("--scratch-dir", type=Path, required=True)
    parser.add_argument("--control", choices=("none", "add_gate"), default="none")
    args = parser.parse_args()

    source = args.artifact_root / REL / "prune_census.py"
    work = args.scratch_dir / "lot_b_prune_mutant"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    mutant = work / "prune_census.py"
    text = source.read_text(encoding="utf-8")
    old = '        if rep["divisors"]:\n            reports.append(rep)'
    new = '        if False and rep["divisors"]:\n            reports.append(rep)'
    if text.count(old) != 1:
        print("RESULT=FAIL mutation site not unique")
        return 1
    text = text.replace(old, new)
    if args.control == "add_gate":
        gate_site = '    (out / "prune_census.json").write_text(json.dumps(reports, indent=1))'
        gate = (
            '    if len(reports) != 38:\n'
            '        print(f"FAIL census row count: {len(reports)} != 38")\n'
            '        sys.exit(1)\n'
            + gate_site
        )
        if text.count(gate_site) != 1:
            print("RESULT=FAIL gate insertion site not unique")
            return 1
        text = text.replace(gate_site, gate)
    mutant.write_text(text, encoding="utf-8")

    output = work / "output"
    command = [
        sys.executable,
        "-B",
        str(mutant),
        "--out",
        str(output),
        "--depth",
        "46",
        "--bound",
        "100000",
        "--bound-recorded",
        "1000000",
    ]
    try:
        run = subprocess.run(
            command,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=60,
            check=False,
        )
    except subprocess.TimeoutExpired:
        print("RESULT=FAIL mutated census exhausted the 60-second cap")
        return 1
    print(run.stdout, end="")
    rows = json.loads((output / "prune_census.json").read_text(encoding="utf-8")) if (
        output / "prune_census.json"
    ).exists() else []
    printed_pairs = len(re.findall(r"^\([0-9]+, [0-9]+\)->", run.stdout, flags=re.M))
    defect = (
        run.returncode == 0
        and "done; JSON written" in run.stdout
        and printed_pairs == 7
        and len(rows) == 7
        and "38 reported" not in run.stdout
    )
    print(
        f"MUTATION child_status={run.returncode} printed_pairs={printed_pairs} "
        f"json_rows={len(rows)} claimed_rows=38"
    )
    if not defect:
        print("RESULT=FAIL missing-count mutation no longer exits green")
        return 1
    print("RESULT=PASS full-census clauses are not exit-determining")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
