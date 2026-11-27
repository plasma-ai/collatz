"""Reconstruct scalar minima, moving prices, digit kernels and controls.

Four sequential deterministic helpers regenerate all inputs and outputs.
Finite author checks support the displayed witnesses, not the universal proofs.
"""
import ast
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
NAMES = ("scalar_prices", "price_controls", "tail_density", "price_bridge")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    reports = {}
    for name in NAMES:
        driver = HERE / "util" / (name + ".py")
        check.check(
            name + "_explicit_guards",
            not any(isinstance(node, ast.Assert) for node in ast.walk(ast.parse(driver.read_text()))),
        )
        result = subprocess.run(
            [sys.executable, *(["-O"] if sys.flags.optimize else []),
             str(driver), str(output / (name + ".json"))],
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
    scalar = reports["scalar_prices"]
    controls = reports["price_controls"]
    dual = reports["tail_density"]
    price = reports["price_bridge"]
    coverage = {
        "fixed_directions": scalar["count"] == 1150,
        "nonleast_scalar_improvements": scalar["improvements"] == 254,
        "near_ceiling_directions": scalar["near_ceiling_count"] == 534,
        "near_ceiling_improvements": scalar["near_ceiling_improvements"] == 50,
        "exact_ecce_control": any(
            r["z"] == 62 and r["T"] == 0 and r["p"] == 1 and r["n"] == 4
            and r["s0"] == 9 and r["least_scalar_price"] == 239
            and r["scalar"] == 81 and r["price"] == 33
            and r["original_coefficients"] == [1, -3, -1, 11]
            for r in scalar["cases"]
        ),
        "independent_coefficient_boxes":
            [r["primitive_directions"] for r in controls["ecce"]] == [21, 7, 0],
        "phase_family": [r["r"] for r in controls["short_phase_family"]] == list(range(1, 9)),
        "primitive_envelopes": dual["envelope_checks"] == 140,
        "signed_cycle_lengths": [r["length"] for r in dual["signed_cycles"]] == [1, 3, 11],
        "formal_dual_control": dual["unbounded_formal_dual"]["length"] == 1590,
        "source_product_controls": len(dual["source_checks"]) == 3,
        "moving_short_lifts": price["short"]["moving_lifts"] == 372,
        "arbitrary_short_preimages": price["short"]["arbitrary_preimages"] == 4900,
        "near_ceiling_arbitrary_preimages": price["short"]["high_quality_arbitrary"] == 60,
        "whole_kernel_samples": price["digit_bridge"]["sampled_complete_kernel_rows"] == 700,
        "independent_digit_coefficient_box": price["digit_bridge"]["exhaustive_original_rows"] == 16,
        "digit_family_parameters":
            [r["K"] for r in price["digit_bridge"]["records"]] == [3, 9, 15, 21, 39, 81, 123],
        "signed_quinary_digit_controls":
            [(r["p"], r["beta"], r["y"]) for r in price["digit_bridge"]["controls"]]
            == [(3, -1, 1138), (5, 1, 62914)],
        "signed_vanishing_excluded": price["digit_bridge"]["signed_fixed_point_vanishing"] is True,
    }
    for name, okay in coverage.items():
        check.check(name, okay)
    return check.finish()


if __name__ == "__main__":
    sys.exit(main())
