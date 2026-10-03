#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Shared frozen-byte and assertion utilities for the independent L574 audit."""

from __future__ import annotations

import hashlib
import io
import subprocess
import tarfile
from pathlib import Path, PurePosixPath


# Not rerun; the text of that date is not retained.
PIN = "2026-07-30T13:18:49Z"
CLAIM_PATH = "math/g0_cycles/L574_corner_unit_interval_certificate"


class CheckFailure(AssertionError):
    """A load-bearing verifier predicate rejected its input."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


class Audit:
    """Small fail-loud printer used by every preserved leg."""

    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        marker = "PASS" if condition else "FAIL"
        suffix = f": {detail}" if detail else ""
        print(f"{marker}  {name}{suffix}")
        if not condition:
            self.failures.append(name)

    def control(self, name: str, rejected: bool, detail: str = "") -> None:
        marker = "CONTROL FLIPPED" if rejected else "CONTROL FAILURE"
        suffix = f": {detail}" if detail else ""
        print(f"{marker}  {name}{suffix}")
        if not rejected:
            self.failures.append("control: " + name)

    def finish(self) -> None:
        if self.failures:
            raise CheckFailure("; ".join(self.failures))


def _safe_extract_claim(tar_bytes: bytes, destination: Path) -> None:
    """Extract ordinary members below the one frozen claim path."""

    claim_root = PurePosixPath(CLAIM_PATH)
    with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as archive:
        for member in archive.getmembers():
            path = PurePosixPath(member.name)
            require(
                not path.is_absolute() and ".." not in path.parts,
                f"unsafe archive member {member.name}",
            )
            require(
                path == claim_root
                or claim_root in path.parents
                or path in claim_root.parents,
                f"archive member outside L574: {member.name}",
            )
            target = destination.joinpath(*path.parts)
            if member.isdir():
                target.mkdir(parents=True, exist_ok=True)
            elif member.isfile():
                source = archive.extractfile(member)
                require(source is not None, f"unreadable member {member.name}")
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read())
            else:
                raise CheckFailure(f"non-regular archive member {member.name}")


def frozen_claim(repo_root: Path, destination: Path) -> tuple[Path, str]:
    """Materialize the complete claim from the pin and return its SHA-256."""

    require(not destination.exists(), f"fresh destination required: {destination}")
    archived = subprocess.run(
        ["git", "archive", "--format=tar", PIN, CLAIM_PATH],
        cwd=repo_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        # Hang guard on the git helper, not on the mathematics.
        timeout=120,
    )
    require(
        archived.returncode == 0,
        "git archive failed: "
        + archived.stderr.decode("utf-8", errors="replace").strip(),
    )
    destination.mkdir(parents=True)
    _safe_extract_claim(archived.stdout, destination)
    digest = hashlib.sha256(archived.stdout).hexdigest()
    return destination / CLAIM_PATH, digest


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()
