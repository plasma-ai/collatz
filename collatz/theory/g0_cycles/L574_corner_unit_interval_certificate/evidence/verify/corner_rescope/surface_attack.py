#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Exhibit the surviving false “both signs” reproducibility note in L574."""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

from common import CheckFailure, frozen_claim, require
from verify import (
    EXPECTED_NONPOSITIVE,
    EXPECTED_POSITIVE,
    EXPECTED_TOTAL,
    word_cube_counts,
)


def run(repo_root: Path, controls: bool) -> int:
    with tempfile.TemporaryDirectory(prefix="l574_surface_") as temporary:
        claim, digest = frozen_claim(repo_root, Path(temporary) / "archive")
        theorem_path = claim / "evidence" / "util" / "theorem_g.py"
        theorem = theorem_path.read_text()
        proof = (claim / "_proof.md").read_text()
        pool_report = (claim / "evidence" / "verify" / "report.md").read_text()

        stale = "with K <= 8, both signs"
        require(stale in theorem, "frozen util note no longer has the attacked text")
        require(
            "if 2 ** As <= 3 ** Ks:\n            continue" in theorem,
            "positive-Delta skip guard not found",
        )
        require(
            theorem.index("if 2 ** As <= 3 ** Ks:")
            < theorem.index("tested += 1"),
            "tested count no longer occurs after the sign skip",
        )
        full, positive, nonpositive = word_cube_counts()
        require(
            (full, positive, nonpositive)
            == (EXPECTED_TOTAL, EXPECTED_POSITIVE, EXPECTED_NONPOSITIVE),
            "independent coefficient count changed",
        )
        require(
            2**1 - 3**1 == -1,
            "letter-invalid negative-cell witness arithmetic changed",
        )
        author = subprocess.run(
            [
                sys.executable,
                str(claim / "evidence" / "main.py"),
                "--out-dir",
                str(Path(temporary) / "author_generated"),
            ],
            cwd=claim / "evidence",
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            check=False,
        )
        require(author.returncode == 0, "frozen author evidence did not exit 0")
        printed_passes = sum(
            line.startswith("PASS  ") for line in author.stdout.splitlines()
        )
        require(printed_passes == 44, f"unexpected printed PASS count {printed_passes}")
        stale_count = "printed all 34 pass rows"
        require(stale_count in pool_report, "batch report's attacked count is absent")

        if controls:
            repaired = theorem.replace(
                stale,
                "with K <= 8 on the positive-Delta side",
                1,
            )
            repaired_report = pool_report.replace(
                stale_count,
                "printed all 44 pass rows (34 distinct check sites)",
                1,
            )
            require(stale not in repaired, "one-phrase repair did not land")
            require(
                "positive-Delta side" in repaired
                and f"{positive}" == str(EXPECTED_POSITIVE),
                "repaired scope does not match the executed inventory",
            )
            require(
                stale_count not in repaired_report
                and "44 pass rows" in repaired_report,
                "printed-count repair did not land",
            )
            print(
                "CONTROL FLIPPED: the two one-phrase repairs make both "
                "reproducibility notes true"
            )
            print(
                f"full={full}; executed_positive={positive}; "
                f"skipped_nonpositive={nonpositive}; printed_PASS={printed_passes}"
            )
            return 0

        require(
            "the 953 nonpositive-Delta words are skipped" in proof,
            "canonical proof is not the repaired comparator",
        )
        print("REFUTATION EXHIBITED: a frozen reproducibility note remains false")
        print(
            "surface="
            "math/g0_cycles/L574_corner_unit_interval_certificate/"
            "evidence/util/theorem_g.py:17"
        )
        print(
            f"advertised_domain=both signs ({full} words); "
            f"executed_domain=Delta>0 ({positive} words); "
            f"skipped_Delta<0={nonpositive}"
        )
        print("exact skipped witness: K=1, word=(1,), A=1, Delta=2-3=-1")
        print(
            "second_surface="
            "math/g0_cycles/L574_corner_unit_interval_certificate/"
            "evidence/verify/report.md:881"
        )
        print(
            "advertised_printed_PASS=34; actual_printed_PASS=44 "
            "(24 theorem rows + 10 depth rows printed twice)"
        )
        print(f"frozen_claim_archive_sha256={digest}")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()
    return run(args.repo_root.resolve(), args.controls)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CheckFailure as error:
        print(f"FAIL  {error}", file=sys.stderr)
        raise SystemExit(1)
