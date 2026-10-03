#!/usr/bin/env python3
# evidence: entry historical 2026-07-31
"""Check that the licensed repair diff stayed inside its licensed surfaces."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

BASE = "f5846e4a723a0204af3de740b1ea7deb75f726ec"
PIN = "5204a79cc259b282121763f233f2bc7486dde708"
SUBJECT = "math/g0_cycles/L587_single_seam_shell_all_magnitudes"
ALLOWED = {
    f"{SUBJECT}/_index.md",
    f"{SUBJECT}/evidence/cover/main.py",
    f"{SUBJECT}/evidence/mag2_census/main.py",
    f"{SUBJECT}/evidence/verify/_index.md",
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    proc = subprocess.run(
        ["git", "-C", str(args.repo.resolve()), "diff", "--name-only", BASE, PIN, "--", SUBJECT],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    )
    changed = {line for line in proc.stdout.splitlines() if line}
    if args.control:
        changed.add(f"{SUBJECT}/_proof.md")
    print("CHANGED_FILES=" + ",".join(sorted(changed)))
    print("ALLOWED_FILES=" + ",".join(sorted(ALLOWED)))
    ok = changed == ALLOWED
    print(f"{'PASS' if ok else 'FAIL'} LICENSE_BREADTH")
    print("VERDICT=" + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
