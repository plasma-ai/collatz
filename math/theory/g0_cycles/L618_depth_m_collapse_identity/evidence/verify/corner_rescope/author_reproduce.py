#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Reproduce frozen L618 author evidence from a fresh git archive."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys

from common import (
    Audit,
    CLAIM,
    CheckFailure,
    PIN,
    git_archive,
    git_bytes,
    require,
    safe_extract,
)


EVIDENCE = f"{CLAIM}/evidence"
MAIN = f"{EVIDENCE}/main.py"
REPORT = f"{EVIDENCE}/output/report.json"
VERSION = f"{EVIDENCE}/output/python_version.txt"


def run(args: argparse.Namespace) -> int:
    repo_root = args.repo_root.resolve()
    out_dir = args.out_dir.resolve()
    extraction = out_dir / "author_archive"
    out_dir.mkdir(parents=True, exist_ok=True)

    frozen_report = git_bytes(repo_root, PIN, REPORT)
    frozen_version = git_bytes(repo_root, PIN, VERSION)
    archive = git_archive(repo_root, PIN, [EVIDENCE])
    safe_extract(archive, extraction)

    main_path = extraction / MAIN
    require(main_path.is_file(), f"archive omitted {MAIN}")
    result = subprocess.run(
        [sys.executable, "-u", str(main_path)],
        cwd=main_path.parent,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    print("--- frozen author stdout ---")
    print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")

    generated_report = (extraction / REPORT).read_bytes()
    generated_version = (extraction / VERSION).read_bytes()
    pass_rows = [
        line for line in result.stdout.splitlines() if line.startswith("PASS  ")
    ]

    audit = Audit()
    audit.check(
        "Author process exits 0",
        result.returncode == 0,
        f"returncode={result.returncode}",
    )
    audit.check(
        "Author stdout has exactly 16 PASS rows and terminal marker",
        len(pass_rows) == 16 and "ALL 16 CHECKS PASSED" in result.stdout,
        f"pass_rows={len(pass_rows)}",
    )
    audit.check(
        "Regenerated report.json is byte-identical to frozen output",
        generated_report == frozen_report,
        f"bytes={len(generated_report)}",
    )
    # The interpreter version is an environment fact, not a mathematical
    # output: record the regenerated and frozen versions without comparing.
    print(
        "INFO  python_version.txt regenerated="
        f"{generated_version.decode().strip()} "
        f"frozen={frozen_version.decode().strip()}"
    )
    audit.finish("L618 AUTHOR REPRODUCTION: ALL REAL LEGS PASS")

    if args.controls:
        controls = Audit()
        controls.check(
            "CONTROL FLIPPED author count: false expectation of 17 is rejected",
            len(pass_rows) != 17,
            f"actual={len(pass_rows)}",
        )
        doctored_report = frozen_report + b"\n"
        controls.check(
            "CONTROL FLIPPED author report: one-byte report mutation is rejected",
            generated_report != doctored_report,
            f"bytes={len(generated_report)}; mutant={len(doctored_report)}",
        )
        controls.finish("L618 AUTHOR REPRODUCTION: ALL CONTROLS FLIPPED")

    summary = {
        "pin": PIN,
        "returncode": result.returncode,
        "pass_rows": len(pass_rows),
        "terminal": "ALL 16 CHECKS PASSED",
        "python_version": generated_version.decode().strip(),
        "frozen_python_version": frozen_version.decode().strip(),
    }
    summary_path = out_dir / "author_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"INFO  summary={summary_path}")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--controls", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    try:
        raise SystemExit(run(parse_args()))
    except CheckFailure as error:
        print(f"HARNESS FAILURE: {error}")
        raise SystemExit(1)
