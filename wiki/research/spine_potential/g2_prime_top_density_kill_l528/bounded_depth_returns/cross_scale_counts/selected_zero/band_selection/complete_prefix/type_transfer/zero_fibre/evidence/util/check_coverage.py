"""Check declared coverage and independently replay the retained false candidates."""
import json
from pathlib import Path

from crt_geometry import HERE, generate, need
from normalized_carry import (accepted_past, frozen_interval_guard, types_for)


def read(name):
    return json.loads((HERE / (name + "_result.json")).read_text())


def main():
    crt = read("crt_geometry")
    norm = read("normalized_carry")
    repair = read("repair_tests")
    path = read("path_resolution")
    family = read("finite_prefix_family")
    witnesses = json.loads((Path(__file__).resolve().parent.parent /
                           "assets/witnesses.json").read_text())
    expected = [(12, 2, 0, 0), (18, 1, 2, 0), (27, 19, 6, 5),
                (40, 188, 71, 21), (60, 9601, 1550, 1085)]
    need([(r["b"], r["F"], r["P"]) for r in crt["bands"]] ==
         [(b, f, p) for b, f, p, _ in expected], "all declared CRT bands")
    need([(r["band"], r["F"], r["P"], r["lattice_F"])
          for r in norm["bands"]] == expected, "all declared decoder bands")
    need(all(r["zero_count"] == 0 for r in norm["bands"]), "finite zero counts")
    need([r["relaxed_typed_pairs"] for r in norm["bands"]] == [0, 0, 9, 52, 6585],
         "range-only typed candidates")
    need([r["frozen_interval_false_pairs"] for r in norm["bands"]] == [0, 0, 1, 9, 698],
         "full frozen-last guards still admit false candidates")
    need(norm["small"]["words"] == 1022 and norm["small"]["holes"] == 80624,
         "complete small words and absent carry values")
    need(len(norm["selected_error_comparisons"]) == 3, "three common signed paths")
    need(len(path["synthetic"]) == 40 and path["compensated"]["E_resolved"] == "0",
         "compensation and tail damping controls")
    need(repair["repetition"]["comparisons"] == 4160 and
         repair["repetition"]["block_fixture"] == witnesses["formal_word"],
         "the retained ordinary-prefix formal fixture")
    need([r["length"] for r in repair["excursion"]] == [11, 35, 128],
         "declared positive excursion lengths")
    need([r["macro_count"] for r in repair["common_count_excursion"]] == [2, 8, 33],
         "declared equal-type excursion families")
    need(sum(t["interior"] and t["margin_condition"] and t["oldest_in_core"]
             for r in repair["common_count_excursion"] for t in r["core_tests"]) == 5,
         "five nonvacuous duration-core checks")
    need(family["parameters"] == witnesses["family_parameters"], "retained power parameters")
    need([r["r"] for r in family["families"]] == [2, 3, 4, 5, 8, 12, 32, 64],
         "all declared exact lifting tests")
    for fixture in witnesses["decoder_false"]:
        b, z = fixture["band"], fixture["z"]
        future, past, _ = generate(b)
        need(z in future and z not in past, "literal full future and failed full past")
        typ = next(t for t in types_for(b) if list(t[:2]) == fixture["type"])
        answer, candidate = accepted_past(b, z, typ)
        need(answer is None and candidate is not None, "retained false carry candidate")
        need(candidate["carry"] == fixture["carry"] and
             candidate["oldest"] == fixture["oldest"] and
             candidate["decoder"]["peeled"] == fixture["peeled"],
             "exact retained failure point")
        need(frozen_interval_guard(b, candidate), "all frozen-last and real guards")
    coverage = dict(complete_bands=[b for b, _, _, _ in expected],
                    complete_words=1022, absent_carries=80624,
                    formal_comparisons=4160, symbolic_ordinary_families=8,
                    nonvacuous_duration_cores=5, retained_false_candidates=2,
                    standing="Finite evidence only; both uniform suppliers remain open.")
    (HERE / "coverage.json").write_text(json.dumps(coverage, indent=2) + "\n")


if __name__ == "__main__":
    main()
