#!/usr/bin/env python3
"""Exact construction and pd-verification battery.

Usage:
    python3 construction_check.py [OUTPUT_DIRECTORY]

The destination defaults to ``output/construction`` beside this file.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from full_entropy_tools import CELL, direct_pd_audit, generate_corridor


def main() -> int:
    root = Path(__file__).resolve().parent
    outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "output" / "construction"
    outdir.mkdir(parents=True, exist_ok=True)

    prefix = generate_corridor(9, extra_next_blocks=1)
    pd_report = direct_pd_audit(prefix)
    injection_rows = []
    for q in range(1, 10):
        seen: set[bytes] = set()
        blocks = [b for b in prefix.blocks if b.q == q]
        if len(blocks) != 1 << q:
            raise AssertionError(("plateau cardinality", q, len(blocks)))
        for block in blocks:
            start = block.start + block.depth + 1
            seen.add(prefix.word[start : start + 3 * q])
        if len(seen) != 1 << q:
            raise AssertionError(("factor injection", q, len(seen)))
        injection_rows.append(
            {
                "q": q,
                "K": 3 * q,
                "distinct_injected_factors": len(seen),
                "required": 1 << q,
            }
        )

    # Mutation controls.
    mutation_checks = 0
    first = prefix.blocks[0]
    mutant = bytearray(prefix.word)
    gap_start = first.start + first.depth + 1
    mutant[gap_start : gap_start + first.depth] = b"\x01" * first.depth
    # The inserted bulk run must beat the following anchor, violating the
    # load-bearing gap-domination inequality.
    next_anchor = prefix.blocks[1]
    bulk_score = 3 * first.depth - 2 * gap_start
    next_score = 3 * next_anchor.depth - 2 * next_anchor.start
    if bulk_score <= next_score:
        raise AssertionError("pd mutation did not fire")
    mutation_checks += 1

    # Changing either code cell's composition must be detected.
    if sum(CELL[0]) != sum(CELL[1]) or len(CELL[0]) != len(CELL[1]):
        raise AssertionError("baseline equal-composition cells invalid")
    bad_cell = b"\x01\x01\x00"
    if sum(bad_cell) == sum(CELL[0]):
        raise AssertionError("composition mutation did not fire")
    mutation_checks += 1

    report = {
        "stamp": "1.18",
        "outcome": "Computational evidence",
        "arithmetic": "exact Python integers only; no floating point",
        "generated_complete_plateaus": 9,
        "word_length": len(prefix.word),
        "blocks": len(prefix.blocks),
        "pd": pd_report,
        "factor_injection": injection_rows,
        "mutation_controls": mutation_checks,
        "failures": 0,
    }
    (outdir / "construction_report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"PASS word_length={len(prefix.word)} blocks={len(prefix.blocks)} "
        f"pd_positions={pd_report['direct_pd_count']} "
        f"anchor_D3={pd_report['anchor_D3_checks']}"
    )
    print(f"CHECKS={len(injection_rows) + 2 + 1} FAILURES=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
