#!/usr/bin/env python3
"""Fail-loud audits of the two frozen evidentiary surfaces.

This script does not import author code. It obtains each source file from the
pinned commit with ``git archive``, checks the lot-1 availability claim against
that commit, and mutation-tests the unasserted lot-2 resolvent paragraph in an
isolated node-local scratch directory.
"""

from __future__ import annotations

import io
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path


PIN = "000f274e3b86af8167b2a0700c6a80094d9da96b"
LOT1_DRAFT = (
    ".fractal/main.collatz.research.bt_d1_d3_cell/"
    "memory/obstruction_draft.md"
)
LOT1_SCRATCH = ".fractal/main.collatz.research.bt_d1_d3_cell/tmp"
LOT2_SHARPNESS = (
    "math/g2_divergence/L416_ks_mass_closing_composite/leads/"
    "ks_mass_duplication_tail/evidence/sharpness_check.py"
)
TRUE_TEXT = "sum_x w(x) = ||mu|| lambda/(lambda-1) < infinity,"
FALSE_TEXT = "sum_x w(x) = ||mu|| lambda/(lambda+1) < infinity,"


def repository_root() -> Path:
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=True,
        stdout=subprocess.PIPE,
        text=True,
    )
    return Path(result.stdout.strip())


def archived_bytes(root: Path, path: str) -> bytes:
    result = subprocess.run(
        ["git", "archive", PIN, path],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    )
    with tarfile.open(fileobj=io.BytesIO(result.stdout), mode="r:") as archive:
        member = archive.getmember(path)
        extracted = archive.extractfile(member)
        assert extracted is not None
        return extracted.read()


def lot1_missing_reproduction_tree(root: Path) -> None:
    draft = archived_bytes(root, LOT1_DRAFT).decode()
    normalized_draft = " ".join(draft.split())
    for marker in (
        "`tmp/attack/`",
        "`tmp/converge/`",
        "`tmp/resolve/`",
        "`tmp/review/repro/`",
        "each with an exact executable check",
    ):
        assert marker in normalized_draft, marker

    listing = subprocess.run(
        ["git", "ls-tree", "-r", "--name-only", PIN, "--", LOT1_SCRATCH],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
        text=True,
    ).stdout.splitlines()
    assert listing == [], listing
    print(
        "frozen lot 1 surface: exact executable checks are promised, "
        "but the named pinned tmp tree has zero files"
    )


def lot2_decoration_mutation(root: Path) -> None:
    original = archived_bytes(root, LOT2_SHARPNESS).decode()
    assert original.count(TRUE_TEXT) == 1
    mutant = original.replace(TRUE_TEXT, FALSE_TEXT)
    assert FALSE_TEXT in mutant and TRUE_TEXT not in mutant

    scratch = (
        root
        / ".fractal/main.collatz.research.verify_d1d3_thmr"
        / "tmp/harness_surface_audit"
    )
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)
    mutant_path = scratch / "mutated_sharpness_check.py"
    mutant_path.write_text(mutant)

    result = subprocess.run(
        [sys.executable, str(mutant_path), "--quick"],
        cwd=root,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=120,
    )
    assert result.returncode == 0, result.stdout
    assert FALSE_TEXT in result.stdout
    assert "ALL EXACT ASSERTIONS PASSED" in result.stdout
    print(
        "frozen lot 2 surface: false lambda/(lambda+1) norm mutation "
        "still reaches ALL EXACT ASSERTIONS PASSED"
    )


def main() -> int:
    root = repository_root()
    lot1_missing_reproduction_tree(root)
    lot2_decoration_mutation(root)
    print("FROZEN-SURFACE REFUTATION ASSERTIONS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
