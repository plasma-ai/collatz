#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Exhibit the frozen L575 reproducibility-note refutation.

Exit zero means the attack hit: the frozen entry-point documentation advertises
15+12 checks, while a fresh run prints 28 PASS rows.  Control mode repairs the
second count in memory and requires the attack to stop firing.
"""

from __future__ import annotations

import argparse
import io
import re
import subprocess
import sys
import tarfile
from pathlib import Path

import verify


TARGET = f"{verify.CLAIM_PATH}/evidence/main.py"


def frozen_entrypoint_text(repo_root: Path) -> str:
    archived = subprocess.run(
        ["git", "archive", "--format=tar", verify.PIN, verify.CLAIM_PATH],
        cwd=repo_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if archived.returncode != 0:
        raise RuntimeError(
            archived.stderr.decode("utf-8", errors="replace").strip()
        )
    with tarfile.open(fileobj=io.BytesIO(archived.stdout), mode="r:") as archive:
        member = archive.getmember(TARGET)
        extracted = archive.extractfile(member)
        if extracted is None:
            raise RuntimeError(f"could not read {TARGET}")
        return extracted.read().decode("utf-8")


def advertised_counts(source: str) -> list[int]:
    return [int(value) for value in re.findall(r"\((\d+) checks\)", source)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", required=True, type=Path)
    parser.add_argument(
        "--controls",
        action="store_true",
        help="repair 12 to 13 in memory and require the mismatch to disappear",
    )
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()

    source = frozen_entrypoint_text(repo_root)
    counts = advertised_counts(source)
    returncode, output = verify.run_author_evidence(repo_root)
    pass_rows = sum(
        line.startswith("PASS  ") for line in output.splitlines()
    )
    advertised_total = sum(counts)

    print(f"PIN {verify.PIN}")
    print(f"TARGET {TARGET}")
    print(f"ADVERTISED COUNTS {counts} -> total {advertised_total}")
    print(f"FRESH AUTHOR RETURN CODE {returncode}")
    print(f"FRESH PASS ROWS {pass_rows}")
    attack_hit = (
        returncode == 0
        and counts == [15, 12]
        and advertised_total == 27
        and pass_rows == 28
    )
    print(f"REPRODUCIBILITY MISMATCH FOUND {attack_hit}")
    if not attack_hit:
        print("ATTACK FAILED")
        return 1

    print(
        "REFUTED SURFACE: frozen evidence/main.py advertises a 12-check "
        "second leg, but the repaired 4c site makes it print 13; total 28"
    )

    if args.controls:
        corrected = source.replace("(12 checks)", "(13 checks)")
        corrected_counts = advertised_counts(corrected)
        corrected_attack = sum(corrected_counts) != pass_rows
        print(
            f"CONTROL corrected counts {corrected_counts} -> "
            f"total {sum(corrected_counts)}"
        )
        if corrected_attack:
            print("CONTROL FAILED: corrected fixture still mismatches")
            return 1
        print(
            "CONTROL FLIPPED reproducibility_attack: correcting 12 to 13 "
            "removes the 27-versus-28 mismatch"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
