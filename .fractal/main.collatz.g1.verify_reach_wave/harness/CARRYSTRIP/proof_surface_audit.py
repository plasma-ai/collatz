#!/usr/bin/env python3
"""Exact proof-surface and consequence audit for the pinned lead."""

from __future__ import annotations

import argparse
import json
import re
from fractions import Fraction
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("subject_dir", type=Path)
    parser.add_argument("--require-complete-proof-surface", action="store_true")
    args = parser.parse_args()

    page_path = args.subject_dir / "_index.md"
    checker_path = args.subject_dir / "evidence" / "compatibility_transport_check.py"
    page = page_path.read_text()
    checker = checker_path.read_text()

    standalone_s_pattern = r"(?<![A-Za-z0-9_])S(?![A-Za-z0-9_])"
    standalone_s_matches = list(re.finditer(standalone_s_pattern, page))
    standalone_s_contexts = [
        page[max(0, match.start() - 45) : match.end() + 55].replace("\n", " ")
        for match in standalone_s_matches
    ]
    s_definitions = re.findall(
        r"(?m)^\s*(?:[-*]\s*)?(?:`|\\\()?S(?:`|\\\))?\s*(?::=|=|is\b)", page
    )
    missing_proof_name = "COMPATIBILITY_TRANSPORT.md"
    checker_names_missing = missing_proof_name in checker and not any(
        candidate.name == missing_proof_name
        for candidate in args.subject_dir.rglob(missing_proof_name)
    )

    # The actual exceptional anchor (seed 49, time 6, O=2, d=3) satisfies
    # the strip inequality.  The displayed lower bound is equivalent to the
    # reverse power inequality and therefore fails at that anchor.
    o_value, depth = 2, 3
    exceptional = 3 ** (41 * o_value) < 2 ** (55 * depth)
    displayed_lower_bound_power_form = 3 ** (41 * o_value) >= 2 ** (55 * depth)

    checks = {
        "standalone_S_occurrences": len(standalone_s_matches),
        "standalone_S_contexts": standalone_s_contexts,
        "S_definitions": len(s_definitions),
        "checker_names_absent_COMPATIBILITY_TRANSPORT_md": checker_names_missing,
        "seed49_anchor_is_exceptional": exceptional,
        "displayed_lower_bound_holds_at_seed49_exception": displayed_lower_bound_power_form,
        "3^41<2^65": 3**41 < 2**65,
        "2^79<3^50": 2**79 < 3**50,
        "coefficient_gap": str(Fraction(41, 14) - Fraction(120, 41)),
        "rational_L328_comparison": Fraction(553, 1375) > Fraction(1, 360),
    }
    finding = (
        # One occurrence names an odd-step series (followed by S_N); the other
        # is the scalar in the strip-closing coefficient chain.  No scalar S,
        # and in particular no S=O_j-O_i, is defined.
        len(standalone_s_matches) == 2
        and not s_definitions
        and checker_names_missing
        and exceptional
        and not displayed_lower_bound_power_form
        and checks["coefficient_gap"] == "1/574"
        and checks["3^41<2^65"]
        and checks["2^79<3^50"]
        and checks["rational_L328_comparison"]
    )
    checks["PROOF_SURFACE_FINDINGS_REPRODUCED"] = finding
    print(json.dumps(checks, indent=2, sort_keys=True))

    if args.require_complete_proof_surface:
        # Named failing input: the filed surface is not complete while its
        # only standalone S is undefined and its checker points to an absent
        # proof artifact.
        return 0 if s_definitions and not checker_names_missing else 1
    return 0 if finding else 1


if __name__ == "__main__":
    raise SystemExit(main())
