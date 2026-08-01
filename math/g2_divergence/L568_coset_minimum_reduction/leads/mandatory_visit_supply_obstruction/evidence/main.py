#!/usr/bin/env python3
"""Evidence entry point: the mandatory-visit supply obstruction battery.

Runs, in order, with real exit codes: the exhaustive census
(mandatory_visit_census.py), the independent modular replay
(independent_verify.py), the census mutation controls
(mutation_controls.py, five named mutations, each of which must die),
the all-visits recount (all_visits_recount.py — the page's second
quantifier, 83 against 92, produced rather than quoted), and the
recount's own planted quantifier-collapse control (the recount rerun
under --mutate designated_only must FAIL).  Exits 0 iff all five legs
land.  Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def portable(value) -> str:
    """Render command/artifact references without machine-local prefixes."""
    raw = str(value)
    path = Path(raw)
    if not path.is_absolute():
        return raw
    try:
        return str(path.relative_to(Path.cwd().resolve()))
    except ValueError:
        return path.name


def invoke(cmd, log: Path, marker: str, expect_fail: bool = False):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, check=False, env=env)
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(proc.stdout)
    if expect_fail:
        ok = proc.returncode != 0 and marker in proc.stdout
    else:
        ok = proc.returncode == 0 and marker in proc.stdout
    display_cmd = [portable(x) for x in cmd]
    print(f"[{'ok' if ok else 'FAIL'}] {' '.join(display_cmd)}: "
          f"exit={proc.returncode} marker={marker!r}"
          f"{' (expected to die)' if expect_fail else ''}")
    return {"command": display_cmd, "exit": proc.returncode,
            "marker": marker, "ok": ok, "log": portable(log)}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir", type=Path,
        default=Path(__file__).with_name("final_output"),
        help="fresh verifier output destination",
    )
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    args.output_dir.mkdir(parents=True, exist_ok=True)
    py = Path(sys.executable).resolve()
    census_dir = args.output_dir / "census"
    results = []
    results.append(invoke(
        [py, here / "mandatory_visit_census.py", "--output-dir", census_dir],
        args.output_dir / "census.log", "MANDATORY VISIT CENSUS: PASS",
    ))
    results.append(invoke(
        [py, here / "independent_verify.py", "--input-dir", census_dir,
         "--output", args.output_dir / "independent.json"],
        args.output_dir / "independent.log", "INDEPENDENT MODULAR REPLAY: PASS",
    ))
    results.append(invoke(
        [py, here / "mutation_controls.py", "--output-dir",
         args.output_dir / "mutations"],
        args.output_dir / "mutations.log", "MUTATION CONTROLS: PASS",
    ))
    results.append(invoke(
        [py, here / "all_visits_recount.py", "--out",
         args.output_dir / "all_visits.json"],
        args.output_dir / "all_visits.log", "ALL-VISITS RECOUNT: PASS",
    ))
    results.append(invoke(
        [py, here / "all_visits_recount.py", "--mutate", "designated_only"],
        args.output_dir / "all_visits_mutation.log",
        "ALL-VISITS RECOUNT: FAIL", expect_fail=True,
    ))
    failures = [row["command"] for row in results if not row["ok"]]
    summary = {
        "python_command": py.name,
        "python_version": sys.version.split()[0],
        "python3_available": shutil.which("python3") is not None,
        "results": results,
        "failures": failures,
    }
    (args.output_dir / "summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    status = "PASS" if not failures else "FAIL"
    print(f"MANDATORY VISIT EVIDENCE: {status} legs={len(results)} "
          f"failures={failures if failures else 'none'}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
