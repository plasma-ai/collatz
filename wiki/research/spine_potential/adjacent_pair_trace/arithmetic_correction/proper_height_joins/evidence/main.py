"""Exact finite evidence for L1556--L1560 and proper-height source selection.

The default full run regenerates all six diagnostic groups in dependency order:
signed-bank cells, their early gains, the complete 1000-source stem census,
proper-height sublevels and map controls, 131071 formal suffix words and five
complete sublevel censuses, then variable-length templates and all 1024 stated
Mersenne traces. It validates the retained literal words and displayed tables.
Only standard-library exact integers and fractions, plus tools.Checker, are used.
No private path, network, cached success or untested orbit is an input. Outputs
are disposable. Written proofs supply the infinite quantifiers and the explicit
L6000 dependency of L1558; this program does not verify that dependency.
Runtime: seconds to minutes, with memory below 2 GiB. No reduced mode.
"""

import contextlib
import json
import runpy
import sys
from pathlib import Path

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def replay(n, word):
    for bit in word:
        require(n > 0 and str(n % 2) == bit, "positive literal parity")
        n = (3 * n + 1) // 2 if bit == "1" else n // 2
    return n


def read_result(name):
    return json.loads((BASE / "output" / (name + ".json")).read_text())


def check_fixtures():
    held = json.loads((BASE / "assets" / "fixtures.json").read_text())
    t = read_result("press_templates")
    d = read_result("press_dynamic")
    f = read_result("full_stem")
    b = read_result("banks")
    p = read_result("proper_height")
    for key, value in held["full_stem_totals"].items():
        require(f[key] == value, "complete stem census: " + key)
    for key, value in held["bank_code"].items():
        require(b[key] == value, "finite bank code: " + key)
    require(t["suffix_checks"] == 131071, "complete suffix-word domain")
    require(t["complete_trace_visits"] == held["complete_pool_visits"],
            "complete positive sublevel visits")
    require(d["anchor_classes"] == held["anchor_classes"], "all seven anchor classes")
    require([r["k"] for r in d["first_reset"]] == held["first_reset_k"],
            "complete first-reset domain")
    require(p["first_endpoint_clock_tests"] == held["clock_controls"],
            "complete all-length endpoint controls")
    require(len(d["new_minima"]) == held["minimum_records"]["count"] and
            d["new_minima"][-1] == held["minimum_records"]["last"],
            "finite invariant record minima")
    for row in d["invariant_rows"]:
        length = row["first_template"]["post_burst_length"] if row["first_template"] else None
        require(length == held["first_template_lengths"][str(row["D"])] ,
                "first homogeneous suffix length")
    for pin in held["complete_pool_rows"]:
        row = next(row for row in t["mersenne_rows"] if row["D"] == pin["D"])
        require(all(row[key] == value for key, value in pin.items()),
                "complete sublevel witness")
    for pin in held["full_stem_witnesses"]:
        require(pin in f["initially_tight_misses"], "complete minimum-stem witness")
        witness = pin["min_extra_witness"]
        require(replay(witness["m"], witness["word"]) == pin["y"],
                "retained mixed stem")
    pin = held["mixed_word_31"]
    require(pin["word"] == t["mixed_word_31"]["w"], "retained source-31 word")
    require(len(pin["word"]) == pin["length"] and pin["word"].count("1") == pin["odds"],
            "source-31 word counts")
    require(replay(pin["source"], pin["word"]) == pin["endpoint"], "source-31 endpoint")
    pin = held["mixed_word_15"]
    require(all(d["mixed_cylinder_15"][key] == value for key, value in pin.items()),
            "retained source-32767 pair")
    require(replay(pin["n0"], pin["w"]) == replay(pin["m0"], pin["v"]) == 29,
            "mixed pair literal endpoints")
    pin = held["new_class_word"]
    require(pin == d["new_class_cylinder"], "retained new-class word")
    require(replay((1 << pin["D"]) - 1, pin["word"]) == 1,
            "literal length-9117 witness")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    output = BASE / "output"
    output.mkdir(exist_ok=True)
    groups = ("banks", "early_gain", "full_stem", "proper_height",
              "press_templates", "press_dynamic")
    for name in groups:
        try:
            with (output / (name + ".log")).open("w") as log, contextlib.redirect_stdout(log):
                runpy.run_path(str(BASE / "util" / (name + ".py")), run_name="__main__")
        except Exception as exc:
            check.check(name, False, str(exc))
            return check.finish()
        check.check(name, True)
    try:
        check_fixtures()
    except Exception as exc:
        check.check("retained mathematical witnesses and finite coverage", False, str(exc))
    else:
        check.check("retained mathematical witnesses and finite coverage", True)
    return check.finish()


if __name__ == "__main__":
    sys.exit(main())
