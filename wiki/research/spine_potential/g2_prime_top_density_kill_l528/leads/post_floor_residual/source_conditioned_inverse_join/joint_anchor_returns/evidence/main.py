"""Verify joint rational anchors and guarded unequal-count joining heads.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/evidence/main.py

Full in both modes. Exact integers and fractions; tools and local helpers.
Normally seconds, no external data or output files. Checks the L6020 family,
L6021 counterexample and repairs, L6022 transplant examples, and the research
page's finite anchor atlas, height boundaries and cycle controls. All fixed
inputs are given in the code. These replays supplement the written proofs;
they do not prove all-source coverage, first-gain existence, or convergence.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser
from util.arithmetic import (
    anchor_repair,
    clear_anchor,
    first_cross,
    height_and_controls,
    high_clock,
)
from util.certificates import (
    counterexample_and_zero_repair,
    cover,
    selector_tests,
    transplant_controls,
    unequal_head,
    zero_anchor_controls,
)


def main():
    evidence_parser("Joint anchors and unequal heads; full in both modes.").parse_args()
    checker = Checker()

    high = [high_clock(k) for k in (4, 6, 16, 18, 28, 40, 100)]
    checker.check("seven exact high-clock gain-two fixtures", len(high) == 7)

    crossed = [
        first_cross(n, 4, cap)
        for n, cap in ((27, 200), (19567, 300), (183067, 300),
                       (1065252552699, 500), (16199998659579, 500),
                       (28832200739412987, 700))
    ]
    checker.check(
        "six fixed-source crossing screens keep finite non-arrival separate",
        [None if row is None else row["time"] for row in crossed]
        == [None, 106, None, 39, 37, 37],
    )

    count = 0
    for d in range(1, 8):
        for p in range(1, 3**d // 2 + 1):
            if p % 3:
                clear_anchor(F(p, 3**d))
                count += 1
    checker.check("1093 reduced positive ternary anchors clear exactly", count == 1093)

    repair = anchor_repair()
    checker.check(
        "positive-anchor repair certifies a whole first-descent cylinder",
        repair["first_source"] == 1493943626390523
        and repair["endpoint"] == 1229375579429341
        and repair["first_descent"] == 51,
    )

    boundaries = height_and_controls()
    checker.check(
        "strict binary height boundary and improvement before exit depth",
        boundaries["HC_boundary"] == {"L": 2, "N": 1, "omitted_source": 2}
        and boundaries["HI_before_exit_depth"]
        == {"L": 2, "N": 2, "N0": 5, "starts": [1]},
    )

    selected = selector_tests()
    checker.check(
        "modular selector: three actual hard states and 4582 small identities",
        selected["small_checks"] == 4582
        and [row["p"] for row in selected["actual"]] == [1, 9, 34],
    )

    failed = counterexample_and_zero_repair()
    checker.check(
        "L6021: all four positive anchors fail before clearing",
        [(r["c"], r["match"], r["clear_time"])
         for r in failed["positive_anchor_matches"]]
        == [(1, 1, 5), (2, 0, 1), (3, 2, 4), (4, 0, 3)],
    )
    checker.check(
        "negative zero anchor repairs a narrower whole cylinder at time 42",
        failed["repair"]["endpoint"] == 228013593851
        and failed["repair"]["first_descent"] == 42
        and failed["repair"]["original_word"] == "01100",
    )

    atlas = cover(55)
    checker.check(
        "55 anchor certificates leave the stated actual source uncovered",
        atlas["disjoint_count"] == 14
        and atlas["uncovered_j"] == 4
        and atlas["uncovered_source"] == 86568742837243
        and atlas["first_descent"] == 54,
    )

    heads = [unequal_head(k, lift)
             for k in (4, 5, 6, 7, 8, 18, 60, 120)
             for lift in (0, 1, 7)]
    checker.check(
        "L6020: 24 unequal heads, incoming guard failures and multiplier-five control",
        len(heads) == 24 and all(row["gain"] == "9/4" for row in heads),
    )

    donors = transplant_controls()
    checker.check(
        "L6022: failed word-preserving shifts and a valid large donor",
        [row["candidate"] for row in donors["representations"]] == ["121/9"] * 4
        and donors["valid"]
        == {"donor": 1051, "source": 27, "endpoint": 182,
            "donor_endpoint": 6743, "length": 10, "count": 8},
    )

    controls = zero_anchor_controls()
    checker.check(
        "zero anchors preserve the minus-three and plus-five cycle controls",
        controls["minus_clock"] == "9/8"
        and controls["plus_five_clock"] == "125/128"
        and controls["plus_five_strict_descent"] is False,
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
