#!/usr/bin/env python3
"""Mutate L614's computed result objects and audit the final author gate."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys


MARKER = "    ok = (all(r[\"all_true\"] for r in results)"


def mutate(source: str, statement: str) -> str:
    if source.count(MARKER) != 1:
        raise RuntimeError("final-gate insertion marker is not unique")
    return source.replace(MARKER, f"    {statement}\n{MARKER}")


def run_one(source: str, out: Path, name: str, statement: str | None) -> dict:
    case = out / name
    case.mkdir(parents=True, exist_ok=False)
    text = source if statement is None else mutate(source, statement)
    script = case / "main.py"
    script.write_text(text)
    result_json = case / "result.json"
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        cp = subprocess.run(
            [sys.executable, str(script), "--json", str(result_json)],
            text=True,
            capture_output=True,
            timeout=120,
            env=env,
            check=False,
        )
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        cp = None
        timed_out = True
        stdout = exc.stdout or ""
        stderr = exc.stderr or ""
        rc = 124
    else:
        stdout = cp.stdout
        stderr = cp.stderr
        rc = cp.returncode
    (case / "stdout.txt").write_text(stdout)
    (case / "stderr.txt").write_text(stderr)
    payload = json.loads(result_json.read_text()) if result_json.exists() else None
    return {
        "name": name,
        "statement": statement,
        "return_code": rc,
        "timed_out": timed_out,
        "terminal_pass": "RESULT PASS" in stdout,
        "payload": payload,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("evidence", type=Path)
    ap.add_argument("--output-dir", type=Path, required=True)
    args = ap.parse_args()
    source = (args.evidence / "main.py").read_text()
    args.output_dir.mkdir(parents=True, exist_ok=False)

    specs = [
        ("baseline", None),
        (
            "late_case_leaf_false",
            'results[0]["raw_parity_word_is_exact"] = False',
        ),
        (
            "late_certificate_leaf_false",
            'd["variant_base_cert"] = False',
        ),
        (
            "late_control_leaf_false",
            'c["wrong_residue_breaks_word"] = False',
        ),
    ]
    records = [run_one(source, args.output_dir, name, statement)
               for name, statement in specs]

    base, case, cert, control = records
    expected = {
        "baseline_green": (
            base["return_code"] == 0
            and base["terminal_pass"]
            and base["payload"]["result"] == "PASS"
        ),
        "case_leaf_mutation_stays_green": (
            case["return_code"] == 0
            and case["terminal_pass"]
            and case["payload"]["cases"][0]["raw_parity_word_is_exact"] is False
            and case["payload"]["cases"][0]["all_true"] is True
            and case["payload"]["result"] == "PASS"
        ),
        "certificate_leaf_mutation_stays_green": (
            cert["return_code"] == 0
            and cert["terminal_pass"]
            and cert["payload"]["certificates"]["variant_base_cert"] is False
            and cert["payload"]["certificates"]["all_certificates_hold"] is True
            and cert["payload"]["result"] == "PASS"
        ),
        "control_leaf_mutation_stays_green": (
            control["return_code"] == 0
            and control["terminal_pass"]
            and control["payload"]["controls"]["wrong_residue_breaks_word"] is False
            and control["payload"]["controls"]["all_controls_fire"] is True
            and control["payload"]["result"] == "PASS"
        ),
    }
    manifest = {
        "records": [
            {k: v for k, v in record.items() if k != "payload"}
            for record in records
        ],
        "expected": expected,
    }
    (args.output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n"
    )
    for name, value in expected.items():
        print(f"{name}={value}")
    ok = all(expected.values())
    print("DEFECT REPRODUCED" if ok else "AUDIT FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
