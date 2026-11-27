---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence
desc: "Self-contained exact checks for the changing-height claims, corrected decoder and rational controls; no scratch dependencies."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-26T04:24:57Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/main.py|main.py]]: ...

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/_index|verify/]]: Focused mathematical assessments of the changing-height reconstruction and their exact independent controls.

***

Run
`uv run --no-sync python wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/main.py`
from the repository root. This runs the evidence selections for
L1072--L1081 and the explicitly scoped diagnostics. The claim entry
points call only their own selection from the same retained helper,
`util/checks.py`; the helper contains every required word and carry table.

All numerical computations use integers or `fractions.Fraction`.
SymPy is used for exact polynomial resultants and small integer
factorizations. No floating-point threshold, network input, scratch
import, stored success report, or coefficient-search output is used.
`tools.Checker` keeps every obligation active under optimized Python.
The script writes no evidence output. Runtime is under a minute on an
ordinary workstation.

The individual claim evidence pages declare their finite domains.
The additional diagnostics reproduce all 1,715 positive decoder controls;
all return blocks and half cuts in the three displayed fixture words;
the 1,569 adjacent-profile determinant realizations; the retained
$(329,41)$ local path; both shorter-denominator cells; all 10,604
vertices of the rational maximum control; and the seven required
integer sign and multiplier cycles. The complete graph and the
bounded-forcing cycle census have explicit finite completeness bounds.
The other finite samples test the algebraic proofs and do not establish
uniform cycle exclusion or target selection.
