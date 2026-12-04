"""Replay centered substitutions, virtual filters, signed repairs and balance limits.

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
    "balance_limits", "signed_profiles", "profile_controls",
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

    balanced = data["balance_limits"]["signed_escape"]
    require((balanced["candidate_count"], balanced["admitted"], balanced["strict"],
             balanced["full_safe"]) == (201, 10, 10, 0),
            "complete balanced-neighborhood scalar successes miss the full filter")
    require(all((r["coefficient_denominator_gcd"], r["fifth_gcd"]) == (5, 5)
                for r in balanced["failed_certificates"]), "both missing fifth conditions")
    signed = data["signed_profiles"]
    require((signed["count"], signed["full_safe"], signed["strict"]) == (1024, 10, 7),
            "complete legal boundary-swap domain and strict full-D successes")
    require(signed["bad_inverse_denominator"] == 25 and signed["beta"] == 8 and
            signed["modulo_five_source_gcd"] == "Y + 2", "full local quotient constants")
    require(signed["source_maximum"] == "474609512712287" and
            signed["minimal_pair"]["target_maximum"] == "464943055472735",
            "displayed original-rank comparison")
    pair = next(r for r in signed["hits"] if r["heights"][6] == -1 and
                r["heights"][21] == 1 and sum(t != 0 for t in r["heights"]) == 2)
    require(pair["coefficient_denominator"] == "69242844270821376" and
            pair["at_minus_two_over_five"] == "39945/1048576" and
            (pair["support"], pair["negative"], pair["period"]) == (30, 13, 30) and
            not pair["contained_shifts"], "displayed signed witness and union escape")
    require(all(r["outside_all_zero_unions"] and r["period"] == 30 and
                all(int(x) > 0 and int(x) % 2 for x in r["states"])
                for r in signed["hits"]), "all seven strict positive odd witnesses")
    require(min(int(r["maximum"]) for r in signed["hits"]) == 353412285984959,
            "best maximum in the specified signed family")
    controls = data["profile_controls"]["controls"]
    require([(r["valid"], r["admitted"], len(r["strict_hits"])) for r in controls]
            == [(2, 2, 0), (22, 1, 0), (2, 2, 0), (22, 1, 0), (6, 3, 2), (12, 5, 0)],
            "complete fixed-radius minus, negative and five-map control domains")
    small = data["profile_controls"]["small_balance"]
    require(small["bumped_prefixes"] == [29, 82, 123, 147, 188, 229, 253, 294] and
            small["closest_mechanical_hamming"] == 14 and not small["ordinary_integrality"],
            "exact rational balance counterexample and its nonordinary scope")
    print("Elapsed seconds:", round(time.monotonic() - start, 1), flush=True)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
