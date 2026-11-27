"""Regenerate exact cyclotomic, compensation and integer-clock checks.

Run with uv run --no-sync python -O and this path from the repository root.
The full deterministic run uses integers, Fraction and installed SymPy;
it typically takes tens of seconds on a single core. No quick subset is provided.
Exact inputs are constants in util/ and witnesses in assets/witnesses.json.
Every run writes fresh disposable products. This checks the declared finite
scopes and explicit witnesses, not the universal ordinary-source supplier.
"""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
import json
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from checks import require


def literal(word, root, multiplier, offset):
    """Separate scalar replay from a supplied root, including the last row."""
    value = Fraction(root)
    phases = []
    for exponent in word:
        require(exponent >= 1, "positive literal exponent")
        require(value.numerator % 2 and value.denominator % 2, "odd rational phase")
        phases.append(value)
        value = (multiplier * value + offset) / (1 << exponent)
    require(value == Fraction(root), "full literal seam")
    require(value.numerator % 2 and value.denominator % 2, "odd closing phase")
    return phases


def phase_period(phases):
    for size in range(1, len(phases) + 1):
        if len(phases) % size == 0 and phases == phases[:size] * (len(phases) // size):
            return size
    raise ArithmeticError("missing finite phase period")


def replay_witnesses(checker, witnesses):
    w = witnesses["unequal_arcs"]
    x = literal(w["source"], w["source_root"], w["m"], w["b"])
    y = literal(w["target"], w["target_root"], w["m"], w["b"])
    require(all(a > 0 and a.denominator == 1 for a in x + y), "native ordinary phases")
    require(phase_period(x) == phase_period(y) == 12, "primitive twelve returns")
    require(
        max(x) == w["source_max"] and max(y) == w["target_max"] < max(x),
        "strict native rank",
    )
    require(
        193 * 49393 == w["source_carry"] and 193 * 41201 == w["target_carry"],
        "whole primitive factor",
    )
    checker.check("separate scalar primitive-factor witness", True)

    w = witnesses["retained_four_phase"]
    x = literal(w["source"], w["source_phases"][0], 3, 1)
    y = literal(w["target"], w["target_phases"][0], 3, 1)
    require([str(v) for v in y] == w["target_phases"], "retained complete phases")
    require(
        sum(c * x[i] for c, i in zip(w["coefficients"], w["support"])) == y[0],
        "four-phase relation",
    )
    require(
        y[0] == Fraction(131, 13) and max(y) < max(x), "retained rank and conductor"
    )
    checker.check("separate retained four-phase literal replay", True)

    for key, source_start, offset, expected_rank in (
        ("native347_tube", 347, 5, (17, 2773)),
        ("native131_tube", 131, 13, (5, 905)),
    ):
        w = witnesses[key]
        y = literal(w["word"], w["target"][0], 3, offset)
        require(y == list(map(Fraction, w["target"])), "complete tube target phases")
        require(
            (phase_period(y), max(y)) == expected_rank, "tube original primitive rank"
        )
        e = [w["word"][i] - w["h"][(i + 1) % len(y)] + w["h"][i] for i in range(len(y))]
        x = literal(e, source_start, 3, offset)
        require(
            (phase_period(y), max(y)) < (phase_period(x), max(x)),
            "strict original rank",
        )
        require(
            w["r"] == [(1 << h) * v for h, v in zip(w["h"], y)],
            "integer compatible clock",
        )
        for i, exponent in enumerate(e):
            require(
                (1 << exponent) * w["r"][(i + 1) % len(y)] - 3 * w["r"][i]
                == offset * (1 << w["h"][i]),
                "both incident clock rows",
            )
        checker.check(key + " separate literal replay", True)

    w = witnesses["normalized_sign_gap"]
    x = literal(w["word"], w["rational_source"][0], 3, 1)
    require([str(v) for v in x] == w["rational_source"], "unit rational source rows")
    for trace in w["traces"]:
        z = trace["seed"]
        for i, exponent in enumerate(w["word"]):
            require(z == trace["states"][i] and z > 0, "sign-gap integer state")
            h = (z & -z).bit_length() - 1
            require(h == trace["heights"][i], "sign-gap exact state valuation")
            numerator = 3 * z + (1 << h)
            require(numerator % (1 << exponent) == 0, "sign-gap integer row")
            z = numerator >> exponent
        require(z == trace["output"] and z != trace["seed"], "sign-gap failed seam")
    checker.check("separate unit source and sign-gap trace replay", True)


def check_scopes(checker, output, witnesses):
    def read(name):
        return json.loads((output / (name + ".json")).read_text())

    cy = read("cyclotomic_checks")
    checker.check(
        "shared-factor exact counterexample",
        cy["shared_prime_counterexample"] == witnesses["shared_prime"],
    )
    checker.check(
        "marked joint-distribution scopes",
        [
            tuple(
                cy[k]["counts"][v]
                for v in (
                    "distinct_level_events",
                    "source_zero_events",
                    "both_zero_events",
                )
            )
            for k in (
                "arc_joint_10_20_3_181",
                "arc_joint_8_20_5_17",
                "arc_joint_12_21_3_7",
            )
        ]
        == [(5960, 29, 0), (816, 45, 0), (2280, 336, 24)],
    )
    checker.check(
        "paired swaps at all cyclic anchors",
        [
            tuple(
                cy[k][v]
                for v in (
                    "source_classes",
                    "pairs_tested",
                    "pair_zero",
                    "lower_classes",
                )
            )
            for k in (
                "paired_swaps_10_20_3_181",
                "paired_swaps_12_20_3_1753",
                "paired_swaps_14_24_3_6283",
            )
        ]
        == [(47, 774, 6, 2), (2, 23, 0, 0), (8, 233, 0, 0)],
    )
    co = read("compensation_search")
    checker.check(
        "whole primitive-part marked census",
        co["height_P_12_24_3"]["counts"]
        == dict(source_classes=578, targets=10913, P_admitted=48),
    )
    checker.check(
        "retained source inputs regenerated",
        {
            k: {field: co[k][field] for field in ("source", "m", "b")}
            for k in witnesses["kernel_sources"]
        }
        == witnesses["kernel_sources"],
    )
    blocks = read("block_repairs")
    keys = list(witnesses["kernel_sources"])
    checker.check(
        "four-block and coupled-level repair scopes",
        [
            (
                blocks["blocks_" + k]["counts"].get("distinct_candidates", 0),
                blocks["depth2_" + k]["counts"]["edge_feasible"],
                blocks["depth2_" + k]["counts"].get("lower_classes", 0),
            )
            for k in keys
        ]
        == [
            (50, 369, 1),
            (95, 548, 2),
            (73, 1120, 0),
            (140, 2844, 0),
            (433, 17724, 0),
            (392, 14832, 1),
        ],
    )
    triples = read("three_blocks")
    checker.check(
        "equal-block and full determinant finite checks",
        sum(r.get("triples", 0) for r in triples) == 11626
        and sum(r.get("tested", 0) for r in triples) == 4450,
    )
    tubes = read("integer_tubes")
    checker.check(
        "sharp native347 radii and source-only recovery",
        [
            r["min_radius"]
            for r in tubes["native347_all_scale_ray_obstruction"]["rotations"]
        ]
        == [12, 9, 14, 17, 29, 22, 17, 50, 118, 93, 127, 100, 80, 127, 70, 74, 34]
        and tubes["native347"]["lower_records"][0]["min_radius"] == 9,
    )
    control_names = (
        "ordinary1",
        "minus5",
        "minus17",
        "five13",
        "five17",
        "offset59_181",
        "offset59_217",
        "offset281",
        "native347",
        "native131",
        "native421",
        "native2731",
    )
    checker.check(
        "integer-clock control classes",
        [
            (
                tubes[k]["counts"]["seeds"],
                tubes[k]["counts"]["normalized_clocks"],
                tubes[k]["classes"],
                tubes[k]["lower_classes"],
            )
            for k in control_names
        ]
        == [
            (8, 1, 1, 0),
            (36, 2, 1, 0),
            (120, 7, 1, 0),
            (92, 3, 2, 1),
            (120, 5, 2, 0),
            (1268, 29, 6, 2),
            (1520, 33, 6, 0),
            (134, 12, 5, 2),
            (2430, 5, 2, 1),
            (918, 4, 4, 3),
            (2948, 9, 8, 7),
            (19118, 17, 14, 12),
        ],
    )
    bound = read("tube_bounds")
    checker.check(
        "complete native131 census and global sharp radius",
        bound["max_phase"] == 26156
        and len(bound["classes"]) == 8
        and [r["rotations"][0]["radius"] for r in bound["lower"]]
        == [53, 55, 62, 66, 67, 68, 74]
        and bound["normalized_unit_sign_gap"] == witnesses["normalized_sign_gap"],
    )
    ray = read("ray_rounding")
    checker.check(
        "bounded rounded-ray controls",
        sum(r["counts"].get("lower_classes", 0) for r in ray) == 1
        and next(r for r in ray if (r["start"], r["m"], r["b"]) == (13, 5, 1))[
            "examples"
        ][0]["target_values"]
        == [17, 43, 27],
    )


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--outdir", type=Path, default=HERE / "output")
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    witnesses = json.loads((HERE / "assets/witnesses.json").read_text())
    modules = (
        "cyclotomic_checks",
        "compensation_search",
        "block_repairs",
        "three_blocks",
        "ray_rounding",
        "integer_tubes",
        "tube_bounds",
    )
    with TemporaryDirectory(prefix="replay-", dir=args.outdir) as directory:
        output = Path(directory)
        import output_paths

        output_paths.OUTPUT_DIR = output
        for name in modules:
            capture, started = StringIO(), monotonic()
            print("checking " + name, flush=True)
            try:
                with redirect_stdout(capture):
                    runpy.run_path(
                        str(HERE / "util" / (name + ".py")), run_name="__main__"
                    )
                checker.check(name + " exact checks", True)
                print(f"{name}: {monotonic() - started:.2f}s", flush=True)
            except Exception as exc:
                checker.check(name + " exact checks", False, repr(exc))
                print(capture.getvalue())
                return checker.finish()
        try:
            replay_witnesses(checker, witnesses)
            check_scopes(checker, output, witnesses)
        except Exception as exc:
            checker.check("retained witnesses and scope", False, repr(exc))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
