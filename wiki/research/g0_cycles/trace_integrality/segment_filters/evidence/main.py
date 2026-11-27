"""Replay centered substitutions, virtual filters and complete positive cones.

Exact integer/rational arithmetic, fixed words and explicitly bounded families.
Checks full forcing/cofactor rows, all-prime-power certificates, literal odd
integer cycles and original primitive rank. The complete positive-cone test
has no coefficient or support cutoff on its three regular sources. Python,
SymPy and the repository tools are required. Allow five minutes and four GiB.
Run from the repository root with uv run --no-sync python -O <this path>.
No external files, previous output, Lean or independent review is required.
The written infinite-family proofs and the ordinary supplier gap remain
separate from this finite author replay.
"""
import importlib
import json
from pathlib import Path
import sys
import time

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from checks import CHECKER, require

MODULES = (
    "segment_checks", "offsets", "backgrounds", "background_support",
    "scalar_absorption", "tail_pair", "local_filters", "source_filters",
    "three_tail_local", "two_tail_maps", "virtual_binomial",
    "positive_supports", "positive_cone",
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    start = time.monotonic()
    data = {}
    for name in MODULES:
        print("CHECK", name, flush=True)
        importlib.import_module(name).main()
        # This module has just regenerated its mathematical output.
        data[name] = json.loads((HERE / "output" / (name + ".json")).read_text())

    segments = data["segment_checks"]
    require(sum(len(r["cases"]) for r in segments["uniform"].values()) == 12,
            "twelve specified uniform-core fixtures")
    require(len(segments["mixed"]["cases"]) == 30 and
            all(r["support"] for r in segments["mixed"]["cases"]),
            "thirty specified mixed-core full-support fixtures")
    require(all(not r["truncated_ratios"] for r in data["offsets"]),
            "every offset interval was exhausted")
    require(len(data["background_support"]) == 12 and
            all(r["unit_for_every_ordinary_density"] for r in data["background_support"]),
            "twelve background denominators are units throughout the ordinary strip")
    absorption = data["scalar_absorption"]
    require([(r["unique_starts"], r["proper_tests"]) for r in absorption]
            == [(94, 6), (10655, 125970)], "complete scalar start and proper-period domains")
    require(not absorption[1]["same_box_descents"] and not absorption[1]["proper_descents"],
            "no descent in the E=25 five-center scalar family")
    require(len(data["tail_pair"]["fixtures"]) == 22, "twenty-two two-tail fixtures")
    require(len(data["local_filters"]) == 12 and
            all(not r["absorbing"] for r in data["local_filters"][1:]),
            "stated arbitrary-tail local-filter families have no absorbing member")
    require(len(data["three_tail_local"]) == 16 and
            all(not r["filters"] for r in data["three_tail_local"][1:]),
            "stated three-tail local-filter families have no absorbing member")
    require([r["pairs"] for r in data["two_tail_maps"]] == [350, 1260, 4620, 17160] * 2,
            "complete two-type block-pair domains at both source bounds")
    require([r["smooth"] for r in data["two_tail_maps"]] == [1, 0, 0, 0, 2, 1, 0, 0],
            "smooth affine boundary laws at the stated bounds")
    require(len(data["virtual_binomial"]) == 12, "twelve fixed virtual-binomial sources")

    cones = data["positive_cone"]
    require([(r["partial_unions"], r["complete_unions"], r["counts"]["positive"])
             for r in cones] == [(41, 26, 11), (121, 67, 6), (30, 10, 6)],
            "complete anchored union and positive-filter counts")
    require([sum(f["positive"] and f["admitted"] for f in r["filters"]) for r in cones]
            == [5, 2, 2], "actual admission of all positive filters")
    require([sum(f["positive"] and f["admitted"] and f["strict_rank"]
                 for f in r["filters"]) for r in cones] == [3, 0, 0],
            "positive-cone strict descents and the two counterexamples")
    require([r["counts"]["signed_integral_strict"] for r in cones] == [0, 2, 0],
            "all signed union-derived words receive actual admission and rank checks")
    require([r["counts"]["signed_safe_strict"] for r in cones] == [0, 2, 0],
            "full-D signed repairs agree with actual rank checks on these fixtures")
    signed_word = [1,1,2,2,1,1,2,2,1,1,2,2,2,1,2,1,2,
                   1,2,2,2,1,1,2,2,2,1,2,1,2,1,2,2,2]
    require(any(f["word"] == signed_word and not f["positive"] and
                f["admitted"] and f["strict_rank"] and f["full_D_safe"]
                for f in cones[1]["filters"]), "displayed signed target word")
    for f in cones[1]["filters"]:
        if not f["positive"] and f["strict_rank"]:
            require(f["support"] == 34 and f["negative"] == 14 and
                    f["target_rank"] == [34, "78765239576691403"] and f["gcd_with_D"] == 1,
                    "complete signed repair witness at the full source determinant")
    print("Elapsed seconds:", round(time.monotonic() - start, 1), flush=True)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
