"""Exact positive-anchor counterexample, modular selector and zero-root repair.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6021_positive_anchor_selection/evidence/main.py

Full in both modes. Exact integers/Fraction, tools and retained joint-anchor
helpers. Normally seconds; no external data or output files. Finite replays
supplement the written proof or refutation, not all-source coverage.
"""

from pathlib import Path
import sys

from tools import Checker, evidence_parser

COMMON = Path(__file__).resolve().parents[5] / (
    "research/spine_potential/g2_prime_top_density_kill_l528/leads/"
    "post_floor_residual/source_conditioned_inverse_join/"
    "joint_anchor_returns/evidence"
)


def main():
    evidence_parser("Exact positive-anchor counterexample, modular selector and zero-root repair.").parse_args()
    sys.path.insert(0, str(COMMON))
    checker = Checker()
    from util.certificates import counterexample_and_zero_repair, selector_tests
    selected = selector_tests()
    checker.check(
        "three hard selectors and 4582 small modular identities",
        selected["small_checks"] == 4582
        and [row["p"] for row in selected["actual"]] == [1, 9, 34],
    )
    row = counterexample_and_zero_repair()
    checker.check(
        "all four positive anchors fail before clearing",
        [(r["c"], r["match"], r["clear_time"])
         for r in row["positive_anchor_matches"]]
        == [(1, 1, 5), (2, 0, 1), (3, 2, 4), (4, 0, 3)],
    )
    checker.check(
        "zero-root repair has the exact first-descent endpoint",
        row["repair"]["first_descent"] == 42
        and row["repair"]["endpoint"] == 228013593851,
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
