#!/usr/bin/env python3
"""Reproduce the PDHORIZON author's ungated exact-site-count defect."""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("author_checker", type=Path)
    args = parser.parse_args()
    source = args.author_checker.resolve()
    if not source.is_file():
        raise FileNotFoundError(source)
    with tempfile.TemporaryDirectory(prefix="pdhorizon_gate_") as td:
        target = Path(td) / source.name
        text = source.read_text()
        old = "            sites += 1\n"
        new = "            sites += 2  # verifier mutation\n"
        if text.count(old) != 1:
            raise AssertionError("mutation anchor is absent or ambiguous")
        target.write_text(text.replace(old, new))
        run = subprocess.run(
            [sys.executable, str(target)],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
    print(run.stdout, end="")
    assert run.returncode == 0, "author checker rejected the mutation; defect repaired"
    assert "sites checked              = 10501278" in run.stdout
    assert run.stdout.rstrip().endswith("PASS")
    print("DEFECT REPRODUCED: corrupted exact site count is accepted as green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
