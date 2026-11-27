"""Replay complete primitive-price covers and finite staircase controls.

Exact integer/Fraction arithmetic verifies finite coverage and witnesses.
Floating scores rank diagnostic examples only. No infinite supplier is checked.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import runpy
import sys
import traceback

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
BASE = HERE.parent.parent
OUT = HERE / "output"
sys.path.insert(0, str(BASE / "packet_trees/evidence/util"))
sys.path.insert(0, str(BASE / "complete_centers/evidence/util"))
sys.path.insert(0, str(HERE / "util"))
import common as co


def read(name):
    return json.loads((OUT / (name + ".json")).read_text())


def check_results():
    content = read("content_price")
    expected = [
        ("content_27", 2, "89208/1415", "92/189", "58/59", 1415, -1, 21124),
        ("content_27", 3, "4440/23", "2/3", "4/5", 23, -37, 3016),
        ("content_27", 4, "63774720/12287", "1388/1557", "1023/1024", 12287, 5, 48576),
        ("chronology_379", 3, "2557440/863", "8/9", "-17/80", 863, -37, 37312),
        ("prefix_first_4099", 2, "75924/205", "0", "-1/2", 205, -37, 12360),
    ]
    co.require(len(content["rows"]) == len(expected), "five complete two-center domains")
    for row, want in zip(content["rows"], expected):
        b = row["best"]
        co.require((row["word"], row["j"], b["W"], b["q0"], b["qj"],
                    b["k"], b["Q"], row["stats"]["k_checked"]) == want,
                   "exact two-center minima and complete candidate counts")
    co.require(content["box_checks"] == 6083, "independent direct rational pair box")
    checks = read("checks")
    co.require(checks["chain_checks"] == {"checked": 2475, "degenerate": 0},
               "exact three-center algebra box")
    co.require(len(checks["unpriced_start"]) == 32, "free-start controls")
    co.require(len(checks["repaired_old_chain_witnesses"]) == 8, "eight retained joint witnesses")
    deg = checks["crossing_degeneracies"]
    co.require(len(deg) == 3 and deg[0]["primitive"] == [9, 32, -9, -32],
               "actual crossing degeneracy witnesses")
    co.require(deg[0]["Wstar"] == "12877440", "crossing witness fully paid price")
    prices = [7, None, None, 2, 39, None, 1, 18, None, 1, 8, None, 1, 2, None]
    co.require([None if r["best"] is None else r["best"]["P"] for r in checks["paid_covers"]] == prices,
               "complete raw paid link thresholds")
    splices = checks["coupled_new_minima"]
    co.require(len(splices) == 6 and all(not r["zeros"] for r in splices),
               "six exact consecutive-minimum splices")
    co.require([r["Wstar"] for r in splices] ==
               ["10757893797000", "1204010392200", "84212352/1415",
                "190214430720", "79763997965054238720", "710400/23"],
               "all shared-content splice prices")
    joint = read("joint_cover")
    targets = [
        ("content_27", [0, 1, 2], "16", ["0", "0", "-1/2"], 44414, 18941),
        ("content_27", [0, 1, 3], "128", ["0", "0", "-3/16"], 501020, 296985),
        ("content_27", [0, 2, 3], "144", ["-4/9", "-2", "-1"], 679893, 1724485),
        ("regular_ramp", [0, 1, 2], None, None, 61025, 0),
        ("shallow_burst", [0, 1, 2], None, None, 61025, 0),
    ]
    co.require(len(joint) == len(targets), "all joint-center complete domains")
    for row, want in zip(joint, targets):
        best = row["best"]
        value = None if best is None else best["Wstar"]
        centers = None if best is None else best["centers"]
        co.require((row["word"], row["cuts"], value, centers,
                    row["counts"]["endpoint_pairs"], row["counts"]["source_trials"]) == want,
                   "joint-center global minimum or threshold exclusion")
        if best:
            co.require(not best["zeros"] and all(best["Q"]) and best["common_outside"] == 1,
                       "minimizers have two live nondegenerate residuals")
            co.require(F(value) < row["threshold"], "witness lies below complete threshold")
    stairs = read("staircases")
    co.require([(r["j"], r["Kmax"], r["Dmax"], r["total"], r["nondegenerate"])
                for r in stairs["censuses"]] ==
               [(1, 10, 10, 40920, 12557), (2, 3, 3, 7056, 2728),
                (3, 3, 3, 592704, 231960), (4, 2, 2, 331776, 135784)],
               "four exhaustive signed staircase boxes")
    co.require(256 == 243 + 13 and
               2**800 > 13**100 * 2**8 * 3**5 * 15**100,
               "coefficient-one periodic entropy obstruction")
    co.require(3**60 < 2**99 < 5**60 and 28 == 27+1 and 8 == 9-1 and 32 == 25+7,
               "ternary-positive, negative and multiplier-five controls")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    verdict = Checker()
    try:
        OUT.mkdir(exist_ok=True)
        co.require(len(co.records()) == 10, "ten original integer histories replayed")
        for name in ("content_price", "chain_checks", "joint_cover", "staircases"):
            print("Checking", name, flush=True)
            runpy.run_path(str(HERE / "util" / (name + ".py")), run_name="__main__")
        check_results()
        verdict.check("complete primitive-price finite evidence", co.checker.passed)
        print("Underlying exact checks:", co.checks_performed)
    except Exception:
        traceback.print_exc()
        verdict.check("portable evidence execution", False)
    return verdict.finish()


if __name__ == "__main__":
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())
