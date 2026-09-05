#!/usr/bin/env python3
"""Aggregate the three exact probes for rj_affine_rigidity_program.

Usage: python3 evidence/main.py [OUTPUT_DIR]
Default output is evidence/output.  Runtime is about ten seconds.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str]) -> str:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode:
        print(p.stdout, end="")
        print(p.stderr, end="", file=sys.stderr)
        raise SystemExit(p.returncode)
    return p.stdout


def main() -> None:
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser()
    ap.add_argument("output_dir", nargs="?", type=Path, default=here / "output")
    args = ap.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    a = run([sys.executable, str(here / "util" / "haar_proxy_probe.py"),
             str(args.output_dir / "haar")])
    b = run([sys.executable, str(here / "util" / "affine_balance_probe.py"),
             str(args.output_dir / "balance")])
    c = run([sys.executable, str(here / "util" / "guarded_corridor_check.py"),
             str(args.output_dir / "guarded"), "6"])
    assert "FAILURES=0" in a and "mutation_control_changed=408/408" in a
    assert "FAILURES=0" in b and "NON_HAAR=PASS" in b
    assert "FAILURES=0" in c and "FIRES (H1 destroyed)" in c
    (args.output_dir / "aggregate.txt").write_text(a + b + c)
    print(a, end="")
    print(b, end="")
    print(c, end="")
    print("RJ_AFFINE_ALL_EVIDENCE_LEGS_PASSED")


if __name__ == "__main__":
    main()
