#!/usr/bin/env python3
"""Mutation audit for a copied frozen family_certificate.py."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys


CAUGHT_MUTATIONS = [
    (
        "boundary lower inequality >= replaced by >",
        "3**O >= (1 << N) and 3 ** (O + 1) < (1 << (N + 3))",
        "3**O > (1 << N) and 3 ** (O + 1) < (1 << (N + 3))",
    ),
    (
        "generic quadratic constant 256 replaced by 32",
        "33 * K * K + 293 * K + 633 <= 256 * (K + 1) ** 2",
        "33 * K * K + 293 * K + 633 <= 32 * (K + 1) ** 2",
    ),
    (
        "eventual unit-step inventory {0,1} replaced by {0}",
        "blocks[j + 1][0] - blocks[j][0] in (0, 1)",
        "blocks[j + 1][0] - blocks[j][0] in (0,)",
    ),
    (
        "pd boundary comparison <= replaced by <",
        "((s + j) in pd) == (5 * j <= bound)",
        "((s + j) in pd) == (5 * j < bound)",
    ),
]

SILENT_MUTATION = (
    "schedule formula capped at b+5",
    "return b + ceil_rational_log2(i + 2, p, q)",
    "return min(b + ceil_rational_log2(i + 2, p, q), b + 5)",
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--work", required=True, type=Path)
    args = parser.parse_args()

    source = args.source.resolve()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    original = source.read_text()
    audit_failures = 0

    for index, (name, old, new) in enumerate(CAUGHT_MUTATIONS):
        count = original.count(old)
        case = work / f"case_{index + 1}"
        if case.exists():
            shutil.rmtree(case)
        case.mkdir()
        mutated = original.replace(old, new, 1)
        target = case / "family_certificate.py"
        target.write_text(mutated)
        output_json = case / "result.json"
        process = subprocess.run(
            [sys.executable, str(target), str(output_json)],
            text=True,
            capture_output=True,
            timeout=120,
            check=False,
        )
        lines = (process.stdout + "\n" + process.stderr).splitlines()
        first_failure = next(
            (
                line
                for line in lines
                if line.startswith("FAIL")
                or "AssertionError" in line
                or "Traceback" in line
            ),
            "<no printed failure>",
        )
        fired = count == 1 and process.returncode != 0 and first_failure != "<no printed failure>"
        print(
            f"{'PASS' if fired else 'FAIL'} MUTATION {name}; "
            f"replacement_count={count}; returncode={process.returncode}; "
            f"first_failure={first_failure}"
        )
        print(
            "  failing input: this named copied-source mutation returning zero "
            "or printing no FAIL/exception"
        )
        audit_failures += 0 if fired else 1

    name, old, new = SILENT_MUTATION
    count = original.count(old)
    case = work / "silent_bounded_schedule"
    if case.exists():
        shutil.rmtree(case)
    case.mkdir()
    target = case / "family_certificate.py"
    target.write_text(original.replace(old, new, 1))
    output_json = case / "result.json"
    process = subprocess.run(
        [sys.executable, str(target), str(output_json)],
        text=True,
        capture_output=True,
        timeout=120,
        check=False,
    )
    lines = (process.stdout + "\n" + process.stderr).splitlines()
    printed_failures = [line for line in lines if line.startswith("FAIL")]
    try:
        result = json.loads(output_json.read_text())
    except (OSError, json.JSONDecodeError):
        result = {}
    samples = result.get("samples", [])
    head_tails = [sample.get("D_head_tail") for sample in samples]
    bounded_witness = len(samples) == 5 and all(
        isinstance(sample.get("b"), int)
        and isinstance(sample.get("D_head_tail"), list)
        and len(sample["D_head_tail"]) == 2
        and sample["D_head_tail"][1] <= sample["b"] + 5
        for sample in samples
    )
    survived = (
        count == 1
        and process.returncode == 0
        and not printed_failures
        and result.get("result") == "PASS"
        and result.get("failures") == []
        and bounded_witness
    )
    print(
        f"{'REFUTATION' if survived else 'FAIL'} SILENT MUTATION {name}; "
        f"replacement_count={count}; returncode={process.returncode}; "
        f"json_result={result.get('result')}; json_checks={result.get('checks')}; "
        f"printed_FAIL_count={len(printed_failures)}; D_head_tail={head_tails}"
    )
    print(
        "  failing input: a copied exact schedule_depth capped at b+5 still "
        "returning zero and reporting PASS for the driver's claimed "
        "unbounded-schedule and H1-divergence checks"
    )
    audit_failures += 0 if survived else 1

    print(
        f"caught_mutations={len(CAUGHT_MUTATIONS)} "
        f"silent_clause_mutations={1 if survived else 0} "
        f"audit_failures={audit_failures}"
    )
    print(
        "MUTATION_TEETH=refutation-confirmed"
        if audit_failures == 0
        else "MUTATION_TEETH=audit-failed"
    )
    print(
        "LOT1_FROZEN_EVIDENCE_VERDICT=refuted-as-stated"
        if audit_failures == 0
        else "LOT1_FROZEN_EVIDENCE_VERDICT=undetermined"
    )
    return 1 if audit_failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
