#!/usr/bin/env python3
"""Evidence for L566 (the CARRY reduction's own arithmetic displays).

The reduction is a composition: its branch clauses retain source
provenance while consuming live tier-0 filings L540--L545, and no
machine leg can add content to those quoted mathematical clauses. What this leg certifies is the arithmetic
the statement asserts in its OWN voice -- the exact-display
identities of the pin-ceiling crossover deficit -- in exact integer
arithmetic. The quoted registry constants (h_inf = 1.5056439
bits/step, the complexity slope 1.7095) are NAMED HYPOTHESES here:
they have no closed form on this page and are not re-derived.

What this checks
----------------
1. Deficit sign: log2 3 - 3/2 > 0, by the integer certificate
   9 > 8 (square both sides of 2^{3/2} < 3).
2. Deficit display floor: log2 3 - 3/2 >= 0.0849625, i.e.
   10^7 log2 3 >= 15849625, reduced by the exponent gcd 125 to the
   integer certificate 3^{80000} >= 2^{126797}.
3. Deficit display ceiling: log2 3 - 3/2 < 0.0849626, i.e.
   10^7 log2 3 < 15849626, reduced by the exponent gcd 2 to the
   integer certificate 3^{5000000} < 2^{7924813}.
Together 2-3 certify the statement's displayed 7-place truncation
0.0849625 exactly.

Exact integer arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~2 s (--quick and full identical; the cost is one
~8-million-bit integer power).
"""

import sys
from pathlib import Path

from tools import Checker, evidence_parser

arguments = evidence_parser(
    "Verify L566's own arithmetic displays: the pin-ceiling "
    "crossover deficit's sign and its displayed 7-place truncation "
    "of log2 3 - 3/2, by exact integer power certificates; quoted "
    "registry constants are named hypotheses, not re-derived."
).parse_args()
checker = Checker()


# ---- relocated registry targets -------------------------------------------------
MATH_ROOT = Path(__file__).resolve().parents[3]
RELOCATED_TARGETS = [
    ("g2_divergence/L540_carry_window_trilemma/_index.md", "L540", "L395", "[map: T"),
    ("g2_divergence/L541_saturation_ledger_and_dfa/_index.md", "L541", "L397", "[map: T"),
    ("g2_divergence/L542_bounded_depth_occupancy_split/_index.md", "L542", "L398", "[map: T"),
    ("g2_divergence/L543_depth_mantissa_factorization/_index.md", "L543", "L399", "[map: shortcut T"),
    ("g2_divergence/L544_deep_funnel_single_inequality/_index.md", "L544", "L400", "[map: shortcut T"),
    ("g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index.md", "L545", "L404", "[map: charter family"),
]


def relocated_target_ok(relative_path, live_id, source_id, map_fragment):
    target = MATH_ROOT / relative_path
    if not target.is_file():
        return False
    text = target.read_text()
    return (
        f"id: {live_id}\n" in text
        and "status: proved\n" in text
        and "tier: 0\n" in text
        and source_id in text
        and map_fragment in text
    )


checker.check(
    "live relocation targets L395/L397/L398/L399/L400/L404 -> L540--L545",
    all(relocated_target_ok(*target) for target in RELOCATED_TARGETS),
)

# ---- 1. deficit sign: log2 3 > 3/2  <=>  3^2 > 2^3 ---------------------------
checker.check("deficit sign: log2 3 - 3/2 > 0 (9 > 8)", 9 > 8)

# ---- 2. display floor: 10^7 log2 3 >= 15849625 -------------------------------
# gcd(10^7, 15849625) = 125: equivalent to 3^{80000} >= 2^{126797}
checker.check(
    "display floor: log2 3 - 3/2 >= 0.0849625 (3^80000 >= 2^126797)",
    3 ** 80000 >= 2 ** 126797,
)

# ---- 3. display ceiling: 10^7 log2 3 < 15849626 -------------------------------
# gcd(10^7, 15849626) = 2: equivalent to 3^{5000000} < 2^{7924813}
checker.check(
    "display ceiling: log2 3 - 3/2 < 0.0849626 (3^5000000 < 2^7924813)",
    3 ** 5000000 < 2 ** 7924813,
)

sys.exit(checker.finish())
