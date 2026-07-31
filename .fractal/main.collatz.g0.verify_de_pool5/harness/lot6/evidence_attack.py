#!/usr/bin/env python3
"""Behavioral attacks on the frozen size_law_135 evidence package."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


REL = Path(
    "math/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135"
)
HERE = Path(__file__).resolve().parent


def run_probe(source: Path, out: Path, max_j: int = 16) -> subprocess.CompletedProcess[str]:
    command = [
        sys.executable,
        str(source),
        "--max-j",
        str(max_j),
        "--certify-through",
        "17",
        "--sign-through",
        "16",
        "--timeout-seconds",
        "120",
        "--out",
        str(out),
    ]
    return subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=150,
        check=False,
    )


def mode_coverage(evidence: Path, control: str | None, scratch: Path) -> int:
    source = evidence / "probe.py"
    if control == "all_sandwich_rows":
        mutated = scratch / "probe_all_sandwich.py"
        text = source.read_text()
        old = "TARGET_JS = {6,8,10,11,12,13,15}"
        new = "TARGET_JS = set(range(2, 17))"
        if old not in text:
            print("EVIDENCE COVERAGE VERDICT: FAIL — mutation anchor missing")
            return 1
        mutated.write_text(text.replace(old, new))
        source = mutated
    result = run_probe(source, scratch / "out")
    print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
    if control == "max_j_15":
        # This is a real scope control: the frozen pair-count assertion must
        # make a truncated run fail.
        result = run_probe(source, scratch / "out15", max_j=15)
        print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
        if result.returncode != 0:
            print(
                "EVIDENCE COVERAGE VERDICT: FAIL — planted max-j=15 scope "
                f"control was caught (return code {result.returncode})"
            )
            return 1
        print("EVIDENCE COVERAGE VERDICT: PASS unexpectedly")
        return 0
    if result.returncode != 0:
        print(f"EVIDENCE COVERAGE VERDICT: FAIL — probe rc={result.returncode}")
        return 1
    with (scratch / "out" / "pairs.tsv").open(newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    checked = sum(bool(row["sandwich_checked"]) for row in rows)
    if checked == len(rows):
        print(
            "EVIDENCE COVERAGE VERDICT: FAIL — the planted all-row repair "
            "eliminated the 60-row coverage gap"
        )
        return 1
    if len(rows) != 135 or checked != 75:
        print(
            f"EVIDENCE COVERAGE VERDICT: FAIL — rows={len(rows)}, "
            f"sandwich-checked={checked}"
        )
        return 1
    print(
        "EVIDENCE COVERAGE FINDING: probe.py produces 135 rows but evaluates "
        "the c=4 sandwich on only 75 (j in {6,8,10,11,12,13,15}); 60 rows "
        "carry a blank sandwich_checked field although the page says all "
        "135 rows have zero sandwich exceptions."
    )
    print("EVIDENCE COVERAGE VERDICT: PASS (finding exhibited)")
    return 0


def mode_nongating(evidence: Path, control: str | None, scratch: Path) -> int:
    original = (evidence / "probe.py").read_text()
    replacements = [
        (
            "if qs[j] != N*qs[r+1]+Np*qs[r]: split_ex.append([r,j])",
            "if True: split_ex.append([r,j])",
        ),
        ("lo=16*k >= pow3(qs[j]-qs[r+1])", "lo=False"),
        (
            "val=(k&1)==1 and v3_exact(k,expected)",
            "val=False",
        ),
    ]
    mutated = original
    for old, new in replacements:
        if old not in mutated:
            print(f"EVIDENCE EXIT-GATE VERDICT: FAIL — mutation anchor {old!r}")
            return 1
        mutated = mutated.replace(old, new)
    if control == "install_exit_gate":
        anchor = "    with (out/'pairs.tsv').open('w',newline='') as f:"
        gate = (
            "    if split_ex or sandwich_ex or valuation_ex:\n"
            "        raise SystemExit(7)\n"
            + anchor
        )
        if anchor not in mutated:
            print("EVIDENCE EXIT-GATE VERDICT: FAIL — repair anchor missing")
            return 1
        mutated = mutated.replace(anchor, gate)
    mutant_source = scratch / "probe_mutant.py"
    mutant_source.write_text(mutated)
    result = run_probe(mutant_source, scratch / "out")
    print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
    if control == "install_exit_gate":
        if result.returncode != 0:
            print(
                "EVIDENCE EXIT-GATE VERDICT: FAIL — planted exit gate caught "
                f"the computed exceptions (return code {result.returncode})"
            )
            return 1
        print("EVIDENCE EXIT-GATE VERDICT: PASS unexpectedly")
        return 0
    if result.returncode != 0:
        print(
            "EVIDENCE EXIT-GATE VERDICT: FAIL — ungated mutant unexpectedly "
            f"returned {result.returncode}"
        )
        return 1
    data = json.loads((scratch / "out" / "result.json").read_text())
    counts = {
        "split": len(data["split_exceptions"]),
        "sandwich": len(data["sandwich_exceptions"]),
        "valuation": len(data["valuation_exceptions"]),
    }
    if not all(counts.values()):
        print(f"EVIDENCE EXIT-GATE VERDICT: FAIL — weak mutant counts {counts}")
        return 1
    print(
        "EVIDENCE EXIT-GATE FINDING: a real-computation mutant returned 0 "
        f"with nonempty exception lists {counts}. The script appends these "
        "failures but never makes any of the three lists exit-determining."
    )
    print("EVIDENCE EXIT-GATE VERDICT: PASS (finding exhibited)")
    return 0


def validate_manifest(directory: Path, lines: list[str]) -> tuple[list[str], list[str]]:
    absent: list[str] = []
    mismatched: list[str] = []
    for line in lines:
        digest, filename = line.split(None, 1)
        filename = filename.strip()
        target = directory / filename
        if not target.is_file():
            absent.append(filename)
            continue
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != digest:
            mismatched.append(filename)
    return absent, mismatched


def mode_manifest(evidence: Path, control: str | None, scratch: Path) -> int:
    work = scratch / "evidence"
    shutil.copytree(evidence, work)
    manifest = work / "SHA256SUMS.txt"
    lines = [line for line in manifest.read_text().splitlines() if line.strip()]
    if control == "present_only_manifest":
        lines = [
            line
            for line in lines
            if (work / line.split(None, 1)[1].strip()).is_file()
        ]
        manifest.write_text("\n".join(lines) + "\n")
    absent, mismatched = validate_manifest(work, lines)
    if not absent and not mismatched:
        print(
            "EVIDENCE MANIFEST VERDICT: FAIL — the planted present-only "
            "manifest repair validates completely"
        )
        return 1
    if absent != ["SUMMARY.md", "run.stdout", "run.stderr"] or mismatched:
        print(
            "EVIDENCE MANIFEST VERDICT: FAIL — "
            f"absent={absent}, mismatched={mismatched}"
        )
        return 1
    print(
        "EVIDENCE MANIFEST FINDING: the three present targets hash exactly, "
        "but SHA256SUMS.txt also names absent SUMMARY.md, run.stdout, and "
        "run.stderr; a standard checksum verification necessarily fails."
    )
    print("EVIDENCE MANIFEST VERDICT: PASS (finding exhibited)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument(
        "--mode", required=True, choices=["coverage", "nongating", "manifest"]
    )
    parser.add_argument(
        "--control",
        choices=[
            "all_sandwich_rows",
            "max_j_15",
            "install_exit_gate",
            "present_only_manifest",
        ],
    )
    args = parser.parse_args()
    evidence = Path(args.frozen_root).resolve() / REL
    if not evidence.is_dir():
        print(f"EVIDENCE ATTACK VERDICT: FAIL — missing {evidence}")
        return 1
    transcripts = HERE / "transcripts"
    transcripts.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="attack_", dir=transcripts) as temp:
        scratch = Path(temp)
        if args.mode == "coverage":
            return mode_coverage(evidence, args.control, scratch)
        if args.mode == "nongating":
            return mode_nongating(evidence, args.control, scratch)
        return mode_manifest(evidence, args.control, scratch)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.TimeoutExpired, ValueError, json.JSONDecodeError) as exc:
        print(f"EVIDENCE ATTACK VERDICT: FAIL — {exc}")
        sys.exit(1)
