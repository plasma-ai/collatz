"""Exact evidence for full evaluated spans and primitive-coordinate dual controls.

Checks the two native Gaussian/terminal formulas at n=4,6,8,10,16,20;
135 distinct ternary dual profiles at n=4,6,8; three raw-endpoint dual
counterexamples; six complete interior-bit lattices with integral original
lifts; and the stated finite minor-price failures. Arithmetic is exact over
integers and rationals using python-flint. Retained inputs and witnesses are
in assets/. Run from the repository root with
uv run --no-sync python <this path>. Runtime is normally under 30 seconds,
one thread, under 4 GiB. --quick has the same complete coverage. Neither
uniform dual bound, source-pin escape, nor any ordinary-source coverage is
proved by these finite checks. Outputs go only to ignored evidence/output/.
"""

from __future__ import annotations
import contextlib
import io
import json
import runpy
import sys
from fractions import Fraction
from pathlib import Path
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from full_span_common import ASSETS, OUTPUT, require, bits_for, fmpq_mat


def exact_part(value):
    if isinstance(value, dict):
        return {k: exact_part(v) for k, v in value.items() if not isinstance(v, float)}
    if isinstance(value, list):
        return [exact_part(v) for v in value]
    return None if isinstance(value, float) else value


def replay(stem):
    runpy.run_path(str(HERE / "util" / (stem + ".py")), run_name="__main__")
    fresh = json.loads((OUTPUT / (stem + ".json")).read_text())
    held = json.loads((ASSETS / (stem + ".json")).read_text())
    require(
        exact_part(fresh) == exact_part(held),
        "All retained exact witness data: " + stem,
    )


def conclusions():
    cases = json.loads((ASSETS / "cases.json").read_text())
    rows = json.loads((OUTPUT / "dual_coordinate_repair.json").read_text())
    require(len(rows) == len(cases) == 138, "All labeled inputs retained")
    keys = set()
    for c, d in zip(cases, rows):
        require((c["n"], c["word"]) == (d["n"], d["word"]), "Case identity")
        require(c["prefix"] == bits_for(c["n"], c["word"]), "Complete retained prefix")
        keys.add((c["n"], tuple(c["prefix"])))
        n = c["n"]
        top = n * n // 2
        lower = Fraction(*d["dual_lower_squared"])
        coord = Fraction(*d["coordinate_min_squared"])
        require(lower * 4**n >= coord, "C1 from exact Gram-Schmidt lower bound")
        require(
            coord * 9 ** (2 * top) * 4**n >= 1,
            "C2 from exact primitive-coordinate norms",
        )
        require(
            d["C1_certified"] and d["C2_certified"],
            "Recorded certificates match inequalities",
        )
        if d["word"] == "edgeR":
            require(
                d["head_character_matches_candidate"],
                "Saturated head repair matches displayed candidate",
            )
    require(len(keys) == 135, "Exactly 135 distinct complete profiles")
    structural = json.loads((OUTPUT / "structural_checks.json").read_text())
    for d in structural["dual"]:
        require(
            Fraction(*d["candidate_norm_squared"]) < Fraction(*d["edge_min_squared"]),
            "Raw endpoints miss a shorter integral dual character",
        )
    for d in structural["minor"]:
        if d["word"] != "struct":
            continue
        n = d["n"]
        E = 68 * n * n + 46 * n
        W = 120 * n * n + 75 * n + 7 + 3 * n * (n - 1) // 2
        budget = Fraction(2**W * 9 ** (n * n), 5 * 3**E * 8 ** (n * n))
        require(
            Fraction(*d["squared_ratio_lower"]) > budget * budget,
            "Unweighted minor lower bound exceeds bare price",
        )
    interior = json.loads((OUTPUT / "interior_repair.json").read_text())
    require(len(interior) == 6, "Both native bases and all three interior orders")
    positive = {4: 224, 6: 501, 8: 891}
    negative = {4: 690, 6: 1453, 8: 2493}
    for d in interior:
        n = d["n"]
        b = d["base"]
        h = b * b
        E = 68 * n * n + 46 * n
        W = 120 * n * n + 75 * n + 7 + 3 * n * (n - 1) // 2
        for height in d["pair_H"]:
            price = 5 * height * b**E * 8 ** (n * n)
            if b == 3:
                require(
                    2 ** (W - positive[n]) * h ** (n * n) > price,
                    "Paid ternary original lift at the stated threshold",
                )
            else:
                require(
                    2 ** (W + negative[n]) * h ** (n * n) < price,
                    "Fully charged native-five negative control",
                )
    a = fmpq_mat([[1, 64, 81]])
    projection = (
        fmpq_mat([[int(i == j) for j in range(3)] for i in range(3)])
        - a.transpose() * (a * a.transpose()).inv() * a
    )
    v = fmpq_mat([[0, 4, 5]])
    short = (v * projection * v.transpose())[0, 0]
    coordinate = min(projection[i, i] for i in range(3))
    short = Fraction(int(short.numerator), int(short.denominator))
    coordinate = Fraction(int(coordinate.numerator), int(coordinate.denominator))
    require(
        short == Fraction(57, 10658) and coordinate == Fraction(4097, 10658),
        "Explicit S-unit comparison counterexample",
    )
    require(4 * short < coordinate, "Generic rank-two factor-two comparison is false")


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    legs = [
        (stem, lambda stem=stem: replay(stem))
        for stem in (
            "attack_checks",
            "structural_checks",
            "interior_repair",
            "dual_coordinate_repair",
        )
    ]
    legs.append(("exact finite conclusions and generic control", conclusions))
    for label, check in legs:
        stream = io.StringIO()
        try:
            with contextlib.redirect_stdout(stream):
                check()
        except Exception as exc:
            checker.check(label, False)
            print(type(exc).__name__ + ": " + str(exc))
            print(stream.getvalue()[-3000:])
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
