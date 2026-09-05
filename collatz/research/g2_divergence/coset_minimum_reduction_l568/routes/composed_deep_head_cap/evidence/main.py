#!/usr/bin/env python3
"""Entry point: joined-zone re-certification + inverse-smooth occupancy.

Runs the two util probes into a temporary directory (outputs are never
committed) and exits 0 only if both recorded verdicts reproduce:

- joined two-species zone status of the eight recorded Zone-II
  witnesses: exactly one re-zones -- 47 at (19,12), joined Zone I via
  the exact certificate delta=15, epsilon=+1, beta=0 (residue 2201) --
  and the other seven remain joined Zone II, with the forward-species
  half reproducing the statement of record bit-for-bit and all five
  outside-controls found;
- inverse-origin smooth-presentation occupancy at the base rung: ZERO
  presentations for every head in {25, 47, 73, 75} through beta <= 40.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
UTIL = HERE / "util"


def run(script: Path, out: Path, extra: list[str]) -> dict:
    cmd = [sys.executable, str(script), "--output", str(out), *extra]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr)
        raise SystemExit(f"FAIL: {script.name} exited {proc.returncode}")
    return json.loads(out.read_text())


def main() -> None:
    failures = []
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)

        joined = run(
            UTIL / "joined_zone_recert.py",
            tmp / "joined.json",
            ["--random-scan-max", "10000"],
        )
        if joined["status"] != "PASS":
            failures.append("joined-zone probe status != PASS")
        if joined["summary"] != {"joined_zone_I": 1, "joined_zone_II": 7}:
            failures.append(f"joined summary {joined['summary']} != 1/7")
        w47 = [w for w in joined["witnesses"] if w["witness"] == 47]
        cert = w47[0]["inverse_matches"] if w47 else []
        if cert != [{"delta": 15, "epsilon": 1, "beta": 0, "residue": 2201}]:
            failures.append(f"47 certificate {cert} != recorded")
        if not all(
            c["outside_found"] and c["planted_distance_zero"]
            for c in joined["controls"]
        ):
            failures.append("planted/outside controls failed at some rung")

        inverse = run(
            UTIL / "inverse_smooth_scan.py",
            tmp / "inverse.json",
            ["--beta-max", "40"],
        )
        if inverse["status"] != "PASS":
            failures.append("inverse-smooth probe status != PASS")
        if inverse["summary"] != {
            "heads_with_presentation": 0,
            "total_presentations": 0,
        }:
            failures.append(f"inverse summary {inverse['summary']} != empty")

    for f in failures:
        print("FAIL:", f)
    if failures:
        raise SystemExit(1)
    print("PASS: joined zone 1/7 with the exact 47 certificate;"
          " inverse-smooth occupancy 0/4 at the base rung")


if __name__ == "__main__":
    main()
