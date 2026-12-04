"""Check quotient decoding, both seams and returned-sum corrections.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/main.py

Arithmetic is exact Python integers and Fraction. Inputs are the sibling
affine_prefix/evidence/assets/sources.json and the explicit words and formulas
in util/. Check every positive half word in the stated small cells; all signed
quotient phases and first successful dyadic scales; paired lifts at K=1,2,3,8;
all conservative orientations and all constant integer shifts in the derived
finite bounds; every row pair in the certified global-minimum bounds; four
midpoint family instances; and the seven signed/multiplier controls.

Expected runtime is under one minute, memory below 1 GiB. Quick has the same
coverage. The all-horizon and infinite-family proofs are in the claim pages.
These author checks do not establish the ordinary constant-3 unit supplier.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import closed_modes, sum_repairs


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    result = {}
    jobs = (
        ("fixtures", closed_modes.fixture_tests),
        ("quotient_repairs", closed_modes.quotient_tests),
        ("paired_lifts", closed_modes.paired_lifts),
        ("signed_controls", closed_modes.signed_controls),
        ("conservative", sum_repairs.first_tests),
        ("affine", sum_repairs.affine_tests),
        ("phase_correction", sum_repairs.phase_correction_tests),
        ("scalar", sum_repairs.scalar_checks),
        ("midpoint_obstruction", sum_repairs.midpoint_obstruction),
    )
    for label, function in jobs:
        try:
            result[label] = function()
        except Exception as exc:
            checker.check(label, False, f"{type(exc).__name__}: {exc}")
        else:
            checker.check(label, True)
    if all(k in result for k in ("conservative", "affine", "phase_correction")):
        try:
            sum_repairs.check_report(result)
        except Exception as exc:
            checker.check("complete split and minimum reports", False, str(exc))
        else:
            checker.check("complete split and minimum reports", True)
    if "quotient_repairs" in result:
        rows = result["quotient_repairs"]
        checker.check(
            "two inhabited quotient failures",
            len(rows) == 2 and [r["native_half_words"] for r in rows] == [462, 504],
        )
        checker.check(
            "first dyadic repair scales",
            all(r["first_repair"] for r in rows)
            and [r["first_repair"]["k"] for r in rows] == [1, 4],
        )
        checker.check(
            "complete quotient residue counts",
            [r["distinct_half_residues"] for r in rows] == [418, 2749],
        )
    if "fixtures" in result:
        fixtures = result["fixtures"]
        checker.check(
            "complete required half cells",
            [r["target_count"] for r in fixtures["required"]] == [6, 12870],
        )
        checker.check(
            "full-M native exclusion cutoffs",
            [r["bound"]["cutoff"] for r in fixtures["mirrors"]] == [6221, 7986],
        )
    if "signed_controls" in result:
        checker.check(
            "all specified signed controls", len(result["signed_controls"]) == 7
        )
    out = Path(__file__).resolve().parent / "output"
    out.mkdir(exist_ok=True)
    (out / "checks.json").write_text(
        json.dumps(result, indent=2, default=closed_modes.serialize) + "\n"
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
