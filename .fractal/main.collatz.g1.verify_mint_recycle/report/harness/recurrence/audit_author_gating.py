#!/usr/bin/env python3
"""Reproduce the RECURRENCE author's ungated exact-count defect."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("author_evidence", type=Path)
    args = parser.parse_args()
    source = args.author_evidence.resolve()
    checker = source / "carry_seed_recurrence_laws.py"
    driver = source / "main.py"
    if not checker.is_file() or not driver.is_file():
        raise FileNotFoundError("expected main.py and carry_seed_recurrence_laws.py")
    with tempfile.TemporaryDirectory(prefix="recurrence_gate_") as td:
        copy = Path(td) / "evidence"
        shutil.copytree(source, copy)
        target = copy / checker.name
        text = target.read_text()
        old = '                tally["boundary_pairs"] += 1\n'
        new = '                tally["boundary_pairs"] += 2  # verifier mutation\n'
        if text.count(old) != 1:
            raise AssertionError("mutation anchor is absent or ambiguous")
        target.write_text(text.replace(old, new))
        run = subprocess.run(
            [sys.executable, str(copy / "main.py")],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
    print(run.stdout, end="")
    assert run.returncode == 0, "author driver rejected the mutation; defect repaired"
    assert "boundary_pairs = 108846" in run.stdout
    assert "CARRY-SEED RECURRENCE EVIDENCE: ALL CHECKS PASS" in run.stdout
    print("DEFECT REPRODUCED: corrupted exact count is accepted as green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
