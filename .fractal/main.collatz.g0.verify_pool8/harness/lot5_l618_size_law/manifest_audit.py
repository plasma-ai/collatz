#!/usr/bin/env python3
"""Check the size-law receipt manifest against every committed payload file."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt-dir", required=True, type=Path)
    args = parser.parse_args()
    root = args.receipt_dir

    entries: dict[str, str] = {}
    for lineno, raw in enumerate((root / "SHA256SUMS.txt").read_text().splitlines(), 1):
        parts = raw.split()
        if len(parts) != 2:
            raise AssertionError(f"manifest line {lineno} is not HASH NAME: {raw!r}")
        claimed, name = parts
        if name in entries:
            raise AssertionError(f"duplicate manifest entry: {name}")
        entries[name] = claimed

    # The manifest and the generated keeper index are metadata.  Every other
    # committed file in this receipt directory is a hashed payload.
    expected = {
        path.name
        for path in root.iterdir()
        if path.is_file() and path.name not in {"SHA256SUMS.txt", "_index.md"}
    }
    if set(entries) != expected:
        raise AssertionError(
            f"manifest payload set mismatch: entries={sorted(entries)}, "
            f"expected={sorted(expected)}"
        )
    for name in sorted(expected):
        actual = digest(root / name)
        if entries[name] != actual:
            raise AssertionError(
                f"manifest hash mismatch {name}: claimed={entries[name]} actual={actual}"
            )

    print(f"MANIFEST PASS payloads={','.join(sorted(expected))}")


if __name__ == "__main__":
    main()
