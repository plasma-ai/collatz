"""Reconstruct the exact first-return images, prices and failure controls.

Every helper regenerates its finite inputs and complete original prefix rows.
The universal statements are author proofs, not inferred from these checks.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
NAMES = ("span_controls", "conductor_checks", "paid_lifts")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    reports = {}
    for name in NAMES:
        result = subprocess.run(
            [sys.executable, *(["-O"] if sys.flags.optimize else []),
             str(HERE / "util" / (name + ".py"))],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        (output / (name + ".stdout")).write_text(result.stdout)
        (output / (name + ".stderr")).write_text(result.stderr)
        check.check(name, result.returncode == 0, result.stderr[-4000:])
        if result.returncode:
            return check.finish()
        try:
            reports[name] = json.loads((output / (name + ".json")).read_text())
        except (OSError, ValueError) as exc:
            check.check(name + "_report", False, repr(exc))
            return check.finish()
    span = reports["span_controls"]
    conductor = reports["conductor_checks"]
    paid = reports["paid_lifts"]
    coverage = {
        "full_content_grid": span["formula_checks"] == 78624,
        "all_support_chains": len(conductor["conductor_chains"]) == 12,
        "all_modular_controls": [r["q"] for r in conductor["modular_shadows"]] == [5, 25, 125],
        "all_short_paid_lifts": paid["short"]["paid_lifts"] == 2868,
        "all_long_images": paid["long"]["exact_image_and_price_cases"] == 280,
        "all_arbitrary_short_preimages": paid["arbitrary_preimages"] == 15360,
        "all_long_paid_targets": paid["long_paid"]["complete_paid_targets"] == 1176,
        "all_long_distortion_checks": paid["long_paid"]["arbitrary_preimage_distortion_cases"] == 5292,
        "all_positive_boundary_circuits": paid["higher_delay"]["boundary_circuit_cases"] == 41,
        "all_signed_quinary_boundaries": paid["higher_delay"]["boundary_control_cases"] == 270,
        "both_two_row_witnesses": len(paid["higher_delay"]["reconstructed_two_row_witnesses"]) == 2,
    }
    for name, okay in coverage.items():
        check.check(name, okay)
    return check.finish()


if __name__ == "__main__":
    sys.exit(main())
