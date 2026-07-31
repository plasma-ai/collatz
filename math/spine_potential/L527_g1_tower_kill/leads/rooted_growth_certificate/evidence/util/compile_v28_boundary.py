#!/usr/bin/env python3
"""Compile and validate the finite V=28 search boundary from saved beams.

This deliberately makes no nonexistence claim.  A completed beam is still a
heuristic pruning computation; the report records exactly which finite search
envelopes were executed and where the certified V=27 seed first fails.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEFAULT_BEAM_DIR = HERE.parent / "assets" / "beam_records"

COMPLETE_RUNS = (
    *(f"beam_v28_equal_seed{seed}_b40k.json" for seed in range(1, 9)),
    "beam_v28_equal_focus_b40k.json",
    *(f"beam_v28_D12_seed{seed}_b40k.json" for seed in range(1, 5)),
    *(f"beam_v28_minimal_seed{seed}_b40k.json" for seed in range(1, 3)),
)

CHECKPOINT_RUNS = (
    "beam_v28_equal_b240000.json",
    "beam_v28_D12_seed3_b160k.json",
)


def checked_run(path: Path, require_complete: bool) -> dict[str, object]:
    data = json.loads(path.read_text())
    scope = data["scope"]
    rows = data["rows"]
    completed = data["completed_depth"]

    assert scope["V"] == 28
    assert completed == len(rows)
    assert [row["h"] for row in rows] == list(range(1, completed + 1))
    assert data["complete"] is (completed == scope["max_depth"])
    assert data["witness"] is None
    assert rows
    if require_complete:
        assert data["complete"] is True
    else:
        assert data["complete"] is False

    lawful_floors = [row["best_guard_legal_bits_minus_h"] for row in rows]
    word = scope["word"]
    equal_run_depth = None
    for depth in range(1, len(word)):
        if word == ([1] * depth + [0]) * 3:
            equal_run_depth = depth
            break
    return {
        "file": path.name,
        "status": "complete" if data["complete"] else "fixed checkpoint",
        "design": scope["design"],
        "equal_run_depth": equal_run_depth,
        "word_length": len(word),
        "root_rows": scope["root_rows"],
        "beam": scope["beam"],
        "hash_seed": scope["hash_seed"],
        "good_small_pct": scope["good_small_pct"],
        "good_hash_pct": scope["good_hash_pct"],
        "completed_depth": completed,
        "requested_depth": scope["max_depth"],
        "final_lawful_floor": lawful_floors[-1],
        "minimum_lawful_floor": min(lawful_floors),
        "witness": None,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--witness-report",
        type=Path,
        required=True,
    )
    parser.add_argument(
        "--beam-dir",
        type=Path,
        default=DEFAULT_BEAM_DIR,
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=HERE / "v28_boundary.json",
    )
    args = parser.parse_args()

    witness = json.loads(args.witness_report.read_text())
    assert witness["status"] == "PASS"
    assert witness["bitlength"] == 94
    triples = lambda rows: [[r["r"], r["d"], r["Q"]] for r in rows]
    assert triples(witness["post_tape"]) == [[94, 10, 28], [105, 10, 28]]
    assert triples(witness["compliant_pd_prefix"])[0] == [54, 39, 28]
    sweep = witness["sweep_post_tape_k"]
    assert int(sweep["27"]) == 2
    assert int(sweep["28"]) == 0

    complete = [
        checked_run(args.beam_dir / name, True) for name in COMPLETE_RUNS
    ]
    checkpoints = [
        checked_run(args.beam_dir / name, False) for name in CHECKPOINT_RUNS
    ]

    # Pin the intended independent completed envelopes, rather than silently
    # accepting a differently sized computation under the same filename.
    equal = [row for row in complete if "equal_seed" in row["file"]]
    assert len(equal) == 8
    assert {(row["beam"], row["completed_depth"]) for row in equal} == {
        (40_000, 140)
    }
    d12 = [row for row in complete if "D12_seed" in row["file"]]
    assert len(d12) == 4
    assert {
        (row["equal_run_depth"], row["beam"], row["completed_depth"])
        for row in d12
    } == {
        (12, 40_000, 120)
    }
    minimal = [row for row in complete if "minimal_seed" in row["file"]]
    assert len(minimal) == 2
    assert {(row["beam"], row["completed_depth"]) for row in minimal} == {
        (40_000, 140)
    }
    focus = [row for row in complete if "equal_focus" in row["file"]]
    assert len(focus) == 1
    assert (focus[0]["beam"], focus[0]["completed_depth"]) == (40_000, 140)

    report = {
        "status": "PASS",
        "outcome": "computational evidence only; V=28 remains unsettled",
        "settled_frontier": "V <= 27",
        "first_unsettled_threshold": 28,
        "exact_blocker_for_the_V27_seed": {
            "n": int(witness["n"]),
            "anchor": [54, 39, 28],
            "reason": "strict clearance Q > V fails by equality at V=28",
        },
        "completed_heuristic_envelopes": complete,
        "fixed_checkpoints": checkpoints,
        "interpretation": (
            "No saved beam found a witness.  Beam pruning is not exhaustive, "
            "so this is neither a refutation at V=28 nor evidence of a "
            "universal structural lower bound."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PASS",
        f"complete={len(complete)}",
        f"checkpoints={len(checkpoints)}",
        "first_unsettled=28",
        f"report={args.output}",
    )


if __name__ == "__main__":
    main()
