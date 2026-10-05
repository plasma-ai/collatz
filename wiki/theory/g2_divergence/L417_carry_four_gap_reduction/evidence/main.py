#!/usr/bin/env python3
"""Evidence for L417 (the CARRY reduction's own arithmetic displays).

The reduction is a composition: its branch clauses quote source
registry rows at recorded standing, and no machine leg can add
content to a quotation. What this leg certifies is the arithmetic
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

from tools import Checker, evidence_parser

arguments = evidence_parser(
    "Verify L417's own arithmetic displays: the pin-ceiling "
    "crossover deficit's sign and its displayed 7-place truncation "
    "of log2 3 - 3/2, by exact integer power certificates; quoted "
    "registry constants are named hypotheses, not re-derived."
).parse_args()
checker = Checker()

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
