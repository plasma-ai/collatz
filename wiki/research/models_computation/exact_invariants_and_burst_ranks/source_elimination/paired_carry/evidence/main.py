"""Replay exact paired-carry author evidence; no universal admission claim.

From the repository root:
  uv run --no-sync python -O \
    wiki/research/models_computation/exact_invariants_and_burst_ranks/\
source_elimination/paired_carry/evidence/main.py

Default coverage is complete: the retained eight-return input, the exact
h=3940,t=7429 signature trace through both clocks 2048, its 18 new decreasing
returns ending at (770,769), absence of later common-root collisions inside
that finite rectangle, the block-16 residual-policy plateau, control and
rational cycles, exact native adaptive fixtures, the depth-16 carry panel,
the paid families, and two original-price inverse banks through source and
inverse depth 16. All huge original exponents are handled modularly.

Arithmetic is integer/Fraction only. Dependencies are the standard library,
tools.Checker/evidence_parser, and the retained center_witnesses.json in the
exponent_clauses evidence owner (resolved from the corpus root). Expected
runtime is below one minute and memory below 1 GiB. Disposable products are
written only to ignored output/. No cached result is read. Finite checks
support the written symbolic arguments; they certify neither their infinite
extensions nor the Collatz conjecture. This is author evidence, not an audit.
"""

import json
from pathlib import Path

from tools import evidence_parser

from util import adaptive_blocks, carry_transducer, full_bank, paid_families
from util import residual_policy, signature_controls, signatures, valuation_families
from util.common import CHECKER, need


EXPECTED_RETURNS = [
    (587, 584, "8/243"), (607, 612, "9/32"), (609, 612, "3/8"),
    (611, 612, "1/2"), (613, 612, "2/3"), (618, 616, "4/9"),
    (628, 626, "4"), (632, 634, "9/4"), (634, 634, "3"),
    (636, 634, "4"), (638, 634, "16/3"), (644, 640, "16"),
    (662, 658, "16"), (664, 658, "64/3"), (765, 763, "4"),
    (767, 763, "16/3"), (768, 769, "3/2"), (770, 769, "2"),
]


def checked_trace():
    result = signatures.trace(2048)
    need((result["K"], result["t"], result["start"]) == (2048, 7429, 298),
         "fixed ordinary-source trace domain")
    need([(row["i"], row["j"], row["ratio"]) for row in result["hits"]]
         == EXPECTED_RETURNS, "all 18 newly decreasing signature returns")
    need(all(row["down"] for row in result["hits"]),
         "every returned macro passes the exact stored-entry price test")
    need(result["end"] == [770, 769], "last admitted finite signature cut")
    need(result["post_end_common_root_collisions"] == [],
         "no common root for 771<=source<=2048 and 769<=head<=2048")
    return result


def checked_policy():
    result = residual_policy.run(K=2048, block=16)
    need(result["hits"] == [], "residual policy has no common-root hit before plateau")
    need(len(result["repairs"]) == len(result["barriers"]) == 1,
         "residual policy has exactly one block repair and one plateau")
    repair, barrier = result["repairs"][0], result["barriers"][0]
    need(repair["clocks"] == [298, 299] and repair["old"] == [2, 2, 27]
         and tuple(repair["new"]) == (-1, 1, 8)
         and repair["source"] == "OOOOOEOEEOEE" and repair["head"] == "OOOEEEEO",
         "exact native two-sided residual repair")
    need(barrier["clocks"] == [310, 307]
         and (barrier["N"], barrier["U"], barrier["V"]) == (-1, 1, 8)
         and barrier["two_sided_limit"] == 16,
         "exact residual plateau and exhausted 16 by 16 block domain")
    need(barrier["next"] == [["s", (-19, 3, 16)], ["h", (-1, 1, 4)]],
         "plateau native one-step residuals")
    return result


