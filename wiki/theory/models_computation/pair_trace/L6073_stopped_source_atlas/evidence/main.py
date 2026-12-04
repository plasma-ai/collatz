"""Check complete finite stopped atlases and paired-carry controls.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6073_stopped_source_atlas/evidence/main.py
Full and quick modes coincide; expected under one minute and 1 GiB.
Dependencies are the standard library and repository Checker/evidence_parser.
Uses exact integers and Fraction. Every odd source below 39, 91, 4699
and 27 is followed to its first coefficient contraction; failure to
contract before the guard is an error. Also checks both adjacent
cylinders, two rational controls, eight positive finite realizers,
the 39-symbol witness, and both shifted-ceiling map controls.
Finite termination here is not a general contraction theorem; no
infinite integer GE exclusion or fixed-source rank is asserted.
"""

import importlib.util
import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    spec = importlib.util.spec_from_file_location(
        "atlas_checks", HERE / "util" / "atlas_checks.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.main()
    rows = result["stopped_atlas_tests"]
    checker.check(
        "complete source pools with exact coefficient stopping",
        [
            (row["source"], row["odd_sources"], row["atlas_states"],
             row["max_state"], row["max_stop_time"])
            for row in rows
        ]
        == [(39, 19, 92, 4616, 59), (91, 45, 147, 4616, 59),
            (4699, 2349, 6276, 4076810, 81), (27, 13, 29, 80, 7)],
    )
    checker.check(
        "conditional GE deadlines",
        [row["GE_blocks_past_atlas_height"] for row in rows] == [8, 7, 11, None],
    )
    checker.check(
        "original 27 first strict gain and full guard",
        rows[3]["first_gain"] == {
            "time": 59, "endpoint": 23, "donor": 15, "M": 1, "P": 1,
            "carry": 1, "word": "1", "Theta": str(module.F(2**58, 3**36)),
        },
    )
    checker.check(
        "exact rational cycle fixtures",
        all(row["cycle_word"] == "111111000101000110100010001"
            and row["cycle_carry"] == 88800019
            for row in result["rational_controls"]),
    )
    checker.check(
        "positive finite realizers kept separate from rational controls",
        [(row["block"], row["k"]) for row in result["positive_finite_families"]]
        == [(i, k) for i in (0, 1) for k in (3, 30, 57, 84)],
    )
    checker.check(
        "39-symbol full guard retained after pruning",
        result["39_symbol_head_retained"]["carry"] == 850533952163
        and result["39_symbol_head_retained"]["Theta"] == 32,
    )
    checker.check(
        "unchanged shifted ceiling fails both controls",
        result["controls"]["unchanged_J_ceiling_transfers"] is False,
    )
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "exact_checks.json").write_text(json.dumps(result, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
