"""Run all exact finite checks described in coverage.md.

Dependencies: the Python standard library and this repository's tools package.
All generated data go to --outdir (default: output beside this script).
No reduced quick mode is supplied; every invocation checks the full scope.
Expected runtime: a few seconds for the complete finite domain.
"""

import json
from pathlib import Path
import sys

# Direct script execution and package execution use the same relative imports.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = Path(__file__).resolve().parent.name
sys.dont_write_bytecode = True

from tools import Checker, evidence_parser
from .util import (
    adaptive_residues,
    cross_ratios,
    interpolation,
    lower_moments,
    prefix_lift,
    joint_precision,
    moving_windows,
    positive_weight_cone,
    prefix_powers,
    quadratic_optimum,
    quadratic_prefixes,
    short_reset_precision,
)
from .util.checking import ObligationFailure, bind_checker, require, scope
from .util.fixtures import base_fixtures, lower_fixtures
from .util.scope_pins import check_quoted_outputs


def main(argv=None):
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
        help="directory for disposable exact JSON results",
    )
    parser.add_argument(
        "--verbose", action="store_true", help="print every Checker obligation"
    )
    arguments = parser.parse_args(argv)
    checker = Checker(quiet=not arguments.verbose)
    bind_checker(checker)
    results = {}
    try:
        with scope("complete ordinary fixtures"):
            fixtures = base_fixtures()
            extended = lower_fixtures(fixtures)
        tasks = (
            ("reciprocal_interpolation", lambda: interpolation.run(fixtures)),
            ("reciprocal_cross_ratios", cross_ratios.run),
            ("prefix_lift", prefix_lift.run),
            ("adaptive_bank_residues", lambda: adaptive_residues.run(fixtures)),
            ("lower_moment_guard", lambda: lower_moments.run(extended)),
            ("quadratic_global_optimum", quadratic_optimum.run),
            ("short_reset_precision", short_reset_precision.run),
            ("positive_prefix_quadratics", quadratic_prefixes.run),
            ("joint_weight_precision", joint_precision.run),
            ("positive_weight_cone", positive_weight_cone.run),
            ("positive_prefix_powers", prefix_powers.run),
            ("moving_windows", moving_windows.run),
        )
        for name, task in tasks:
            with scope(name):
                results[name] = task()
            print(f"PASS: {name}")
        # These checks verify the declared finite coverage.
        require(
            len(results["reciprocal_interpolation"]) == 6,
            "coverage: six reciprocal fixtures",
        )
        require(
            len(results["reciprocal_cross_ratios"]) == 3,
            "coverage: three graph fixtures",
        )
        require(
            len(results["adaptive_bank_residues"]) == 24,
            "coverage: all 24 exact coefficient minima",
        )
        circuit_records = [r for r in results["lower_moment_guard"] if "circuits" in r]
        circuit_count = sum(
            row["circuits"] for record in circuit_records for row in record["circuits"]
        )
        require(
            len(circuit_records) == 5 and circuit_count == 164,
            "coverage: five circuit fixtures and all 164 circuits",
        )
        global_data = results["quadratic_global_optimum"]
        global_rows = global_data["rows"]
        require(
            [row["branch_count"] for row in global_rows] == [54, 190, 26],
            "coverage: all 270 D2 root-order/parity progression minima",
        )
        require(
            len(global_data["constant_branch_controls"]) == 6,
            "coverage: six constant-endpoint progression controls",
        )
        require(
            [row["selected_B"] for row in global_rows]
            == ["-6565", "-617673396334404", "-2178"],
            "quoted D2 all-integer-parameter optima",
        )
        short_rows = results["short_reset_precision"]
        require(
            len(short_rows) == 13,
            "coverage: 13 original adjacent pairs, 17 signed parameters each",
        )
        quadratic_data = results["positive_prefix_quadratics"]
        require(
            len(quadratic_data["full_lifts"]) == 35,
            "coverage: 35 complete quadratic comparator lifts",
        )
        require(
            quadratic_data["direct_content_cases"] == 3031,
            "coverage: all 3031 primitive positive-form content controls",
        )
        d23_rows = quadratic_data["d23_full_lifts"]
        require(
            len(d23_rows) == 105
            and sum(row["raw_norm_winner"] for row in d23_rows) == 22,
            "coverage: 105 D23 root branches and 22 joint CRT minima",
        )
        joint_data = results["joint_weight_precision"]
        joint_rows = joint_data["rows"]
        require(
            joint_data["content_cases"] == 15360
            and joint_data["signed_quinary_cases"] == 18,
            "coverage: 15360 local content cases and 18 signed/quinary cases",
        )
        require(
            len(joint_rows) == 33
            and sum(row["construction"] == "unit_coin" for row in joint_rows) == 6,
            "coverage: 27 joint positive-cone lifts and six unit-coin lifts",
        )
        cone_data = results["positive_weight_cone"]
        require(
            cone_data["controls"]["small_optima"] == 2380
            and len(cone_data["rows"]) == 28,
            "coverage: 2380 exhaustive cone minima and 28 ternary-weight lifts",
        )
        power_rows = results["positive_prefix_powers"]
        require(
            len(power_rows) == 39
            and sum(
                row.get("weight_selection") == "source_and_content_CRT"
                for row in power_rows
            )
            == 15,
            "coverage: 24 positive-power lifts and 15 joint CRT-weight lifts",
        )
        moving_data = results["moving_windows"]
        require(
            moving_data["exact_window_checks"] == 36 and len(moving_data["pairs"]) == 3,
            "coverage: 36 complete moving windows and three paid adjacent images",
        )
        added_full_lifts = (
            len(global_rows)
            + len(quadratic_data["full_lifts"])
            + len(d23_rows)
            + len(joint_rows)
            + len(cone_data["rows"])
            + len(power_rows)
        )
        require(
            added_full_lifts == 243,
            "coverage: 243 added complete all-prime reciprocal lifts",
        )
        with scope("quoted finite outputs"):
            check_quoted_outputs(results["adaptive_bank_residues"])
        arguments.outdir.mkdir(parents=True, exist_ok=True)
        for name, data in results.items():
            (arguments.outdir / f"{name}.json").write_text(
                json.dumps(data, indent=2) + "\n"
            )
        (arguments.outdir / "scope.json").write_text(
            json.dumps(
                dict(
                    mode="full",
                    reciprocal_fixtures=6,
                    graph_fixtures=3,
                    exact_minima=24,
                    circuit_fixtures=5,
                    circuits=circuit_count,
                    d2_progression_minima=sum(
                        row["branch_count"] for row in global_rows
                    ),
                    constant_endpoint_controls=6,
                    short_reset_pairs=len(short_rows),
                    short_reset_parameters=17,
                    quadratic_content_cases=3031,
                    quadratic_comparator_lifts=35,
                    d23_branch_lifts=105,
                    d23_joint_minima=22,
                    joint_content_cases=15360,
                    signed_quinary_local_cases=18,
                    joint_cone_lifts=27,
                    unit_coin_lifts=6,
                    small_cone_minima=2380,
                    ternary_weight_lifts=28,
                    positive_power_lifts=24,
                    source_content_weight_lifts=15,
                    moving_windows=36,
                    paid_adjacent_images=3,
                    added_full_lifts=added_full_lifts,
                ),
                indent=2,
            )
            + "\n"
        )
        print(
            "Full scope: 24 coefficient minima; 164 circuits; "
            "270 D2 progression minima; 243 added full-cost lifts."
        )
    except ObligationFailure as error:
        print(f"FAILED obligation: {error}", file=sys.stderr)
    except Exception as error:
        checker.check("execution completed", False, f"{type(error).__name__}: {error}")
        print(f"Execution failed: {type(error).__name__}: {error}", file=sys.stderr)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
