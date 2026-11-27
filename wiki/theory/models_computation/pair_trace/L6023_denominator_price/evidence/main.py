"""Check the sharp denominator-price identity and literal source guards.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6023_denominator_price/evidence/main.py

Full in both modes; exact fractions, Python and tools only, normally seconds.
Checks all 2047 formal words through length ten against independently built
legal inverse trees at seven endpoints/maps, the sharp x=3 witness and 127
incoming prefixes of a failed guarded word. No output files. These finite
checks supplement the algebraic proof, not its universal quantifiers.
"""

from pathlib import Path
import sys

from tools import Checker, evidence_parser

COMMON = Path(__file__).resolve().parents[5] / (
    "research/spine_potential/g2_prime_top_density_kill_l528/leads/"
    "post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/evidence"
)


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    sys.path.insert(0, str(COMMON))
    from util.press_math import main as price_checks
    checker = Checker()
    result = price_checks()
    checker.check("priced formal and legal inverse envelopes agree in seven tests",
                  len(result["finite_envelopes"]) == 7
                  and all(r["words"] == 2047 for r in result["finite_envelopes"]))
    checker.check("arbitrary prefixes preserve or reduce the failed-suffix price",
                  result["failed_word"]["incoming_prefix_tests"] == 127)
    checker.check("coherent failed source clears at the exact twentieth odd letter",
                  result["failed_word"]["e"] == 20
                  and result["failed_word"]["cut"] == 27
                  and result["failed_word"]["relative_score"] == "1594323/4294967296")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
