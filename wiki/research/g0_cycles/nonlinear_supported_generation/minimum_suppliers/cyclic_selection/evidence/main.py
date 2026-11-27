"""Check actual-source cyclic suppliers and their exact limitations.

From the repository root:
    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence/main.py

Uses Python integers and Fraction, the repository Checker, and local inputs.
Checks the four grammar identities, the variable-count native witness,
run extensions, fixed-chart failures, all charts on five declared inputs,
ten complete finite phase-graph boxes, and the declared finite bridge panels.
The unbounded grammar and minimum selector use the written proof of L12422.
No ordinary source, universal selector, support payment or new tier is inferred.
--quick checks exact witnesses and five chart families but omits graph and
bridge enumeration. Disposable logs and products go only to ignored output/.
The full check is intended to finish in a few minutes on one CPU.
"""

import contextlib
from fractions import Fraction as F
import importlib
import io
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "util"))

from affine_checks import (
    affine,
    carry,
    compose,
    comps,
    cover,
    cycle,
    fixed,
    relative_states,
    six,
)
from literal_edges import edge
from minimum_chart import follow
from storage import output_path


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def residual_slopes():
    source = (2,) * 5 + (1,) * 4
    D = 2 ** sum(source) - 3 ** len(source)
    candidates = set()
    for target in comps(sum(source), len(source)):
        lam = F(carry(target) - D, carry(source) - D)
        if lam > 0 and six(lam):
            candidates.add(lam)
    require(len(candidates) == 25, "complete positive free anchor slopes")
    kept = {lam for lam in candidates if all(cover(lam, 5, t) for t in (4, 5, 6))}
    require(
        kept
        == {
            F(s)
            for s in (
                "243/1024",
                "81/256",
                "363/1024",
                "27/64",
                "121/256",
                "529/1024",
                "9/16",
                "3/4",
                "1",
            )
        },
        "residual intersection",
    )
    for lam in kept:
        dips = [
            any(
                s <= 1 and 33 * s + b < 33
                for s, b in relative_states(lam, 5, cover(lam, 5, t))
            )
            for t in (5, 6)
        ]
        require(not all(dips), "no simultaneous ray dip on both residual runs")
    H37 = F(37, 64), F(27, 64)
    for source, target in [
        ((2, 2, 2, 1), (1, 1, 4, 1)),
        ((2, 2, 2, 1, 1), (1, 2, 1, 3, 1)),
    ]:
        require(
            compose(affine(target), H37) == compose(H37, affine(source)),
            "slope-37 literal identity",
        )
    require(
        compose(affine((2,)), H37) == compose(H37, affine((2,))), "slope-37 commutation"
    )
    return {"anchor_slopes": len(candidates), "residual_slopes": sorted(map(str, kept))}


def native_failures():
    records = json.loads((ROOT / "assets/chart_failures.json").read_text())
    for row in records:
        word = tuple(row["source"])
        minimum = min(cycle(word))
        d = row["offset"]
        require(
            minimum == F(row["minimum"]) and minimum.denominator == d,
            "native source and offset",
        )
        start = F(8 * minimum.numerator - 17 * d, 9)
        require(
            start.denominator == 1 and int(start) == row["target_start"],
            "fixed chart at actual source minimum",
        )
        hit = follow(int(start), d, limit=len(row["orbit"]) + 1)
        require(hit is not None, "stored orbit must return")
        preperiod, target, orbit = hit
        require(
            preperiod == row["preperiod"]
            and list(target) == row["target_cycle"]
            and orbit == row["orbit"],
            "exact native return witness",
        )
        if row["kind"] == "clock":
            require(sum(target) * len(word) != sum(word) * len(target), "clock failure")
        elif row["kind"] == "minimum":
            require(F(min(orbit[preperiod:]), d) >= minimum, "minimum failure")
        else:
            raise RuntimeError("unknown failure kind")
        require(row["above33"] == (minimum > 33), "minimum domain")
    hit = follow(11, 5)
    require(
        hit is not None and hit[0] == 1 and hit[1] == (1, 1, 3),
        "initial native-five dip is transient",
    )
    return {"checked_counterexamples": len(records)}


