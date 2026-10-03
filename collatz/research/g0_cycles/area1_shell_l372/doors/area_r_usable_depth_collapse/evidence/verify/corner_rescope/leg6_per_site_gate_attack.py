#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Mutation audit of the archived per-site checker's exit behavior."""

from __future__ import annotations

import argparse
import pathlib
import re
import subprocess
import sys
import tarfile
import tempfile


# Not rerun; the text of that date is not retained.
PIN = "2026-07-30T13:18:49Z"
MEMBER = (
    "math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/"
    "evidence/mixed_rung/per_site_certificate.py"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True)
    parser.add_argument("--control-repaired-gate", action="store_true")
    args = parser.parse_args()
    repo = pathlib.Path(args.repo_root).resolve()

    with tempfile.TemporaryDirectory(prefix="m21x_gate_") as td:
        temp = pathlib.Path(td)
        archive = temp / "frozen.tar"
        with archive.open("wb") as out:
            result = subprocess.run(
                ["git", "-C", str(repo), "archive", PIN, MEMBER],
                stdout=out,
                stderr=subprocess.PIPE,
                # Hang guard on the git helper, not on the mathematics.
                timeout=60,
            )
        if result.returncode:
            print(result.stderr.decode("utf-8", errors="replace"))
            return 1
        with tarfile.open(archive) as tf:
            tf.extractall(temp / "frozen", filter="data")
        source_path = temp / "frozen" / MEMBER
        source = source_path.read_text(encoding="utf-8")
        needle = "    M = abs(D)"
        replacement = "    M = 1 if j == 7 else abs(D)"
        if source.count(needle) != 1:
            print("attack setup failed: expected a unique modulus assignment")
            return 1
        source = source.replace(needle, replacement)
        if args.control_repaired_gate:
            source += (
                "\n# Planted acceptance gate: the five documented size failures "
                "are all below j=7.\n"
                "raise SystemExit(0 if "
                "TOTAL == {'sites': 146008, 'T': 64711, 'H': 81297, "
                "'size_fail': 5, 'wit_fail': 0} else 1)\n"
            )
        mutant = temp / "mutated_per_site.py"
        mutant.write_text(source, encoding="utf-8")
        run = subprocess.run(
            [sys.executable, str(mutant)],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        print(run.stdout, end="")
        print(f"observed_exit={run.returncode}")
        row = re.search(r"j=\s*7 .*?size_fail=(\d+)", run.stdout)
        analytic_failures = int(row.group(1)) if row else 0
        attack_confirmed = analytic_failures > 0 and run.returncode == 0

        if args.control_repaired_gate:
            if not attack_confirmed and run.returncode != 0 and analytic_failures > 0:
                print(
                    "CONTROL FLIPPED: the planted repaired gate exits nonzero "
                    "on the same analytic failures"
                )
                return 1
            print("CONTROL DID NOT FLIP")
            return 0

        if attack_confirmed:
            print(
                "REAL LEG PASS: ATTACK CONFIRMED -- j=7 analytic size "
                f"failures={analytic_failures}, but the archived checker still exits 0"
            )
            return 0
        print("REAL LEG FAIL: mutation did not expose the missing gate")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
