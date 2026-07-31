#!/usr/bin/env python3
"""Mechanical half of the banned-ingredient audit."""

from __future__ import annotations

import argparse
from pathlib import Path
import re

REL = Path("g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    page = (args.root / REL / "_index.md").read_text()
    evidence = (args.root / REL / "evidence/main.py").read_text()
    if args.control:
        evidence += "\nXSTAR_USED_AS_BOUND = True\n"

    executable_patterns = {
        "X*": r"XSTAR|X_STAR|X\^\*",
        "verification floor": r"2\s*\*\*\s*71|2\^71|X0_VERIFY",
        "Hercher Thm 21": r"HERCHER[_ ]?(?:THM|THEOREM)[_ ]?21|THEOREM_?21|THM_?21",
        "SdW 3(d)": r"SIMONS|DEWEGER|SDW",
    }
    hits = {
        label: re.findall(pattern, evidence, flags=re.IGNORECASE)
        for label, pattern in executable_patterns.items()
    }
    bad = {label: rows for label, rows in hits.items() if rows}
    if bad:
        print(f"FAIL executable banned-input scan: {bad}")
        return 1

    proof = page.split("## Proof", 1)[1].split("## Saturation", 1)[0]
    proof_bad = re.findall(
        r"X\^\*|2\^\{?71\}?|Theorem 21|Simons.{0,20}Weger|SdW",
        proof,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if proof_bad:
        print(f"FAIL proof-section banned-input scan: {proof_bad}")
        return 1

    # Mentions elsewhere are disclosure/comparison surfaces, not inputs.  Make
    # their existence visible so the mechanical scan is never mistaken for the
    # manual ingredient audit.
    disclosure_counts = {
        "X*": len(re.findall(r"X\^\*", page)),
        "verification-floor literal": len(re.findall(r"2\^\{?71\}?", page)),
        "Theorem 21": len(re.findall(r"Theorem 21", page)),
        "SdW": len(re.findall(r"SdW|Simons.{0,20}Weger", page)),
    }
    print("PASS ingredient_scan")
    print(f"  executable hits={bad or 'none'}; proof-section hits=none")
    print(f"  disclosed/non-input mentions for manual review={disclosure_counts}")
    print("  manual chain: L2(c,d) -> R0; +1 run law -> R1/R2/R3; multiply R2 -> R4")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
