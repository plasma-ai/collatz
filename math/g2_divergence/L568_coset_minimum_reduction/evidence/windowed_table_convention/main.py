#!/usr/bin/env python3
"""Maintained convention pin: the live card clause and the frozen table."""

from __future__ import annotations

import hashlib
from pathlib import Path

CLAIM = Path(__file__).resolve().parents[2]

# The recognized card fragments, frozen verbatim in this leg's README;
# whitespace-normalized before comparison so YAML wrapping is immaterial.
CARD_PINS = [
    (
        "chain-head (least odd y with 2y < D per chain), per-prime "
        "(<2>-side family), chain-deduped, nine-rung reading",
        "ruled table filters",
    ),
    (
        "an independent exact recomputation in the live evidence tree",
        "live recomputation sentence",
    ),
]

# The frozen historical leg's committed table, pinned by content.
TABLE = CLAIM / "evidence/windowed_table_independent/windowed_table.csv"
TABLE_SHA256 = "0a54b76dee8e9d2e541540b56c2757ad07b8fb58300a670d391c037e9684b126"


def main() -> int:
    card_text = " ".join((CLAIM / "_index.md").read_text().split())
    for fragment, label in CARD_PINS:
        if " ".join(fragment.split()) not in card_text:
            raise SystemExit(
                f"card clause diverged from the maintained pin: {label}"
            )
    digest = hashlib.sha256(TABLE.read_bytes()).hexdigest()
    if digest != TABLE_SHA256:
        raise SystemExit(
            f"frozen table diverged: sha256={digest} expected={TABLE_SHA256}"
        )
    print(
        "CONVENTION_CURRENT PASS "
        f"card_pins={len(CARD_PINS)} table_sha256={digest}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
