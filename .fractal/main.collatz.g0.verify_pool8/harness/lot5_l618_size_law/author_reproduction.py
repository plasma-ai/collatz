#!/usr/bin/env python3
"""Compare a fresh default probe run with the committed receipt."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--committed", required=True, type=Path)
    parser.add_argument("--generated", required=True, type=Path)
    args = parser.parse_args()
    committed = args.committed
    generated = args.generated

    committed_pairs = committed / "pairs.tsv"
    generated_pairs = generated / "pairs.tsv"
    if committed_pairs.read_bytes() != generated_pairs.read_bytes():
        raise AssertionError(
            "pairs.tsv is not byte-identical: "
            f"committed={sha256(committed_pairs)} generated={sha256(generated_pairs)}"
        )

    a = json.loads((committed / "result.json").read_text())
    b = json.loads((generated / "result.json").read_text())
    differing = sorted(key for key in set(a) | set(b) if a.get(key) != b.get(key))
    if differing not in ([], ["elapsed_seconds"]):
        raise AssertionError(f"result.json semantic mismatch outside elapsed_seconds: {differing}")
    if b.get("status") != "complete" or b.get("pair_count") != 135:
        raise AssertionError(f"bad fresh status/count: {b.get('status')!r}/{b.get('pair_count')!r}")
    for key in ("split_exceptions", "sandwich_exceptions", "valuation_exceptions"):
        if b.get(key) != []:
            raise AssertionError(f"fresh {key} is not empty: {b.get(key)!r}")
    if b.get("gmpy2_version") != "2.3.1":
        raise AssertionError(f"unexpected backend receipt: {b.get('gmpy2_version')!r}")

    byte_equal = (committed / "result.json").read_bytes() == (
        generated / "result.json"
    ).read_bytes()
    print(
        "AUTHOR_REPRO PASS pairs_byte_equal=true "
        f"result_equal_except_elapsed=true result_byte_equal={str(byte_equal).lower()}"
    )
    if not byte_equal:
        print(
            "REPRO_SURFACE committed result.json cannot be byte-reproduced because "
            f"elapsed_seconds changes ({a['elapsed_seconds']} -> {b['elapsed_seconds']})"
        )


if __name__ == "__main__":
    main()
