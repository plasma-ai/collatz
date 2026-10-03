#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Frozen-byte helpers shared by the independent L573 audit legs."""

from __future__ import annotations

from contextlib import contextmanager
import io
from pathlib import Path, PurePosixPath
import subprocess
import tarfile
import tempfile
from typing import Iterator


# Not rerun; the text of that date is not retained.
PIN = "2026-07-30T13:18:49Z"
CLAIM_PATH = "math/g0_cycles/L573_m92_sparse_comb_conductor_sieve"


def _safe_extract(data: bytes, destination: Path) -> None:
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        for member in archive.getmembers():
            path = PurePosixPath(member.name)
            if path.is_absolute() or ".." in path.parts:
                raise RuntimeError(f"unsafe archive member: {member.name}")
        archive.extractall(destination, filter="data")


@contextmanager
def frozen_claim(repo_root: Path) -> Iterator[Path]:
    """Yield L573 extracted from the pinned commit, never a working tree."""
    result = subprocess.run(
        [
            "git",
            "-C",
            str(repo_root.resolve()),
            "archive",
            "--format=tar",
            PIN,
            "--",
            CLAIM_PATH,
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        # Hang guard on the git helper, not on the mathematics.
        timeout=60,
    )
    with tempfile.TemporaryDirectory(prefix="l573-frozen-") as tmp:
        root = Path(tmp)
        _safe_extract(result.stdout, root)
        claim = root / CLAIM_PATH
        if not claim.is_dir():
            raise RuntimeError("pinned L573 claim was not extracted")
        yield claim
