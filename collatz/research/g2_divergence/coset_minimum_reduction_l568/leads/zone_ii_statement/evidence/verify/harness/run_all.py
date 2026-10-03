#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Run every independent Zone-II audit leg; exit nonzero on any mismatch."""

from __future__ import annotations

import sys
import traceback

import author_gate_attack
import c1_coordinate
import c2_s1
import c3_gap
import c4_s2
import c5_deep
import c6_census_pole
import c7_sibling


MODULES = (
    ("C1", c1_coordinate.run),
    ("C2", c2_s1.run),
    ("C3", c3_gap.run),
    ("C4", c4_s2.run),
    ("C5", c5_deep.run),
    ("C6", c6_census_pole.run),
    ("C7", c7_sibling.run),
    ("author-gate", author_gate_attack.run),
)


def main() -> int:
    outputs: list[str] = []
    try:
        for name, run in MODULES:
            print(f"== verifier leg {name} ==", flush=True)
            lines = run()
            assert lines, name
            for line in lines:
                print(line, flush=True)
                outputs.append(line)
    except BaseException:
        print("ZONE-II VERIFIER HARNESS: FAIL", flush=True)
        traceback.print_exc()
        return 1

    corroborated = sum(" CORROBORATED:" in line for line in outputs)
    refuted = sum(" REFUTED:" in line for line in outputs)
    assert len(outputs) == 16
    assert corroborated == 15
    assert refuted == 1
    print(
        "ZONE-II VERIFIER HARNESS: PASS "
        f"({corroborated} corroborations, {refuted} reproduced refutation)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
