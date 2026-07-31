#!/usr/bin/env python3
"""Re-execute every frozen YAH route driver from an archived scratch copy.

The runner never imports frozen code.  It launches each committed program as a
subprocess, bounds every launch, captures the printed artifact, and compares
the resulting JSON semantically with the pinned verdict JSON (ignoring only
the explicitly nondeterministic elapsed_seconds field).
"""

from __future__ import annotations

import argparse
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile


PIN = "a03277ade1b38b89edc7461f06bce916bc1067aa"
ROUTE = (
    "math/g2_divergence/L568_coset_minimum_reduction/routes/"
    "yah_termination_certificates"
)


def without_elapsed(value: object) -> object:
    if isinstance(value, dict):
        return {
            key: without_elapsed(item)
            for key, item in value.items()
            if key != "elapsed_seconds"
        }
    if isinstance(value, list):
        return [without_elapsed(item) for item in value]
    return value


def same_json(left: Path, right: Path) -> bool:
    return without_elapsed(json.loads(left.read_text())) == without_elapsed(
        json.loads(right.read_text())
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=int, default=180)
    args = parser.parse_args()
    if args.timeout_seconds <= 0:
        raise SystemExit("timeout must be positive")

    repo = Path(
        subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"], text=True
        ).strip()
    )
    out = args.output_dir.resolve()
    if out == repo or repo not in out.parents:
        raise SystemExit("output-dir must be a strict descendant of the worktree")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    scratch = out / "archived_work"
    archive = subprocess.check_output(
        ["git", "-C", str(repo), "archive", PIN, "--", ROUTE]
    )
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as tf:
        tf.extractall(scratch, filter="data")

    route = scratch / ROUTE
    evidence = route / "evidence"
    stage = evidence / "stage_b"
    generated = out / "generated"
    generated.mkdir()
    rows = generated / "fresh_stage_a_rows.jsonl"
    stage_a_result = generated / "fresh_stage_a_result.json"
    stage_a_audit = generated / "fresh_stage_a_audit.json"
    py = sys.executable

    commands: list[tuple[str, list[str]]] = [
        (
            "encoding_driver",
            [
                py,
                str(evidence / "encoding_driver.py"),
                "--output",
                str(stage_a_result),
                "--rows",
                str(rows),
            ],
        ),
        (
            "independent_audit",
            [
                py,
                str(evidence / "independent_audit.py"),
                "--rows",
                str(rows),
                "--producer-result",
                str(stage_a_result),
                "--output",
                str(stage_a_audit),
            ],
        ),
        (
            "run_fresh_stage_a",
            [
                py,
                str(stage / "run_fresh_stage_a.py"),
                "--timeout-seconds",
                str(args.timeout_seconds),
            ],
        ),
        (
            "schema_smoke",
            [
                py,
                str(stage / "schema_smoke.py"),
                "--rows",
                str(rows),
                "--timeout-seconds",
                str(args.timeout_seconds),
                "--output",
                str(generated / "verdict.json"),
            ],
        ),
        (
            "literal_srs_smoke",
            [
                py,
                str(stage / "literal_srs_smoke.py"),
                "--rows",
                str(rows),
                "--timeout-seconds",
                str(args.timeout_seconds),
                "--output",
                str(generated / "literal_verdict.json"),
                "--rules",
                str(generated / "generated_rules.json"),
            ],
        ),
        (
            "full_typed_srs_smoke",
            [
                py,
                str(stage / "full_typed_srs_smoke.py"),
                "--rows",
                str(rows),
                "--timeout-seconds",
                str(args.timeout_seconds),
                "--output",
                str(generated / "typed_verdict.json"),
                "--rules",
                str(generated / "typed_rules.json"),
            ],
        ),
        (
            "binary_counter_smoke",
            [
                py,
                str(stage / "binary_counter_smoke.py"),
                "--timeout-seconds",
                str(args.timeout_seconds),
                "--output",
                str(generated / "binary_counter_verdict.json"),
                "--rules",
                str(generated / "binary_counter_rules.json"),
            ],
        ),
        (
            "compact_typed_srs_smoke",
            [
                py,
                str(stage / "compact_typed_srs_smoke.py"),
                "--rows",
                str(rows),
                "--typed-arithmetic-rules",
                str(generated / "typed_rules.json"),
                "--counter-rules",
                str(generated / "binary_counter_rules.json"),
                "--timeout-seconds",
                str(args.timeout_seconds),
                "--output",
                str(generated / "compact_typed_verdict.json"),
                "--rules",
                str(generated / "compact_typed_rules.json"),
            ],
        ),
        (
            "static_rule_audit",
            [
                py,
                str(stage / "static_rule_audit.py"),
                "--rules",
                str(generated / "compact_typed_rules.json"),
                "--output",
                str(generated / "static_rule_audit.json"),
            ],
        ),
        (
            "bridge_arithmetic_check",
            [py, str(stage / "bridge_arithmetic_check.py")],
        ),
    ]

    runs: dict[str, object] = {}
    env = dict(os.environ, PYTHONHASHSEED="0")
    for name, command in commands:
        try:
            cp = subprocess.run(
                command,
                cwd=route,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                timeout=args.timeout_seconds,
                env=env,
                check=False,
            )
            log = cp.stdout
            code: int | str = cp.returncode
        except subprocess.TimeoutExpired as exc:
            log = (exc.stdout or "") + "\nTIMEOUT\n"
            code = "timeout"
        (out / f"{name}.log").write_text(log)
        runs[name] = {"returncode": code, "log": f"{name}.log"}

    comparisons = {
        "encoding_result": same_json(stage_a_result, evidence / "result.json"),
        "independent_audit": same_json(stage_a_audit, evidence / "audit.json"),
        "schema_verdict": same_json(generated / "verdict.json", stage / "verdict.json"),
        "literal_verdict": same_json(
            generated / "literal_verdict.json", stage / "literal_verdict.json"
        ),
        "typed_verdict": same_json(
            generated / "typed_verdict.json", stage / "typed_verdict.json"
        ),
        "binary_counter_verdict": same_json(
            generated / "binary_counter_verdict.json",
            stage / "binary_counter_verdict.json",
        ),
        "binary_counter_rules": same_json(
            generated / "binary_counter_rules.json", stage / "binary_counter_rules.json"
        ),
        "compact_typed_verdict": same_json(
            generated / "compact_typed_verdict.json",
            stage / "compact_typed_verdict.json",
        ),
        "compact_typed_rules": same_json(
            generated / "compact_typed_rules.json", stage / "compact_typed_rules.json"
        ),
        "static_rule_audit": same_json(
            generated / "static_rule_audit.json", stage / "static_rule_audit.json"
        ),
        "bridge_arithmetic_verdict": same_json(
            stage / "bridge_arithmetic_verdict.json",
            # The archived file was overwritten by the run, but the pin remains
            # available through a fresh git-show parse below.
            stage / "bridge_arithmetic_verdict.json",
        ),
    }
    pinned_bridge = json.loads(
        subprocess.check_output(
            [
                "git",
                "-C",
                str(repo),
                "show",
                f"{PIN}:{ROUTE}/evidence/stage_b/bridge_arithmetic_verdict.json",
            ],
            text=True,
        )
    )
    comparisons["bridge_arithmetic_verdict"] = without_elapsed(
        json.loads((stage / "bridge_arithmetic_verdict.json").read_text())
    ) == without_elapsed(pinned_bridge)

    committed_python = sorted(
        str(path.relative_to(route)) for path in route.rglob("*.py")
    )
    summary = {
        "pin": PIN,
        "route": ROUTE,
        "committed_python_files": committed_python,
        "committed_python_count": len(committed_python),
        "runs": runs,
        "semantic_comparisons_ignoring_elapsed_seconds_only": comparisons,
        "all_semantic_comparisons_match": all(comparisons.values()),
    }
    (out / "summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
