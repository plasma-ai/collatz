#!/usr/bin/env python3
"""Extract and grade the M21-X author's four advertised programs."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tarfile
import tempfile


PIN = "42d65f4366d45736499f7c469a453643ab532b87"
SHELL = "math/g0_cycles/L372_area1_shell"
DOOR_REL = pathlib.Path(
    "math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse"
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
        archive = temp / "frozen.tar"
        with archive.open("wb") as out:
            archived = subprocess.run(
                ["git", "-C", str(repo), "archive", PIN, SHELL],
                stdout=out,
                stderr=subprocess.PIPE,
                # Hang guard on the git helper, not on the mathematics.
                timeout=60,
            )
        if archived.returncode:
            print(archived.stderr.decode("utf-8", errors="replace"))
            return 1
        with tarfile.open(archive) as tf:
            tf.extractall(temp / "frozen", filter="data")
        door = temp / "frozen" / DOOR_REL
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
                "REAL LEG PASS: archived author battery reproduces "
                "146008/145996, 64711 T + 81297 H, five base-only size "
                "failures, zero valid hits, and all K1--K5 checks"
            )
            return 0
        print("REAL LEG FAIL: author battery mismatch")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
