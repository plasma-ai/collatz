#!/usr/bin/env python3
"""Mutation audit for BARRIER's exact-five Type-C evidence coverage."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


SUBJECT_REL = Path(
    "math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification"
)
OLD = "Exactly **five**\ntable entries have unavailable or false method shapes"
NEW = "Exactly **six**\ntable entries have unavailable or false method shapes"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", type=Path, required=True)
    parser.add_argument("--scratch-dir", type=Path, required=True)
    parser.add_argument("--ghost-steps", type=int, required=True)
    parser.add_argument("--census-n", type=int, required=True)
    args = parser.parse_args()
    if not 1 <= args.ghost_steps <= 100_000:
        raise SystemExit("--ghost-steps must lie in [1, 100000]")
    if not 1 <= args.census_n <= 2_000_000:
        raise SystemExit("--census-n must lie in [1, 2000000]")
    args.scratch_dir.mkdir(parents=True, exist_ok=True)

    source_subject = args.artifact_root / SUBJECT_REL
    source_ledger = args.artifact_root / "math/lemmas.md"
    if not source_subject.is_dir() or not source_ledger.is_file():
        raise SystemExit("artifact root lacks the frozen subject tree or pinned ledger")

    with tempfile.TemporaryDirectory(prefix="barrier_mutant_", dir=args.scratch_dir) as raw:
        root = Path(raw)
        target_subject = root / SUBJECT_REL
        target_subject.parent.mkdir(parents=True)
        shutil.copytree(source_subject, target_subject)
        (root / "math").mkdir(exist_ok=True)
        shutil.copy2(source_ledger, root / "math/lemmas.md")

        page = target_subject / "_index.md"
        text = page.read_text(encoding="utf-8")
        if text.count(OLD) != 1:
            raise SystemExit(f"expected one exact-five carrier, found {text.count(OLD)}")
        page.write_text(text.replace(OLD, NEW), encoding="utf-8")

        command = [
            sys.executable,
            str(target_subject / "evidence/main.py"),
            "--root",
            str(root),
            "--ghost-steps",
            str(args.ghost_steps),
            "--census-n",
            str(args.census_n),
        ]
        completed = subprocess.run(
            command,
            check=False,
            text=True,
            capture_output=True,
        )
        print(completed.stdout, end="")
        if completed.stderr:
            print(completed.stderr, end="", file=sys.stderr)
        if completed.returncode != 0:
            raise SystemExit(
                "mutated exact-five clause made author evidence fail; "
                "unwatched-clause finding not reproduced"
            )
        if not completed.stdout.rstrip().splitlines()[-1].startswith("PASS:"):
            raise SystemExit("author evidence did not print its PASS sentinel")
        if NEW not in page.read_text(encoding="utf-8"):
            raise SystemExit("mutation did not persist through the evidence run")

    print(
        "PASS coverage mutation: false exact-six prose survived the full author "
        "driver unchanged; the Type-C census is not exit-determining"
    )
    print("failing input: a repaired driver that gates the census exits nonzero here")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
