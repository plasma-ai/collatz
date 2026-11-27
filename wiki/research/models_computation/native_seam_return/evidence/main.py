"""Check native seam domains, full heights, decoders and exact control witnesses.

Run from the repository root:
    uv run --no-sync python wiki/research/models_computation/native_seam_return/evidence/main.py

Uses Python integers, Fraction and the repository Checker; no external data.
Coverage and limitations are stated in evidence/_index.md. Diagnostic rational
shadow cutoffs never imply nonreturn. Fixed trajectory witnesses must close.
All checks remain active under python -O. Expected runtime: a few seconds.
"""

import json
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO

from util import completions, decoder, domains, neighbor, renewal, repairs
from util.checks import CHECK, require

from tools import evidence_parser


def run(module, *, lines=False):
    stream = StringIO()
    with redirect_stdout(stream):
        module.main()
    payload = stream.getvalue()
    return (
        [json.loads(s) for s in payload.splitlines()] if lines else json.loads(payload)
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    records = run(domains, lines=True)
    require(
        records[-1]["checked_seams"] == 50 and len(records) == 51,
        "all fifty shadow/domain seams checked",
    )
    repaired = run(repairs)
    require(
        (
            repaired["first_deviations"],
            repaired["nonintegral_unit_moves"],
            repaired["finite_source_chains"],
        )
        == (1600, 320, 150),
        "declared exact first-deviation, unit-move and repetition ranges",
    )
    peaks = {
        "rat19": "368/5",
        "rat23": "656/5",
        "rat5_equal": "64/7",
        "rat5_overlong": "472/7",
        "production5_both_overlong": "1216",
        "minus5_overlong": "56",
        "terminal_x3": "89149591444",
    }
    for name, peak in peaks.items():
        require(
            repaired["trajectories"][name]["peak"] == peak,
            f"exact whole excursion witness {name}",
        )
    require(
        repaired["trajectories"]["terminal_x3"]["transient"] == 87,
        "three-fold terminal translate reaches one after 87 odd steps",
    )
    for start, maximum in [(17, 216), (33, 416)]:
        row = repairs.finite_orbit(Fraction(start), 5, 1)
        require(
            Fraction(row["peak"]) == maximum and row["transient"] == 0,
            "short production-five transfers have both height directions",
        )
    branches = run(neighbor)
    require(
        len(branches) == 50 and sum(r["eligible"] for r in branches) == 47,
        "exact eligible and ineligible seam counts",
    )
    decoded = run(decoder)
    finite = decoded["rational_word_check"]
    require(
        (
            finite["tested"],
            finite["hits"],
            finite["proper"],
            finite["family_matched_proper"],
        )
        == (4247, 66, 60, 16),
        "complete specified finite rational-word range",
    )
    for key, word, old, new in [
        ("first_matched_failure", [1, 2, 1, 2, 3, 2], "14444/1319", "27980/1319"),
        ("first_matched_success", [1, 2, 1, 1, 1, 5, 2], "141728/6005", "107492/6005"),
    ]:
        row = finite[key]
        require(
            (row["source_word"], row["max_source"], row["max_target"])
            == (word, old, new),
            "exact matched-width height witness",
        )
    completed = run(completions)
    require(
        tuple(
            len(completed[k])
            for k in [
                "decoder_semantics",
                "terminal_interpolation_controls",
                "complete_three_families",
            ]
        )
        == (52, 250, 37),
        "decoder and terminal-completion coverage",
    )
    require(
        all(
            abs(r["delta"]) < r["first_denominator"] and not r["integral_completions"]
            for r in completed["complete_three_families"]
        ),
        "all-r nonintegrality certified by the fixed numerator bound",
    )
    renewed = run(renewal)
    require(
        len(renewed["same_type_native_blocks"]) == 3,
        "three matched-width two-block witnesses",
    )
    five = renewed["same_type_native_blocks"][0]
    require(
        (five["start"], five["endpoint"], five["whole_two_block_charge"])
        == ("5473", "10443", "68416"),
        "integer production-five renewal failure",
    )
    lower = [r for family in renewed["lower_type_attempts"] for r in family["rows"]]
    require(
        len(lower) == 103 and all(r.get("decoded") is None for r in lower),
        "complete specified changed-type first test",
    )
    require(
        sum(r.get("conditional_second_branch_parameter_is_even", False) for r in lower)
        == 45,
        "forty-five conditional precision resets",
    )
    boundary = renewed["tuned_boundary_first_test"]
    require(
        (boundary["types_tested"], boundary["lower_types_tested"]) == (234, 983)
        and not boundary["beta_equals_E"]
        and not boundary["beta_equals_E_plus_lower_E"],
        "specified finite tuned-order type tests, without a general inference",
    )
    print(
        "Checked exact domains and full heights, finite decoder controls, "
        "complete terminal-block exclusions and renewal counterexamples."
    )
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())