def checked_controls():
    result = signature_controls.main()
    need(result["integer_recurrence_checks"] == 4104,
         "complete specified integer residual recurrence panel")
    rational = result["3x+1_positive_rational_cycles"]["all_prefix_matches"]
    need([(row["source_clock"], row["head_clock"]) for row in rational] == [(0, 0)],
         "positive rational cycles have only the initial signature intersection")
    for key in ("5x+1_all_prefixes", "3x-1_all_prefixes"):
        row = result[key]
        need(all(signatures.F(hit["source_endpoint"]) >= signatures.F(row["source"])
                 for hit in row["all_prefix_matches"]),
             key + " has no source-decreasing all-prefix match")
    return result


def checked_carry():
    result = carry_transducer.scout(depth=16)
    need(result["ceiling"] is None and len(result["counts"]) == 16,
         "complete carry state panel through depth 16")
    need([row[1] for row in result["counts"]] ==
         [2, 4, 8, 15, 26, 43, 69, 112, 179, 283, 441, 699, 1082, 1690, 2599, 4048],
         "exact reachable carry state counts")
    need(result["counts"][-1][2] == "811/10", "depth-16 normalized carry maximum")
    fixture = result["largest_fixture"]
    need(fixture["word"] == "0011111110111111"
         and fixture["paid_original"] == 47612
         and fixture["source_original"] == 428510
         and fixture["head_certificate_length"] == 84
         and fixture["final"] == [10424609, 1158380, 2, -811],
         "actual terminating paid-head carry fixture")
    return result


def checked_banks():
    original = full_bank.test(7429, source_depth=16, inverse_depth=16)
    closure = original["closure"]
    need(original["original_mod9"] == 4 and closure is not None,
         "fixed original has a full-bank closure")
    need(closure["cut"] == 0 and closure["source_word"] == ""
         and closure["head_word"] == "OOE"
         and closure["head"] == [4096, -12677, 6561]
         and closure["leading_price_ratio"] == "8/9",
         "fixed original native OOE donor and original-price certificate")
    shifted = full_bank.test(7429 + 2**2048, source_depth=16, inverse_depth=16)
    need(shifted["original_mod9"] == 0 and shifted["closure"] is None,
         "distinct history-preserving original has no hit in tested inverse bank")
    need([row["cut"] for row in shifted["cuts"]] == list(range(17))
         and all(len(row["widths"]) == 16 and row["closure"] is None
                 for row in shifted["cuts"]),
         "all 17 source cuts and 16 inverse depths actually exhausted")
    need(shifted["cuts"][0]["widths"] == [1] * 16
         and all(row["minimum_leading_price_ratio"] == "1" for row in shifted["cuts"]),
         "finite inverse-bank price minima and zero-clock branch counts")
    return [original, shifted]


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    result = {
        "retained_replay": signatures.replay(),
        "trace": checked_trace(),
        "residual_policy": checked_policy(),
        "signature_controls": checked_controls(),
        "forced_ordinary_runs": adaptive_blocks.forced_run(),
        "adjacent_carry": adaptive_blocks.adjacent_carry(),
        "moving_center_control": adaptive_blocks.changing_center_control(),
        "terminal_unit_fixtures": adaptive_blocks.terminal_unit_test(),
        "carry_panel": checked_carry(),
        "paid_carry_family": paid_families.unbounded_carry(),
        "terminal_head_full_bank_repair": paid_families.terminal_head(),
        "fixed_original_modular_repair": paid_families.actual_family(),
        "paid_lifting_controls": paid_families.controls(),
        "late_original_price_comparison": paid_families.late_original_price(),
        "inverse_banks": checked_banks(),
        "valuation_and_overlap_fixtures": valuation_families.main(),
    }
    need(len(result["forced_ordinary_runs"]) == 4
         and result["adjacent_carry"]["finite_formula_cases"] == 383
         and len(result["paid_carry_family"]) == 6
         and len(result["terminal_head_full_bank_repair"]) == 28,
         "complete stated finite-family coverage")
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "results.json").write_text(json.dumps(result, indent=2) + "\n")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
