#!/usr/bin/env python3
"""Exact unit and artifact checks for the D4 guard-legal-floor repair."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from exact_good_beam import State, all_floor, guard_legal_floor


def state(x: int, count: int) -> State:
    return State(x, 0, 0, count, 0, 0)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--beam-output",
        type=Path,
        action="append",
        default=[],
        help="optional completed/checkpoint beam JSON to audit",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("d4_repair_unit.json"),
    )
    args = parser.parse_args()

    # The illegal state has the tempting tape gap.  This is the exact D4
    # failure mode: the legacy floor says crossing, the lawful floor does not.
    h = 10
    fixture = {
        255: state(255, 0),       # bitlength 8, gap -2, guard-illegal
        4095: state(4095, 2),     # bitlength 12, gap +2, guard-legal
        8191: state(8191, 3),     # bitlength 13, gap +3, guard-legal
    }
    legacy = all_floor(fixture, h)
    lawful = guard_legal_floor(fixture, h)
    assert legacy == -2
    assert lawful == 2
    assert guard_legal_floor({1: state(1, 0)}, h) is None

    audited = []
    for path in args.beam_output:
        payload = json.loads(path.read_text())
        rows = payload["rows"]
        assert rows, path
        for row in rows:
            assert "best_guard_legal_bits_minus_h" in row, (path, row)
            g = row["best_guard_legal_bits_minus_h"]
            # A retained exact-good state exists iff the lawful floor exists.
            assert (g is None) == (row["retained_exact_good"] == 0), (path, row)
            # Restricting a minimum cannot improve it.
            if g is not None:
                assert g >= row["best_bits_minus_h"], (path, row)
            # Candidate generation is keyed to exact-good states; any actual
            # size candidate forces a nonpositive lawful floor.
            if row["size_candidates"]:
                assert g is not None and g <= 0, (path, row)
        audited.append(
            {
                "path": path.name,
                "rows": len(rows),
                "completed_depth": payload.get("completed_depth"),
                "last_guard_legal_floor": rows[-1][
                    "best_guard_legal_bits_minus_h"
                ],
            }
        )

    report = {
        "status": "PASS",
        "fixture": {
            "h": h,
            "legacy_floor": legacy,
            "guard_legal_floor": lawful,
            "mutation_control": "legacy crossing is produced only by a guard-illegal state",
        },
        "audited_beam_outputs": audited,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PASS",
        f"legacy_floor={legacy}",
        f"guard_legal_floor={lawful}",
        f"beam_outputs={len(audited)}",
        f"report={args.output}",
    )


if __name__ == "__main__":
    main()