def chart_families():
    actual = importlib.import_module("chart_family").main()
    expected = json.loads((ROOT / "assets/chart_families.json").read_text())
    require(len(actual) == len(expected) == 5, "five declared chart inputs")
    for a, e in zip(actual, expected):
        normalized = json.loads(json.dumps(a))
        for key in (
            "name",
            "source",
            "minimum",
            "offset",
            "preceding_two_run",
            "charts",
        ):
            require(normalized[key] == e[key], "chart family: " + e["name"] + "/" + key)
        require(
            len(a["successes"]) == e["accepted_count"], "complete accepted chart count"
        )
        if e["accepted_example"] is not None:
            require(
                e["accepted_example"] in normalized["successes"], "closed chart witness"
            )
        if e["name"] == "failed_clock":
            require(
                len(a["charts"]) == 4
                and not a["successes"]
                and all(row["status"] == "failed" for row in a["charts"]),
                "all four run charts fail without unresolved trajectories",
            )
    return {row["name"]: row["accepted_count"] for row in expected}


def witness_checks():
    panels = json.loads((ROOT / "assets/panels.json").read_text())
    for panel in panels:
        blocks = [tuple(word) for word in panel["blocks"]]
        source = sum(blocks, ())
        require(
            fixed(source) == F(panel["source_min"]) == min(cycle(source)) > 0,
            "source is rotated to its actual positive minimum",
        )
        if "witness" not in panel:
            continue
        witness = panel["witness"]
        U, V = tuple(witness["source"]), tuple(witness["target"])
        H = tuple(map(F, witness["H"]))
        require(U == source * witness["source_periods"], "whole source repetitions")
        require(len(U) == len(V) and sum(U) == sum(V), "both closed clocks")
        require(
            compose(affine(V), H) == compose(H, affine(U)), "closed affine identity"
        )
        require(
            0 < fixed(V) == H[0] * fixed(U) + H[1] < fixed(U), "recurrent boundary dip"
        )
        require(
            str(fixed(V)) == witness["target_start"]
            and str(min(cycle(V))) == witness["target_min"],
            "exact target phases",
        )
        path = witness["state_path"]
        require(path[0] == path[-1], "same source phase and affine state return")
        literal = ()
        for left, right in zip(path, path[1:]):
            phase, slope, intercept = left
            next_phase, next_slope, next_intercept = right
            require(next_phase == (phase + 1) % len(blocks), "actual next source block")
            word = edge(
                blocks[phase],
                (F(slope), F(intercept)),
                (F(next_slope), F(next_intercept)),
            )
            require(word is not None, "literal edge in stored path")
            literal += word
        require(literal == V, "entire literal path")
        if panel["name"] == "binary" and panel["base"] == 1:
            require(
                len(set(cycle(source))) == 17 and len(set(cycle(V))) == 34,
                "primitive period doubling",
            )
    Q = (1, 1, 1, 1, 4)
    V = (1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5)
    H = F(1, 16), F(145, 16)
    require(
        compose(affine(V), H) == compose(H, affine(Q * 3)),
        "retained native-thirteen period tripling",
    )
    require(
        min(cycle(Q)) == F(211, 13) and min(cycle(V)) == F(131, 13),
        "native-thirteen minima",
    )
    return {"source_boxes_with_checked_inputs": len(panels)}


def graph_panels():
    engine = importlib.import_module("cyclic_source")
    panels = json.loads((ROOT / "assets/panels.json").read_text())
    products = []
    for expected in panels:
        actual = engine.panel(
            expected["name"],
            [tuple(w) for w in expected["blocks"]],
            expected["base"],
            **expected["box"],
        )
        for key in (
            "source_min",
            "offset",
            "states",
            "edges",
            "cyclic",
            "minimum_phase_dips",
            "recurrent_dips",
        ):
            require(
                actual[key] == expected[key],
                "complete phase panel: "
                + expected["name"]
                + "/"
                + str(expected["base"])
                + "/"
                + key,
            )
        products.append(actual)
    output_path("graphs.json").write_text(json.dumps(products, indent=2) + "\n")
    return {"complete_boxes": len(products)}


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    cases = [
        ("run_extensions", importlib.import_module("affine_checks").main),
        ("residual_slopes", residual_slopes),
        ("grammar", importlib.import_module("grammar_certificate").main),
        ("native_failures", native_failures),
        ("chart_families", chart_families),
        ("closed_witnesses", witness_checks),
    ]
    if args.quick:
        print(
            "Reduced coverage: exact witnesses and chart families; no graph or bridge enumeration."
        )
    else:
        cases += [
            ("repeated_clock_panels", importlib.import_module("power_cover").main),
            ("bridge_panels", importlib.import_module("bridge_cover").main),
            ("actual_source_graphs", graph_panels),
        ]
    products = {}
    for name, run in cases:
        print("checking", name, flush=True)
        log = io.StringIO()
        try:
            with contextlib.redirect_stdout(log):
                products[name] = run()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
        finally:
            output_path(name + ".txt").write_text(log.getvalue())
    output_path("checked.json").write_text(json.dumps(products, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
