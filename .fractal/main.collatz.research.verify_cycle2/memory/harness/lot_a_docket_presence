#!/usr/bin/env python3
"""Reproduce the missing-Pi-0-2 finding on the exact frozen Lot A tree."""

from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path


LOT_REL = Path(
    "math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification"
)
EXPECTED_FILES = {
    "_index.md",
    "evidence/_index.md",
    "evidence/main.py",
    "evidence/run.log",
}
PAGE_SHA256 = "65f951daa22d73443d0cb2aacc70372a8de01b9fb6a18f0918bca854e60f3f08"
MAIN_SHA256 = "2d7795da1aa32342e76c667ce9e5e20674b5610440bb872feda0be0380e412e8"
PI02 = re.compile(
    r"(?:\bpi\b|Π)\s*(?:[-_^]\s*)?0\s*(?:[-_^]\s*)?2"
    r"|arithmetical\s+hierarchy",
    re.IGNORECASE,
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", type=Path, required=True)
    args = parser.parse_args()
    lot = args.artifact_root / LOT_REL
    files = {str(path.relative_to(lot)) for path in lot.rglob("*") if path.is_file()}
    if files != EXPECTED_FILES:
        raise SystemExit(
            f"frozen Lot A file inventory mismatch: got {sorted(files)!r}"
        )
    if digest(lot / "_index.md") != PAGE_SHA256:
        raise SystemExit("Lot A page digest does not match the commissioned pin")
    if digest(lot / "evidence/main.py") != MAIN_SHA256:
        raise SystemExit("Lot A evidence driver digest does not match the commissioned pin")

    hits: list[tuple[str, int, str]] = []
    for relative in sorted(EXPECTED_FILES):
        path = lot / relative
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if PI02.search(line):
                hits.append((relative, number, line.strip()))
    if hits:
        for relative, number, line in hits:
            print(f"UNEXPECTED CARRIER {relative}:{number}: {line}")
        raise SystemExit("Pi-0-2 preamble is present; missing-carrier finding not reproduced")

    print(
        "PASS missing-carrier reproduction: exact pinned Lot A inventory and "
        "digests matched; no Pi-0-2 or arithmetical-hierarchy preamble occurs"
    )
    print("negative control: any matching preamble line makes this harness exit nonzero")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
