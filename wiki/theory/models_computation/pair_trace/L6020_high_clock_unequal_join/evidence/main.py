"""Exact unequal-count head family and its incoming and multiplier-five guard controls.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6020_high_clock_unequal_join/evidence/main.py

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
    evidence_parser("Exact unequal-count head family and its incoming and multiplier-five guard controls.").parse_args()
    sys.path.insert(0, str(COMMON))
    checker = Checker()
    from util.certificates import unequal_head
    rows = [unequal_head(k, lift)
            for k in (4, 5, 6, 7, 8, 18, 60, 120)
            for lift in (0, 1, 7)]
    checker.check(
        "24 actual unequal heads with full guards and noncontracting prefixes",
        len(rows) == 24 and all(row["gain"] == "9/4" for row in rows),
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
