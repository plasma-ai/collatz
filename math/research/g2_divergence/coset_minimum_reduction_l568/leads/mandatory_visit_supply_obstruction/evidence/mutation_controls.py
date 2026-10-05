#!/usr/bin/env python3
"""Show that five advertised census clauses are exit-determining."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

MUTATIONS = (
    "threshold_half",
    "sheet_collapse",
    "read_top_zero",
    "proxy_odd",
    "thread_stride",
)


def portable(value) -> str:
    raw = str(value)
    path = Path(raw)
    if not path.is_absolute():
        return raw
    try:
        return str(path.relative_to(Path.cwd().resolve()))
    except ValueError:
        return path.name


def run(script: Path, output_dir: Path, mutation: str):
    cmd = [sys.executable, str(script), "--output-dir", str(output_dir)]
    if mutation != "none":
        cmd.extend(("--mutation", mutation))
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, check=False)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "run.log").write_text(proc.stdout)
    return [portable(x) for x in cmd], proc.returncode, proc.stdout


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir", type=Path,
        default=Path(__file__).with_name("output") / "mutations",
        help="destination for mutation transcripts",
    )
    args = parser.parse_args()
    script = Path(__file__).with_name("mandatory_visit_census.py")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    results = []
    cmd, code, text = run(script, args.output_dir / "baseline", "none")
    baseline_ok = code == 0 and "MANDATORY VISIT CENSUS: PASS" in text
    print(f"[{'ok' if baseline_ok else 'FAIL'}] baseline survives: exit={code}")
    results.append({"name": "baseline", "command": cmd, "exit": code,
                    "expected": 0, "ok": baseline_ok})
    failures = [] if baseline_ok else ["baseline"]
    for mutation in MUTATIONS:
        cmd, code, text = run(script, args.output_dir / mutation, mutation)
        killed = code != 0 and "MANDATORY VISIT CENSUS: FAIL" in text
        print(f"[{'ok' if killed else 'FAIL'}] mutation {mutation} killed: exit={code}")
        results.append({"name": mutation, "command": cmd, "exit": code,
                        "expected": "nonzero", "ok": killed})
        if not killed:
            failures.append(mutation)
    summary = {"results": results, "failures": failures}
    (args.output_dir / "summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    status = "PASS" if not failures else "FAIL"
    print(f"MUTATION CONTROLS: {status} killed={len(MUTATIONS)-len(failures)}"
          f"/{len(MUTATIONS)} failures={failures if failures else 'none'}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
