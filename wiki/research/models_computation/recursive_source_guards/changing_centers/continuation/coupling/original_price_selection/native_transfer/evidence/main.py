"""Replay native quotient transport, timing separation, and two early obstructions.

The default run enumerates both full bounded quotient panels, every specified
cycle panel, all 2053 additive cases, and four complete inverse components.
It checks witnesses; the accompanying mathematical proofs supply universality.
Every check remains active under Python optimization.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import evidence_parser
from util import cycles, quotient, replay, shadows, transport, windows
from util.common import CHECKER, CNUM, D, SIGMA, need

ASSETS = Path(__file__).resolve().parent / "assets"


def load(name):
    return json.loads((ASSETS / name).read_text())


def additive():
    expected = load("additive.json")
    limit = (2058 * D - abs(CNUM) - 1) // D
    need("complete height-reduced offset domain", limit == expected["limit"] == 2053)
    need(
        "each offset occurs exactly once",
        [r["delta"] for r in expected["rows"]] == list(range(1, limit + 1)),
    )
    powers = [3**k for k in range(24)]
    counts = {}
    for row in expected["rows"]:
        delta = row["delta"]
        numerator = CNUM - delta * D
        need("reduced ternary denominator is exactly 23", numerator % 3 != 0)
        actual = quotient.center(numerator, 0, powers)
        need(
            "complete exact additive classification",
            actual["status"] != "incomplete" and {"delta": delta, **actual} == row,
        )
        if actual["status"] == "cycle5":
            need("all admitted additive defects are negative", actual["defect"] < 0)
        counts[actual["status"]] = counts.get(actual["status"], 0) + 1

        # A separate Fraction implementation does not use denominator counters.
        z = F(numerator, D)
        seen = set()
        clock = odds = 0
        while z < 0 and z not in SIGMA and z not in seen:
            seen.add(z)
            odds += z.numerator % 2
            z = replay.rational_step(z)
            clock += 1
            need(
                "Fraction replay finishes within its explicit safeguard", clock <= 2000
            )
        status = (
            "nonnegative" if z >= 0 else ("cycle5" if z in SIGMA else "other_cycle")
        )
        need(
            "separate rational classification",
            status == row["status"] and clock == row["clock"],
        )
        if status == "cycle5":
            need(
                "separate rational defect",
                3 * odds - 2 * clock - SIGMA[z] == row["defect"] < 0,
            )
    need(
        "complete additive counts",
        counts
        == expected["counts"]
        == {"nonnegative": 1211, "other_cycle": 469, "cycle5": 373},
    )

    # This is a counterexample test of the conditional integer inequality,
    # not a proof that all positive 3x-1 trajectories reach a listed cycle.
    reached = 0
    for n in range(1, 5001):
        x = n
        clock = odds = 0
        seen = set()
        while -x not in SIGMA and x not in seen:
            seen.add(x)
            odds += x % 2
            x = replay.T(x, 3, -1)
            clock += 1
            need("integer comparison safeguard", clock < 20000)
        if -x in SIGMA:
            defect = 3 * odds - 2 * clock - SIGMA[-x]
            need(
                "conditional integer defect and height",
                defect <= -1 and n**3 < 1000 * 3 ** (-defect),
            )
            reached += 1
    need(
        "specified integer first-test domain",
        reached == expected["integer_counterexample_test"]["cycle5"] == 1590,
    )
    for row in expected["later"]:
        A = 121033243190 + 125524238436 * row["j"]
        source = transport.power_trace(A, 10, 512)
        donor = transport.power_trace(A - 1, 10, 512)
        meeting = next(
            (
                t
                for t in range(513)
                if source[t][0] == donor[t][0] - 1 and source[t][1] == donor[t][1]
            ),
            None,
        )
        need("additive later finite replay", meeting == row["finite_formal_meeting"])
    print(
        "Additive height reduction: all 2053 cases decided; separate replays agree.",
        flush=True,
    )


def comparison_components():
    expected_comparisons = load("comparisons.json")
    need(
        "both first nonzero ternary digits",
        [r["R0"] for r in expected_comparisons] == [124, 220],
    )
    for expected in expected_comparisons:
        actual = shadows.comparison(expected["R0"])
        need("complete retained comparison orbits", actual == expected)
        # Check every smaller positive integer too, not only canonical heads.
        bank = set()
        for n in range(1, expected["R0"] - 1):
            bank.update(shadows.orbit(n))
        need(
            "whole smaller comparison bank excludes target",
            expected["target"] not in bank,
        )
    expected_rows = load("shadows.json")
    need(
        "full comparison and peak product",
        [(r["R0"], r["P"]) for r in expected_rows]
        == [(124, 32), (124, 1024), (220, 32), (220, 1024)],
    )
    for row in expected_rows:
        component = shadows.tree(row["R0"], row["P"])
        need(
            "complete inverse component and fixed ordinary lift",
            shadows.fixed_original(component) == row,
        )
    print(
        "Comparison trees: all four complete components and actual CRT sources replayed.",
        flush=True,
    )


def quotient_panels():
    expected_rows = load("quotient_witnesses.json")
    need(
        "two prescribed original fixtures",
        [r["P"] for r in expected_rows] == [32, 1024],
    )
    total = 0
    for expected in expected_rows:
        j = expected["j"]
        actual = transport.scan_bank(
            j,
            expected["maxk"],
            range(expected["offset_min"], expected["offset_max"] + 1),
            expected["horizon"],
        )
        for key in ("j", "A", "N", "counts", "paid"):
            need("complete quotient panel " + key, actual[key] == expected[key])
        need(
            "bounded panel completed every center", "incomplete" not in actual["counts"]
        )
        need("retained germ count", len(actual["bank"]) == expected["germs"])
        need(
            "early zero-defect selector fails at this finite scope",
            all(r["error"] != 0 for r in actual["bank"]),
        )
        need(
            "close-slope zero-offset path does not stay in the negative basin",
            all(r["status"] == "nonnegative" for r in actual["carry_walk"]["rows"]),
        )
        for row in expected["paid"]:
            replay.replay_entrance(j, row)
            replay.pair(j, row["d"], row["c"], row["meet"])
            total += 1
        print(
            f"Fixed original P={expected['P']}: {expected['germs']} admitted germs, {len(expected['paid'])} later native mergers.",
            flush=True,
        )
    need("all 24 retained payers independently replayed", total == 24)
    for expected in load("cycles.json"):
        actual = cycles.scan(
            expected["j"],
            expected["maxk"],
            range(expected["offset_min"], expected["offset_max"] + 1),
            expected["horizon"],
        )
        need("every finite center cycle completes", not actual["incomplete"])
        need(
            "complete other-cycle panel and exponent-gap checks",
            actual["classes"] == expected["classes"]
            and sum(actual["classes"].values()) == 15354,
        )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for start, length, terminal, odd_count in (
        (F(CNUM, D), 34, -5, 23),
        (F(CNUM, 3 * D) - 16, 39, 0, 24),
    ):
        z = start
        odds = 0
        for _ in range(length):
            odds += z.numerator % 2
            z = replay.rational_step(z)
        need(
            "exact source and zero-cycle center prefixes",
            z == terminal and odds == odd_count,
        )
    need(
        "shallow meeting family and explicit unequal-clock witness",
        windows.shallow_meeting_family() == load("timing.json"),
    )
    fixtures = [{"peak": r["P"], "j": r["j"]} for r in load("quotient_witnesses.json")]
    need(
        "missed-window and signed rank-charge replays",
        windows.actual_checks(fixtures) == load("actual_windows.json"),
    )
    controls = replay.controls()
    need(
        "control positive cycles defeat global payment",
        [r["smaller_bank"] for r in controls] == [[1, 2, 3, 4], [1, 2, 3, 4, 8]],
    )
    additive()
    comparison_components()
    quotient_panels()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
