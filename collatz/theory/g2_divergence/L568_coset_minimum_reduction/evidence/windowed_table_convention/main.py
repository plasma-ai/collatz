#!/usr/bin/env python3
"""Maintained convention pin: the live card clauses."""

from __future__ import annotations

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


def main() -> int:
    card_text = " ".join((CLAIM / "_index.md").read_text().split())
    for fragment, label in CARD_PINS:
        if " ".join(fragment.split()) not in card_text:
            raise SystemExit(
                f"card clause diverged from the maintained pin: {label}"
            )
    print(f"CONVENTION_CURRENT PASS card_pins={len(CARD_PINS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
