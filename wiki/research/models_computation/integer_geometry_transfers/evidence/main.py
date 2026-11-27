"""Exact parity-fold and local-polynomial transfer tests.

Reconstruct four complete integer control cycles and rational controls;
exhaust all block rules through width four on explicitly terminating integer
starts; verify nonintegral fold images, rational fibers above {1,2}, and
local-polynomial congruence failures; enumerate the finite consumers for a
period bound in {1,2,3,4,6,9}. The latter checks do not assert that such a
bound applies to arbitrary Collatz cycles or activate a source theorem.

All inputs are embedded, calculations are exact, and no PDF, network, saved
output, or local path is read. Runtime is a few seconds. Every guard remains
active under Python -O. The accompanying argument gives the general proofs;
the executable certifies the explicitly stated finite parts only.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser
from util import folding, polynomial, repairs


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    folded = folding.collect()
    repaired = repairs.collect()
    odd = polynomial.collect()

    check.check(
        "complete controls and rational fixtures reconstructed",
        [(x["m"], x["c"], x["start"], len(x["cycle"])) for x in folded["controls"]]
        == [
            (3, -1, "5", 3),
            (3, -1, "17", 11),
            (5, 1, "13", 7),
            (5, 1, "17", 7),
            (3, 1, "1", 2),
            (3, 1, "19/5", 5),
            (3, 1, "5/7", 4),
        ],
    )

    expected = {
        2: (9, [10, 12]),
        3: (27, [170, 204, 240]),
        4: (27, [43690, 52428, 61680, 65280]),
    }
    for row in folded["classifications"]:
        k = row["width"]
        check.check(
            f"all width-{k} tables leave only projections",
            (row["last_test"], row["survivors"]) == expected[k]
            and row["survivors"] == sorted(row["projection_masks"]),
        )

    check.check(
        "all displayed folds retain the literal map and successors",
        len(folded["folds"]) == 14
        and all(row["successor_consistent"] for row in folded["folds"]),
    )
    check.check(
        "control fold values are exact",
        [row["image"] for row in folded["folds"]]
        == [
            "10",
            "0",
            "-1768/1967",
            "-1319/1805",
            "84/103",
            "77/3",
            "-594/497",
            "-2062/2997",
            "-1",
            "2",
            "28/23",
            "29/5",
            "2",
            "10/7",
        ],
    )
    check.check(
        "M3 fails positive integer preservation at 3 and 4",
        dict(folded["M3_actual_prefix"])[3] == "2/9"
        and dict(folded["M3_actual_prefix"])[4] == "1/3",
    )
    check.check(
        "terminal M3 fiber has nonintegral original six-cycle labels",
        {row["start"] for row in folded["terminal_fiber_M3"]}
        == {"76/37", "2", "89/37", "19/37"}
        and all(
            "1" not in row["cycle"]
            for row in folded["terminal_fiber_M3"]
            if row["start"] != "2"
        ),
    )
    check.check(
        "XOR-family formulas checked for every width 2 through 21",
        [row[0] for row in repaired["xor_family"]] == list(range(2, 22)),
    )
    check.check(
        "partial positive chart fails at the next original start",
        repaired["incomplete_chart"]["rule"] == 34
        and repaired["incomplete_chart"]["image_27"] == "40732929974998128512/243"
        and all(
            F(x) > 0 and F(x).denominator == 1
            for x in repaired["incomplete_chart"]["images_1_through_26"]
        ),
    )
    check.check(
        "two exact evaluators and successor identities agree",
        repaired["cross_evaluations"] == 636,
    )

    check.check(
        "full shortcut controls all obstruct reduction modulo 3",
        all(row["mod3_conflicts"] for row in folded["controls"] if row["start"] != "1"),
    )
    check.check(
        "every tested fixed iterate still has a congruence conflict",
        len(repaired["fixed_iterates"]) == 16,
    )
    check.check(
        "control iterate repair collapses original periods",
        all(row[-1] == [row[-2]] for row in repaired["iterate_controls_mod3"]),
    )
    check.check(
        "606 binary words give only the trivial positive cycle",
        sum(2 ** row["length"] for row in folded["small_period_integral_words"]) == 606
        and all(
            row["start"] in ("1", "2") and row["least_period"] == 2
            for group in folded["small_period_integral_words"]
            for row in group["found"]
        ),
    )

    check.check(
        "odd-only repair has an actual same-orbit conflict",
        odd["actual_odd_conflict"] == [31, 121, 47, 91]
        and "31" in odd["actual_odd_path"]
        and "121" in odd["actual_odd_path"],
    )
    expected_odd = [True, False, True, True, True, False, True]
    check.check(
        "odd controls separate the polynomial and integer hypotheses",
        [row["coefficients_in_Z3"] for row in odd["controls"]] == expected_odd,
    )
    check.check(
        "rational three-cycle needs more than first residue compatibility",
        odd["controls"][5]["failures"] == [["31/5", "49/5", "49/5", "19/5", 2, 1]],
    )
    check.check(
        "positive rational two-cycle has a genuine local polynomial",
        odd["controls"][6]["interpolation_coefficients"] == ["16/7", "-1"],
    )
    check.check(
        "49642 exponent profiles close the conditional period consumer",
        [row["words"] for row in odd["finite_consumer"]] == [2, 6, 20, 70, 924, 48620]
        and sum(row["words"] for row in odd["finite_consumer"]) == 49642,
    )
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
