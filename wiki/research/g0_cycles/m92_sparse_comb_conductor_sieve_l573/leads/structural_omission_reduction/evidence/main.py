#!/usr/bin/env python3
"""Aggregate evidence entry point for the structural-omission obstruction.

Runs five legs with fresh output destinations:

1. the defect-frame algebra and twin controls;
2. the candidate-legal word construction;
3. the no-import normalized-q verifier of leg 2;
4. the planted-control mutation audit; and
5. the demand-exactness and margin-deficit checks (N1's numeric inputs,
   N2's exact brackets, N3's sieve controls).

Standard library only.  Exit zero means every named leg reproduced its expected
printed and machine-readable result; it does not promote the mathematical
standing beyond the labels in proof_dossier.md.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import subprocess
import sys


def digest(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def portable_command(command: list[str]) -> list[str]:
    """Remove workspace-absolute path prefixes from the recorded command."""
    root = pathlib.Path.cwd().absolute()
    display = []
    for argument in command:
        path = pathlib.Path(argument)
        if path.is_absolute():
            try:
                argument = str(path.relative_to(root))
            except ValueError:
                # No current command leg is expected outside the workspace.
                argument = f"<external:{path.name}>"
        display.append(argument)
    return display


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=pathlib.Path,
        default=here / "aggregate_output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    defect_out = args.output_dir / "defect"
    word_out = args.output_dir / "candidate_word"
    independent_out = args.output_dir / "independent_word"
    mutation_out = args.output_dir / "mutation"
    exactness_out = args.output_dir / "exactness"

    commands = [
        (
            "defect",
            [
                sys.executable,
                str(here / "defect_reduction.py"),
                "--output-dir",
                str(defect_out),
            ],
        ),
        (
            "candidate_word",
            [
                sys.executable,
                str(here / "candidate_legal_word_probe.py"),
                "--output-dir",
                str(word_out),
            ],
        ),
        (
            "independent_word",
            [
                sys.executable,
                str(here / "independent_word_verify.py"),
                "--construction-output",
                str(word_out),
                "--output-dir",
                str(independent_out),
            ],
        ),
        (
            "mutation",
            [
                sys.executable,
                str(here / "mutation_audit.py"),
                "--driver",
                str(here / "candidate_legal_word_probe.py"),
                "--output-dir",
                str(mutation_out),
            ],
        ),
        (
            "exactness",
            [
                sys.executable,
                str(here / "exactness_and_margin.py"),
                "--output-dir",
                str(exactness_out),
            ],
        ),
    ]

    process_rows = []
    all_processes_ok = True
    for name, command in commands:
        completed = subprocess.run(
            command,
            text=True,
            capture_output=True,
            check=False,
        )
        stdout_path = args.output_dir / f"{name}.stdout"
        stderr_path = args.output_dir / f"{name}.stderr"
        stdout_path.write_text(completed.stdout)
        stderr_path.write_text(completed.stderr)
        nonempty = bool(completed.stdout.strip())
        ok = completed.returncode == 0 and nonempty
        all_processes_ok &= ok
        process_rows.append(
            {
                "name": name,
                "command": portable_command(command),
                "returncode": completed.returncode,
                "stdout_nonempty": nonempty,
                "pass": ok,
            }
        )
        print(
            f"{'PASS' if ok else 'FAIL'}  {name} process  "
            f"returncode={completed.returncode}, stdout_nonempty={nonempty}"
        )
        if completed.stdout:
            print(completed.stdout.rstrip())
        if completed.stderr:
            print(completed.stderr.rstrip(), file=sys.stderr)

    content_rows = []
    expected_reports = [
        (
            "defect",
            defect_out / "defect_result.json",
            14,
        ),
        (
            "candidate_word",
            word_out / "result.json",
            22,
        ),
        (
            "independent_word",
            independent_out / "verify_result.json",
            16,
        ),
        (
            "mutation",
            mutation_out / "mutation_result.json",
            6,
        ),
        (
            "exactness",
            exactness_out / "result.json",
            20,
        ),
    ]
    all_content_ok = True
    reports = {}
    for name, path, expected in expected_reports:
        try:
            report = json.loads(path.read_text())
            reports[name] = report
            ok = (
                report["checks_passed"] == expected
                and report["checks_total"] == expected
            )
            detail = (
                f"{report['checks_passed']}/{report['checks_total']}"
            )
        except (FileNotFoundError, KeyError, json.JSONDecodeError) as error:
            ok = False
            detail = repr(error)
        all_content_ok &= ok
        content_rows.append(
            {"name": name, "report": str(path), "pass": ok, "detail": detail}
        )
        print(f"{'PASS' if ok else 'FAIL'}  {name} report  {detail}")

    witness_ok = False
    witness_detail = ""
    try:
        witness = json.loads((word_out / "witness.json").read_text())
        witness_ok = (
            witness["family"]["distinct_residues"] == 17218217
            and witness["family"]["zero_residue_assignments"] == 16
            and witness["zero_witness"]["mask_hex"] == "0x5280d7"
            and witness["zero_witness"]["S_mod_p"] == 0
            and "not asserted" in witness["scope"]
        )
        witness_detail = (
            f"reach={witness['family']['distinct_residues']}, "
            f"hits={witness['family']['zero_residue_assignments']}, "
            f"mask={witness['zero_witness']['mask_hex']}"
        )
    except (FileNotFoundError, KeyError, json.JSONDecodeError) as error:
        witness_detail = repr(error)
    print(
        f"{'PASS' if witness_ok else 'FAIL'}  scoped witness  "
        f"{witness_detail}"
    )

    passed = all_processes_ok and all_content_ok and witness_ok
    aggregate = {
        "outcome_label": "Partial result",
        "result": (
            "candidate defect reduction and demand-exactness inputs, the "
            "margin-deficit brackets, and a reproduced word-frame "
            "obstruction; actual integer realizability remains unproved"
        ),
        "pass": passed,
        "processes": process_rows,
        "reports": content_rows,
        "witness_check": {
            "pass": witness_ok,
            "detail": witness_detail,
        },
    }
    aggregate_path = args.output_dir / "aggregate_result.json"
    aggregate_path.write_text(json.dumps(aggregate, indent=2) + "\n")
    (args.output_dir / "SHA256SUMS").write_text(
        f"{digest(aggregate_path)}  {aggregate_path.name}\n"
    )
    print()
    print(
        "AGGREGATE PASS"
        if passed
        else "AGGREGATE FAIL"
    )
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
