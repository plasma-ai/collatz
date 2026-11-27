"""Exact failed and valid word transplants; the general restriction is proved algebraically.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6022_word_preserving_transplant/evidence/main.py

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
    evidence_parser("Exact failed and valid word transplants; the general restriction is proved algebraically.").parse_args()
    sys.path.insert(0, str(COMMON))
    checker = Checker()
    from util.certificates import transplant_controls
    row = transplant_controls()
    checker.check(
        "all four negative shifts keep the same failed modulus-nine candidate",
        [r["candidate"] for r in row["representations"]] == ["121/9"] * 4,
    )
    checker.check(
        "a large donor supplies the fully guarded unequal-count head",
        row["valid"] == {"donor": 1051, "source": 27, "endpoint": 182,
                         "donor_endpoint": 6743, "length": 10, "count": 8},
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
