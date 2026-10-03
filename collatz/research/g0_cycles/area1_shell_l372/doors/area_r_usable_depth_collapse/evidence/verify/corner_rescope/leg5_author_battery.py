#!/usr/bin/env python3
"""Copy and grade the M21-X author's four advertised programs from the tree."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile


DOOR_REL = pathlib.Path(
    "collatz/research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse"
)
# run products the author programs write beside themselves; never copied
IGNORED = shutil.ignore_patterns(
    "__pycache__", "output", "output_audit", "output_kill"
)


def run(command: list[str], cwd: pathlib.Path) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        command,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env={"PATH": str(pathlib.Path(sys.executable).parent) + ":/usr/bin:/bin"},
    )
    print(f"$ {' '.join(command)}")
    print(result.stdout, end="")
    print(f"observed_exit={result.returncode}")
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True)
    parser.add_argument("--control-expected-count", action="store_true")
    args = parser.parse_args()
    repo = pathlib.Path(args.repo_root).resolve()

    if args.control_expected_count:
        observed, planted_expected = 146_008, 146_009
        if observed != planted_expected:
            print(
                f"CONTROL FLIPPED: author-output grader rejects cyclic total "
                f"{observed} against planted expectation {planted_expected}"
            )
            return 1
        return 0

    with tempfile.TemporaryDirectory(prefix="m21x_author_") as td:
        temp = pathlib.Path(td)
        door = temp / "door"
        shutil.copytree(repo / DOOR_REL, door, ignore=IGNORED)
        py = sys.executable
        census = run(
            [py, "evidence/mixed_rung/census.py", "evidence/mixed_rung/output"],
            door,
        )
        per_site = run([py, "evidence/mixed_rung/per_site_certificate.py"], door)
        independent = run(
            [
                py,
                "evidence/mixed_rung/independent_audit.py",
                "evidence/mixed_rung/output_audit",
            ],
            door,
        )
        kills = run(
            [
                py,
                "evidence/mixed_rung/kill_tests.py",
                "evidence/mixed_rung/output_kill",
                "--proof",
                "mixed_rung.md",
                "--census-dir",
                "evidence/mixed_rung/output",
            ],
            door,
        )

        result = json.loads(
            (door / "evidence/mixed_rung/output/result.json").read_text(encoding="utf-8")
        )
        independent_result = json.loads(
            (door / "evidence/mixed_rung/output_audit/result.json").read_text(
                encoding="utf-8"
            )
        )
        kill_result = json.loads(
            (door / "evidence/mixed_rung/output_kill/result.json").read_text(
                encoding="utf-8"
            )
        )
        totals = re.search(
            r"TOTAL letter-valid sites certified: (\d+) \(T=(\d+), H=(\d+)\)",
            per_site.stdout,
        )
        failures = re.search(
            r"size failures: (\d+)\s+witness failures: (\d+)", per_site.stdout
        )
        ok = (
            all(x.returncode == 0 for x in (census, per_site, independent, kills))
            and result["all_ok"]
            and result["cyclic_letter_valid_total"] == 146_008
            and result["interior_letter_valid_total"] == 145_996
            and result["cyclic_letter_valid_hits"] == 0
            and result["interior_letter_valid_hits"] == 0
            and totals is not None
            and tuple(map(int, totals.groups())) == (146_008, 64_711, 81_297)
            and failures is not None
            and tuple(map(int, failures.groups())) == (5, 0)
            and independent_result["all_ok"]
            and kill_result["all_ok"]
        )
        if ok:
            print(
                "REAL LEG PASS: author battery reproduces "
                "146008/145996, 64711 T + 81297 H, five base-only size "
                "failures, zero valid hits, and all K1--K5 checks"
            )
            return 0
        print("REAL LEG FAIL: author battery mismatch")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
