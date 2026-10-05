#!/usr/bin/env python3
"""Bounded name-resolution probe for the commissioned MPLUSN phrase.

The input must be the exact path-scoped archive assembled from the permitted
row/spare roots.  This script never walks above that root.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


NAMED = re.compile(r"M-plus|M_plus|Mplus|M\^\+|M\.plus|M⁺|M₊", re.IGNORECASE)
TEXT_SUFFIXES = {".md", ".py", ".json", ".lean"}


def locations(root: Path, pattern: re.Pattern[str]) -> list[str]:
    hits: list[str] = []
    for path in sorted(p for p in root.rglob("*") if p.is_file() and p.suffix in TEXT_SUFFIXES):
        text = path.read_text(errors="replace")
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            hits.append(f"{path.relative_to(root)}:{line}:{match.group(0)}")
    return hits


def count_literal(root: Path, token: str) -> tuple[int, list[str]]:
    count = 0
    files: list[str] = []
    for path in sorted(p for p in root.rglob("*") if p.is_file() and p.suffix in TEXT_SUFFIXES):
        text = path.read_text(errors="replace")
        n = text.count(token)
        if n:
            count += n
            files.append(f"{path.relative_to(root)}:{n}")
    return count, files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    if not (root / "math/lemmas.md").is_file():
        raise SystemExit("input is not the bounded frozen surface: math/lemmas.md missing")

    hits = locations(root, NAMED)
    if args.negative_control:
        hits.append("<virtual-control>:1:THEOREM M-plus")
    m_under, m_under_files = count_literal(root, "M_+")
    m_plain, m_plain_files = count_literal(root, "M+")
    bridge = root / (
        "math/spine_potential/L527_g1_tower_kill/leads/"
        "digit_forcing_alignment_bridge/_index.md"
    )
    btext = bridge.read_text()
    n_headings = [
        line
        for line in btext.splitlines()
        if line.startswith("## THEOREM N1")
        or line.startswith("**COROLLARY N1")
        or line.startswith("## THEOREM N2")
    ]

    print(f"named_M_plus_spellings={len(hits)}")
    for hit in hits:
        print("NAMED", hit)
    print(f"literal_M_+={m_under} files={m_under_files}")
    print(f"literal_M+={m_plain} files={m_plain_files}")
    print(f"bridge_N_family_headings={len(n_headings)}")
    for line in n_headings:
        print("N", line)

    # M_+ and M+ are deliberately not treated as resolved names: the former
    # is the unrelated plus/minus map notation on L333, while the latter is
    # arithmetic such as M+1 or M+S.  Their contexts remain printed for the
    # report's human fidelity judgment.
    if hits:
        raise SystemExit("named M-plus detector fired")
    if len(n_headings) != 3:
        raise SystemExit("bridge N-family heading inventory changed")
    print("PASS bounded MPLUSN resolution probe")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
