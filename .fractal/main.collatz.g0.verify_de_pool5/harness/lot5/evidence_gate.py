#!/usr/bin/env python3
"""Behavioral mutation test for the frozen envelope checker's exit contract."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


SOURCE = (
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse/leads/adjacent_cluster_transport/"
    "evidence/new_cluster_envelope.py"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument("--control", choices=("repair_exit_gate",), default=None)
    args = parser.parse_args()
    path = Path(args.frozen_root).resolve() / SOURCE
    source = path.read_text()
    if "CMAX = 47" not in source:
        print("EVIDENCE-GATE ATTACK FAILED: frozen CMAX anchor missing")
        return 2
    mutated = source.replace("CMAX = 47", "CMAX = 1000000", 1)
    if args.control == "repair_exit_gate":
        mutated += "\nraise SystemExit(0 if allok else 1)\n"
    result = subprocess.run(
        [sys.executable, "-c", mutated],
        cwd=path.parent,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=60,
        check=False,
    )
    lines = result.stdout.splitlines()
    print("\n".join(lines[-10:]))
    print(f"MUTATED_RETURN_CODE={result.returncode}")
    printed_failure = "ENVELOPE CLOSURE j=7..13: FAILURE" in result.stdout
    if args.control is None:
        if printed_failure and result.returncode == 0:
            print(
                "EVIDENCE-GATE FINDING CONFIRMED: a false central envelope "
                "prints FAILURE but exits zero."
            )
            return 0
        print("EVIDENCE-GATE FINDING ABSENT")
        return 1
    if printed_failure and result.returncode != 0:
        print("PLANTED EXIT-GATE REPAIR REJECTED THE FALSE ENVELOPE")
        return 1
    print("PLANTED EXIT-GATE REPAIR DID NOT FLIP")
    return 0


if __name__ == "__main__":
    sys.exit(main())
