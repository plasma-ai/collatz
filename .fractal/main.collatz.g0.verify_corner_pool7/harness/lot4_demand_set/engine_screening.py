#!/usr/bin/env python3
"""Mutation-screen both author certificate engines on disposable copies."""

from __future__ import annotations

import argparse
import copy
import json
import subprocess
import sys
from pathlib import Path

from exact_common import EVIDENCE_REL


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
        timeout=180,
    )


def replace_once(source: str, old: str, new: str) -> str:
    count = source.count(old)
    if count != 1:
        raise AssertionError(f"mutation anchor count={count}, expected 1: {old!r}")
    return source.replace(old, new, 1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    parser.add_argument("--summary", required=True, type=Path)
    parser.add_argument("--mutate-screen", action="store_true")
    args = parser.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=False)

    evidence = args.root / EVIDENCE_REL
    primary_source = (evidence / "demand_set_check.py").read_text()
    independent = evidence / "independent_audit.py"
    python = sys.executable

    pristine = args.scratch / "pristine.json"
    pristine_run = run([python, str(evidence / "demand_set_check.py"), str(pristine)])
    if pristine_run.returncode != 0:
        raise AssertionError(f"pristine primary failed:\n{pristine_run.stdout}")
    pristine_data = json.loads(pristine.read_text())

    source_mutations = (
        (
            "range_109",
            "for j in range(8, 118):",
            "for j in range(8, 117):",
        ),
        (
            "drop_active_N_predicate",
            "active = [r for r in range(3, j - 1) if activation(p, r) >= 0]",
            "active = [r for r in range(3, j - 1)]",
        ),
        (
            "flip_G_inequality",
            "return q[j] > 2 ** (j - r + 1)",
            "return q[j] < 2 ** (j - r + 1)",
        ),
        (
            "determinant_d_minus_one",
            "d = abs(p[r] * q[j] - p[j] * q[r])",
            "d = abs(p[r] * q[j] - p[j] * q[r]) - 1",
        ),
        (
            "wrong_late_CF_digit",
            "digits, cf_meta = certified_log2_3_cf()\n    p, q = convergents(digits)",
            "digits, cf_meta = certified_log2_3_cf()\n"
            "    digits[50] += 1\n"
            "    p, q = convergents(digits)",
        ),
        (
            "invalid_atanh_tail_underbound",
            "return total, total + tail",
            "return total, total + tail / 2",
        ),
    )

    source_results: list[dict] = []
    for name, old, new in source_mutations:
        case_dir = args.scratch / f"source_{name}"
        case_dir.mkdir()
        mutated = case_dir / "demand_set_check.py"
        mutated.write_text(replace_once(primary_source, old, new))
        payload = case_dir / "payload.json"
        primary_result = run([python, str(mutated), str(payload)])
        (case_dir / "primary.out").write_text(primary_result.stdout)
        independent_rc = None
        if primary_result.returncode == 0 and payload.exists():
            audit_output = case_dir / "independent.json"
            audit_result = run(
                [python, str(independent), str(payload), str(audit_output)]
            )
            independent_rc = audit_result.returncode
            (case_dir / "independent.out").write_text(audit_result.stdout)
        accepted = primary_result.returncode == 0
        source_results.append(
            {
                "name": name,
                "primary_rc": primary_result.returncode,
                "independent_rc": independent_rc,
                "primary_accepted": accepted,
            }
        )
        label = "FINDING source_false_content_accepted" if accepted else "CONTROL source_rejected"
        print(
            f"{label} name={name} primary_rc={primary_result.returncode} "
            f"independent_rc={independent_rc}"
        )

    def mutate_wrong_digit(data: dict) -> None:
        data["continued_fraction"]["digits"][50] += 1

    def mutate_missing_witness(data: dict) -> None:
        data["finite_demand_certificate"]["rows"][0]["chosen_depth"] = None

    def mutate_determinant(data: dict) -> None:
        chosen = data["finite_demand_certificate"]["rows"][0]["chosen"]
        chosen["determinant"] = int(chosen["determinant"]) + 1

    def mutate_missing_row(data: dict) -> None:
        data["finite_demand_certificate"]["rows"].pop()

    def mutate_active_count(data: dict) -> None:
        data["finite_demand_certificate"]["rows"][0]["active_count"] += 1

    def mutate_maximum(data: dict) -> None:
        data["finite_demand_certificate"]["max_chosen_determinant"] += 1

    def mutate_cond3_row(data: dict) -> None:
        row = next(
            row
            for row in data["finite_demand_certificate"]["rows"]
            if row["cond3_fails"]
        )
        row["cond3_fails"] = False

    def mutate_undecided(data: dict) -> None:
        data["finite_demand_certificate"]["undecided_W"].append([3, 8])

    def mutate_direct_gcd(data: dict) -> None:
        data["finite_demand_certificate"]["direct_gcd_cross_checks"][0][
            "direct_gcd"
        ] = 2

    def mutate_minimum_ratio(data: dict) -> None:
        ratio = data["finite_demand_certificate"]["minimum_last_activation_G_ratio"]
        ratio["numerator"] = str(int(ratio["numerator"]) + 1)

    payload_mutations = (
        ("wrong_CF_digit", mutate_wrong_digit),
        ("missing_chosen_depth", mutate_missing_witness),
        ("wrong_recorded_determinant", mutate_determinant),
        ("missing_110th_row", mutate_missing_row),
        ("wrong_active_count", mutate_active_count),
        ("wrong_maximum_determinant", mutate_maximum),
        ("deleted_Cond3_failing_row_label", mutate_cond3_row),
        ("fake_undecided_W", mutate_undecided),
        ("wrong_direct_gcd_cross_check", mutate_direct_gcd),
        ("wrong_minimum_G_ratio", mutate_minimum_ratio),
    )

    payload_results: list[dict] = []
    for name, mutate in payload_mutations:
        case_dir = args.scratch / f"payload_{name}"
        case_dir.mkdir()
        data = copy.deepcopy(pristine_data)
        mutate(data)
        source = case_dir / "payload.json"
        source.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
        audit_output = case_dir / "independent.json"
        result = run([python, str(independent), str(source), str(audit_output)])
        (case_dir / "independent.out").write_text(result.stdout)
        accepted = result.returncode == 0
        payload_results.append(
            {
                "name": name,
                "independent_rc": result.returncode,
                "independent_accepted": accepted,
            }
        )
        label = (
            "FINDING payload_false_content_accepted"
            if accepted
            else "CONTROL payload_rejected"
        )
        print(f"{label} name={name} independent_rc={result.returncode}")

    expected_case_count = 17 if args.mutate_screen else 16
    actual_case_count = len(source_results) + len(payload_results)
    if actual_case_count != expected_case_count:
        raise AssertionError(
            f"screen case inventory mismatch {actual_case_count} != "
            f"{expected_case_count}"
        )
    summary = {
        "source_results": source_results,
        "payload_results": payload_results,
        "source_accepted": [
            row["name"] for row in source_results if row["primary_accepted"]
        ],
        "payload_accepted": [
            row["name"] for row in payload_results if row["independent_accepted"]
        ],
        "case_count": actual_case_count,
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(
        "ENGINE SCREEN COMPLETE "
        f"cases={actual_case_count} "
        f"source_accepted={summary['source_accepted']} "
        f"payload_accepted={summary['payload_accepted']}"
    )


if __name__ == "__main__":
    main()
