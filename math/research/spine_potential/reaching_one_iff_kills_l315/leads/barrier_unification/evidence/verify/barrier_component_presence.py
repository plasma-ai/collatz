#!/usr/bin/env python3
# evidence: entry historical 2026-07-31
"""Reproduce the missing-Pi-0-2 finding on the exact frozen BARRIER tree.

The artifact root is a ``git archive`` extraction of the reviewed commit REV.
Run from the repository root: the page and driver are compared byte-for-byte
against ``git show REV:<path>``.
"""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path


# Not rerun; the text of that date is not retained.
REV = "2026-07-31T15:42:37Z"


SUBJECT_REL = Path(
    "math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification"
)
EXPECTED_FILES = {
    "_index.md",
    "evidence/_index.md",
    "evidence/main.py",
    "evidence/run.log",
}
AUTHENTICATED_FILES = ("_index.md", "evidence/main.py")
PI02 = re.compile(
    r"(?:\bpi\b|Π)\s*(?:[-_^]\s*)?0\s*(?:[-_^]\s*)?2"
    r"|arithmetical\s+hierarchy",
    re.IGNORECASE,
)


def frozen_bytes(relative: str) -> bytes:
    return subprocess.run(
        ["git", "show", f"{REV}:{SUBJECT_REL.as_posix()}/{relative}"],
        check=True,
        capture_output=True,
    ).stdout


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", type=Path, required=True)
    args = parser.parse_args()
    subject = args.artifact_root / SUBJECT_REL
    files = {str(path.relative_to(subject)) for path in subject.rglob("*") if path.is_file()}
    if files != EXPECTED_FILES:
        raise SystemExit(
            f"frozen BARRIER file inventory mismatch: got {sorted(files)!r}"
        )
    for relative in AUTHENTICATED_FILES:
        if (subject / relative).read_bytes() != frozen_bytes(relative):
            raise SystemExit(f"BARRIER {relative} does not match its bytes at commit {REV}")

    hits: list[tuple[str, int, str]] = []
    for relative in sorted(EXPECTED_FILES):
        path = subject / relative
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if PI02.search(line):
                hits.append((relative, number, line.strip()))
    if hits:
        for relative, number, line in hits:
            print(f"UNEXPECTED CARRIER {relative}:{number}: {line}")
        raise SystemExit("Pi-0-2 preamble is present; missing-carrier finding not reproduced")

    print(
        "PASS missing-carrier reproduction: exact frozen BARRIER inventory matched "
        f"and the page and driver equal their bytes at commit {REV}; "
        "no Pi-0-2 or arithmetical-hierarchy preamble occurs"
    )
    print("negative control: any matching preamble line makes this harness exit nonzero")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
