"""Exact finite evidence for source-paid conic filters.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/main.py

Default and --quick have identical coverage. Inputs are literal witnesses,
deterministic words, and twelve retained positive originals. No success cache
is read or written. Floating linear programs only propose supports or duals;
integer or rational arithmetic checks every mathematical assertion. A rational
simplex fallback handles a small coefficient in one native-five proposal.
Partial short-vector searches prove existence only. Finite computations supply
no asymptotic price and confer no independent verification tier.
"""

import os
from pathlib import Path
import sys

for variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "evidence" / "util"))
sys.path.insert(0, str(HERE / "util"))

import slab_checks
import carry_checks
import quotient_checks
import window_checks
import difference_checks
import monotone_words
import native_cones

need = slab_checks.need


def slabs_and_residuals():
    lifts = slab_checks.trial_lifts()
    need(len(lifts) == 72 and all(row["S_nonzero"] for row in lifts),
         "All actual-target lifts and their nonzero evaluations must be retained")
    need(not any(row["raw_slab_pass"] for row in lifts),
         "No actual source may contradict its finite price")
    carries = carry_checks.deep_carry(lifts)
    need(len(carries) == 72 and sum(row["rescues_next_row"] for row in carries) == 19
         and max(row["carry_delay"] for row in carries) == 16
         and all(row["covered"] and not row["contradiction"] for row in carries),
         "Complete deeper-carry endpoints and valuations must be retained")
    rows = slab_checks.rational_window()
    need([row["J"] for row in rows] == [76, 114, 152]
         and all(row["Dc"] == 1256 and row["residue_gcd"] == 8 for row in rows),
         "The arbitrary-width next-row lock changed")
    cascade = slab_checks.zero_origin_cascade()
    need(len(cascade["products"]) == 9
         and all(row["lost_original_rows"] for row in cascade["products"]),
         "The shifted-cascade boundary loss must remain explicit")
    need(len(slab_checks.generalized_zero_source_controls()) == 4,
         "Missing signed-alphabet controls")
    bodies = carry_checks.more_actual_body()
    need(len(bodies) == 12 and sum(row["actual_body_found"] > 0 for row in bodies) == 7,
         "All retained original-source body inputs and found witnesses must replay")
    need(len(carry_checks.boundary_repair()) == 6
         and len(carry_checks.rational_valuation_controls()) == 10
         and len(carry_checks.nontrivial_confined()) == 15,
         "Incomplete carry, full-boundary or confined-vector first tests")
    return True


def quotient_and_windows():
    result = quotient_checks.run()
    need(len(result["quotients"]) == 21
         and result["nontrivial_witness"]["source"] == 198535
         and result["nontrivial_witness"]["c"] == [-8, -24, -11, 12, 12, 7]
         and result["nontrivial_witness"]["rho_value"] == "-1/32768",
         "The complete quotient images or confined counterexample changed")
    result = window_checks.transitions()
    need(len(result["transitions"]) == 33
         and sum(len(row["steps"]) for row in result["scalar_transports"]) == 60,
         "Incomplete adjacent-window index or paid scalar transport checks")
    return True


def periodic_and_onto():
    for p, q, r in ((9, 8, 0), (2187, 2048, 0), (243, 128, 106), (25, 8, 12)):
        for n in range(1, 16):
            e = slab_checks.words(n)["lcg_high_bit"]
            need(window_checks.fast_original(e, p, q, r)
                 == slab_checks.original(e, p, q, r),
                 "Running-weight source construction differs from its defining residue")
    result = window_checks.periodic_certificates()
    need(len(result["products"]) == 8 and len(result["cyclic_departures"]) == 4
         and all(row["capped_original_2_excluded"] for row in result["products"]),
         "Missing fully admitted periodic alternatives or actual changed targets")
    result = window_checks.modular_rank_tests()
    need(result["checked"] == 1846 and len(result["nontrivial_rows"]) == 30,
         "The complete qualifying binary surjectivity census changed")
    return True


def difference_cone():
    rows = difference_checks.finite_windows()
    need(len(rows) == 36 and sum(row["kind"] == "positive" for row in rows) == 35,
         "Incomplete positive-difference cone alternatives")
    e = slab_checks.words(320)["sqrt_two_fractional_bits"]
    w = [128, 163, 288, 268, 272, 380, 291, 476,
         308, 399, 286, 319, 310, 292, 193, 121]
    need(all(sum(w[i] * (e[i+j+1] - e[i+j]) for i in range(16)) > 0
             for j in range(31)), "The literal finite strict dual failed")
    rows = difference_checks.known_periodic_cone()
    need([row["mass"] for row in rows] == [39, 51051]
         and [row["delta"] for row in rows] == [1, 71],
         "Periodic residues must retain their positive alternative")
    rows = monotone_words.run()
    counts = {row["h"]: row["edges"] for row in rows}
    need(counts[32] == 166 and counts[128] == 2326 and counts[1024] == 135546,
         "The exact monotone-word counterexamples changed")
    need(sum(len(row["all_width_price_controls"]) for row in rows) == 4,
         "All three native comparisons and native five must be retained")
    return True


def positive_native_cone():
    rows = native_cones.tests()
    need(len(rows) == 48 and sum(row["kind"] == "positive" for row in rows) == 47,
         "Incomplete literal conic positives or exact separating alternatives")
    positives = [row for row in rows if row["kind"] == "positive"]
    need(sum(row["cap_num"] > 2*row["cap_den"] for row in positives) == 14
         and sum(row["endpoint_cap_num"] > 2*row["endpoint_cap_den"]
                 for row in positives) == 15,
         "The selected certificates at the artificial source cap changed")
    thue = [row for row in positives if row["tape"] == "thue_morse" and row["h"] == 32]
    need([(row["C"].bit_length(), row["primitive_divisor"]) for row in thue]
         == [(115, 1), (113, 1)], "The selected real LP clearing controls changed")
    e = list(map(int, monotone_words.greedy(6)["word"]))[6:]
    w = [5343007047887, 6796996143104, 8158573494272,
         4090605502257, 3830617315328, 0]
    need(sum(w[i]*e[i] for i in range(6)) > 0
         and all(sum(w[i]*(2187*e[i+j]-2048*e[i+j+1]) for i in range(6)) <= 0
                 for j in range(8)), "The literal native cone dual failed")
    need(len(native_cones.periodic_membership()) == 8,
         "The primitive cancellation of periodic certificates was lost")
    rows = native_cones.guaranteed_width_tests()
    need(len(rows) == 12 and [row["K"] for row in rows]
         == [25, 83, 150, 128, 400, 686, 10, 31, 54, 4, 12, 20],
         "The proved-width cases or their unchanged-original repair were lost")
    controls = native_cones.sign_and_alphabet_controls()
    need(len(controls["full_alphabet"]) == 3 and controls["negative"]["Z0"] == -1,
         "Source positivity and complete alphabet payment controls were lost")
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, operation in (
        ("paid slabs, exact carry depth, residue locks and full-boundary repairs", slabs_and_residuals),
        ("integral rank-two quotient, source shear and adjacent-window prices", quotient_and_windows),
        ("positive periodic alternatives and binary integral surjectivity", periodic_and_onto),
        ("positive-difference cone and exact all-width obstruction witnesses", difference_cone),
        ("native positive cone, primitive clearing, complete endpoints and controls", positive_native_cone),
    ):
        try:
            checker.check(label, operation())
        except Exception as exc:
            checker.check(label, False, f"{type(exc).__name__}: {exc}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
