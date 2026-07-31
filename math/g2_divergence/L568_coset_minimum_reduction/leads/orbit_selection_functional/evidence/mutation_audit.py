#!/usr/bin/env python3
"""Mutation audit for orbit_selection.py.

The baseline must pass.  Each content mutation must make the driver exit
nonzero and serialize FAIL.  Logs and mutated certificates are retained under
--output-dir.  No tracked path is touched.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


MUTATIONS = (
    "zone_value",
    "selector_sign",
    "collision_beta",
    "rho",
    "f7",
    "recurrence",
    "orbit_steps",
)


def invoke(python: Path, driver: Path, out: Path, mutation: str = "") -> tuple[int, str]:
    cmd = [str(python), str(driver), "--output-dir", str(out)]
    if mutation:
        cmd += ["--mutation", mutation]
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (out.parent / f"{out.name}.log").write_text(proc.stdout, encoding="utf-8")
    return proc.returncode, proc.stdout


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--python", type=Path, default=Path(sys.executable))
    parser.add_argument(
        "--driver",
        type=Path,
        default=Path(__file__).with_name("orbit_selection.py"),
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output") / "mutations",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    baseline_dir = args.output_dir / "baseline"
    code, stdout = invoke(args.python, args.driver, baseline_dir)
    baseline_json = json.loads((baseline_dir / "certificate.json").read_text(encoding="utf-8"))
    baseline_ok = code == 0 and baseline_json["status"] == "PASS"
    rows.append(
        {
            "name": "baseline",
            "returncode": code,
            "status": baseline_json["status"],
            "killed": baseline_ok,
            "failed_checks": baseline_json["failed_checks"],
        }
    )

    all_killed = baseline_ok
    for mutation in MUTATIONS:
        out = args.output_dir / mutation
        code, stdout = invoke(args.python, args.driver, out, mutation)
        payload = json.loads((out / "certificate.json").read_text(encoding="utf-8"))
        killed = code != 0 and payload["status"] == "FAIL" and bool(payload["failed_checks"])
        rows.append(
            {
                "name": mutation,
                "returncode": code,
                "status": payload["status"],
                "killed": killed,
                "failed_checks": payload["failed_checks"],
            }
        )
        all_killed = all_killed and killed

    report = {
        "status": "PASS" if all_killed else "FAIL",
        "all_killed": all_killed,
        "mutations": rows,
        "python": str(args.python),
        "driver": str(args.driver),
    }
    (args.output_dir / "mutation_report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    line = f"MUTATION AUDIT: {report['status']} controls={len(MUTATIONS)}"
    (args.output_dir / "summary.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0 if all_killed else 1


if __name__ == "__main__":
    sys.exit(main())
