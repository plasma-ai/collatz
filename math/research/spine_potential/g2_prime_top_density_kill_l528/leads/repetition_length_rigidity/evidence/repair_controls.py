#!/usr/bin/env python3
"""Exact controls for the repetition-inventory repair.

This does not prove the infinite inventory.  It records the counterexample to
the discarded gap-sum lemma, the actual generated horizon, and the nontrivial
geometric-series certificate.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def build(start: str, g0: int, ncodes: int) -> str:
    codes = start
    g = g0
    while len(codes) < ncodes:
        codes += "P" * g + "Q"
        g += 1
    return codes


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("repair_output"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    codes = build("PQQQPQPPPPPP", 3, 100_000 // 25)
    horizon = 25 * len(codes)
    assert horizon == 100_275

    # Recover the counterexample from the filed arithmetic tail rather than
    # merely checking the numerical tautology 5+6+7=18.
    tail = codes[len("PQQQPQPPPPPP"):]
    q_positions = [i for i, letter in enumerate(tail) if letter == "Q"]
    gaps = [b - a for a, b in zip(q_positions, q_positions[1:])]
    assert q_positions[:4] == [3, 8, 14, 21]
    assert gaps[:3] == [5, 6, 7]
    later_index = gaps.index(18)
    assert (q_positions[later_index], q_positions[later_index + 1]) == (146, 164)
    gap_counterexample = sum(gaps[:3])
    assert gap_counterexample == gaps[later_index] == 18
    assert 2**125 > 5**53

    report = {
        "result": "PASS",
        "discarded_gap_sum_claim": {
            "left_consecutive_gaps": [5, 6, 7],
            "sum": gap_counterexample,
            "later_gap": 18,
            "left_interval": [q_positions[0], q_positions[3]],
            "later_interval": [
                q_positions[later_index],
                q_positions[later_index + 1],
            ],
            "status": "counterexample",
        },
        "actual_generated_horizon": horizon,
        "geometric_certificate": {
            "inequality": "2^125 > 5^53",
            "consequence": "2^(-19/53) < 4/5, hence geometric sum < 5",
        },
        "standing": "finite controls only; infinite inventory open",
    }
    path = args.output_dir / "report.json"
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(
        f"REPAIR_CONTROLS PASS gap "
        f"{gaps[0]}+{gaps[1]}+{gaps[2]}={gap_counterexample}; "
        f"horizon {horizon}; 2^125>5^53"
    )
    print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
