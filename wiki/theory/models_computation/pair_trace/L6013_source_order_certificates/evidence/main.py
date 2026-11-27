"""Full exact finite certificates for the source-order sufficient tests.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6013_source_order_certificates/evidence/main.py

Both modes check all eleven progressions. Every nearby source glide
is completed or the check fails; the guard is 2000 steps. Parameter
equations are solved as exact rationals, over every possible head
before the certified contraction. Sample lifts check the affine
implementation but do not supply the all-parameter conclusion.
Standard library and tools only, normally seconds, no output files.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser
from util.checks import (
    carry_criterion,
    certify,
    first_dip_word_counterexample,
    rational_order_control,
    require,
    same_clock_words,
)

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser("Full exact source-order certificates in both modes.").parse_args()
    checker = Checker()
    expected = json.loads((HERE / "assets/progressions.json").read_text())
    results = {}
    for fixture in expected["progressions"]:
        n = fixture["n"]
        row = certify(n)
        require(all(row[k] == v for k, v in fixture.items()), "retained progression parameters")
        require(not row["strict_exceptional_integer_parameters"], "no nonnegative integral gain parameter")
        require(row["order_on_every_nonnegative_lift"], "all-length progression conclusion")
        results[n] = row
        checker.check(f"all-parameter source order for base {n}", True)
    for n, uncovered in expected["carry_uncovered"].items():
        row = carry_criterion(int(n))
        checker.check(f"exact carry criterion coverage at {n}",
                      [r["t"] for r in row["uncovered"]] == uncovered)
    checker.check("persistent equal clocks are retained",
                  len(results[311291]["persistent_ties"]) == 11
                  and [r["t"] for r in results[311291]["persistent_ties"]]
                  == list(range(56, 67)))
    collision = same_clock_words()
    checker.check("noncontracting equal-count collision",
                  [r["M"] for r in collision] == [56, 56]
                  and [r["P"] for r in collision] == [36, 36]
                  and (3 * 207527 + 1) // 2 == 311291)
    rational = rational_order_control()
    checker.check("ordinary integrality is essential",
                  rational["n"] == "941051/1048577"
                  and rational["y"] == "609736803343/557256809457"
                  and F(rational["y"]) > F(rational["n"])
                  and rational["gamma"] == 2)
    control = certify(13, 5)
    checker.check("source-order exclusion admits the plus-five cycle control",
                  control["T"] == 6 and control["D"] == 0
                  and control["order_on_every_nonnegative_lift"])
    checker.check("carry order does not order the least integer residue",
                  [r["margin"] for r in first_dip_word_counterexample()] == [256, 2688])
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
