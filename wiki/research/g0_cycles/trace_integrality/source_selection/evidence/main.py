"""Exact full source-selection evidence; see the owning evidence contract."""
import importlib
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from binomial import CHECKER, require


def main():
    evidence_parser(__doc__).parse_args()
    modules = ("binomial", "cofactor_ideals", "normalizer", "products",
               "rank_intervals", "unit_adjustments", "unit_height",
               "height_neighbors", "composed")
    for name in modules:
        print("CHECK", name, flush=True)
        importlib.import_module(name).run()
    out = HERE / "output"
    product = json.loads((out / "products.json").read_text())
    require(len(product) == 40, "complete product input domain")
    require(sum(r["trials"] for r in product) == 281955, "complete product class")
    require(sum(len(r["descents"]) for r in product) == 3, "product descent count")
    rank = json.loads((out / "rank_intervals.json").read_text())
    require(sum(r["power_choices"] for r in rank) == 27745, "source interval choices")
    require(sum(r["word_choices"] for r in rank) == 8, "literal interval images")
    units = json.loads((out / "unit_adjustments.json").read_text())
    require(len(units) == 14, "unit normalization domain")
    require(sum(len(r["descents"]) for r in units) == 7, "unit descents and five control")
    neighbors = json.loads((out / "height_neighbors.json").read_text())
    require(neighbors["cone"]["certificates"] == 42160, "complete positivity certificates")
    require(sum(r["trials"] for r in neighbors["sources"]) == 99, "adjacent unit suppliers")
    combined = json.loads((out / "composed.json").read_text())
    require(len(combined) == 7 and sum(len(r["second"]["descents"]) for r in combined) == 1,
            "complete composed first test")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
