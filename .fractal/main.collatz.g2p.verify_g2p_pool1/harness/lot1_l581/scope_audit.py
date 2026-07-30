#!/usr/bin/env python3
"""Reproduce the L581 evidence-count and infinite-scope defects exactly."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--author-root", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=int, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not (1 <= args.timeout_seconds <= 600):
        raise SystemExit("timeout-seconds must lie in [1,600]")
    main_py = args.author_root / "evidence" / "main.py"
    evidence_card = args.author_root / "evidence" / "_index.md"
    proof = args.author_root / "_proof.md"
    for path in (main_py, evidence_card, proof):
        if not path.is_file():
            raise SystemExit(f"missing frozen input: {path}")

    run = subprocess.run(
        [sys.executable, str(main_py)],
        check=False,
        capture_output=True,
        text=True,
        timeout=args.timeout_seconds,
    )
    print(run.stdout, end="")
    if run.stderr:
        print(run.stderr, file=sys.stderr, end="")
    if run.returncode != 0:
        print("[FAIL] frozen author evidence did not complete successfully")
        return 1

    source = main_py.read_text()
    card = evidence_card.read_text()
    proof_text = proof.read_text()
    part_b = source.split("# ---- PART B: mechanical schedule ----", 1)[1]
    pass_rows = sum(line.startswith("[PASS]") for line in run.stdout.splitlines())

    findings: list[str] = []
    if "15/15 checks" in card and pass_rows == 14:
        findings.append(
            "frozen card declares 15/15 checks, rerun prints exactly 14 PASS rows"
        )
    if re.search(r"NMAX\s*=\s*4096", part_b) and "grows unboundedly" in part_b:
        findings.append(
            "B3 labels a computation bounded by NMAX=4096 as unbounded growth"
        )
    if "float(S)" in part_b and re.search(r"growth\s*=", part_b):
        findings.append(
            "B3's pass decision converts exact S to float before threshold tests"
        )
    if "Gamma" not in part_b and re.search(
        r"carry `Gamma -> inf` with `A` bounded.*\(evidence B1\)",
        proof_text,
        re.DOTALL,
    ):
        findings.append(
            "proof cites B1 for Gamma -> infinity, but Part B never computes Gamma"
        )

    expected = 4
    for finding in findings:
        print("[FINDING]", finding)
    if len(findings) != expected:
        print(
            "[FAIL] expected all four frozen-scope defects;",
            f"found {len(findings)}/{expected}",
        )
        return 1
    print("[PASS] all four refutation findings reproduced from frozen bytes")
    print("OVERALL PASS (finding exhibited)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
