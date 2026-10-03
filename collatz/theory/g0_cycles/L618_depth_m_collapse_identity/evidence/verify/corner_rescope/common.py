# evidence: entry historical 2026-07-30
"""Shared, stdlib-only utilities for the frozen L618 audit harness."""

from __future__ import annotations

import hashlib
import io
import subprocess
import tarfile
from pathlib import Path, PurePosixPath


# Not rerun; the text of that date is not retained.
PIN = "2026-07-30T13:18:49Z"
CLAIM = "math/g0_cycles/L618_depth_m_collapse_identity"


class CheckFailure(RuntimeError):
    """A fail-loud audit predicate did not hold."""


class Audit:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        passed = bool(condition)
        suffix = f" — {detail}" if detail else ""
        print(f"{'PASS' if passed else 'FAIL'}  {name}{suffix}")
        if not passed:
            self.failures.append(name)

    def finish(self, marker: str) -> None:
        if self.failures:
            raise CheckFailure("failed checks: " + ", ".join(self.failures))
        print(marker)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_bytes(
    repo_root: Path, revision: str, path: str, *, timeout: int = 60
) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "show", f"{revision}:{path}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )
    return result.stdout


def git_text(
    repo_root: Path, revision: str, path: str, *, timeout: int = 60
) -> str:
    return git_bytes(repo_root, revision, path, timeout=timeout).decode("utf-8")


def git_archive(
    repo_root: Path,
    revision: str,
    paths: list[str],
    *,
    timeout: int = 120,
) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "archive", revision, "--", *paths],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )
    return result.stdout


def safe_extract(data: bytes, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        for member in archive.getmembers():
            path = PurePosixPath(member.name)
            require(
                not path.is_absolute() and ".." not in path.parts,
                f"unsafe archive member: {member.name}",
            )
        archive.extractall(destination, filter="data")


def ledger_row(ledger: str, claim_id: str) -> list[str]:
    prefix = f"| {claim_id} |"
    matches = [line for line in ledger.splitlines() if line.startswith(prefix)]
    require(
        len(matches) == 1,
        f"expected exactly one {claim_id} ledger row, found {len(matches)}",
    )
    # TeX uses bare ``|``; generated table delimiters are space-padded.
    cells = [cell.strip() for cell in matches[0][2:-2].split(" | ")]
    require(len(cells) == 7, f"malformed ledger row for {claim_id}")
    return cells
